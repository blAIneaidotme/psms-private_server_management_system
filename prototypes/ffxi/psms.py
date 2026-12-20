"""PSMS Steam Deck prototype. Run python3 psms.py in Desktop Mode."""
import csv, json, os, secrets, subprocess, time, webbrowser
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from statistics import mean
from datetime import datetime

steam = Path.home()/'.local/share/Steam'
prefix = Path('/run/media/deck/WD5T/data_archive/project_data/psms/games/final_fantasy_xi/clients/proton-private')
output = Path.home()/'PSMS-benchmarks'
gpu = next(iter(Path('/sys/class/drm').glob('card*/device/gpu_busy_percent')), None)
fields = ['CPU %','RAM MiB','Swap MiB','GPU %','Game RSS MiB']
token = secrets.token_urlsafe()
proc = Path('/proc')

def clients():
    found = {}
    for f in proc.glob('[0-9]*/comm'):
        try:
            if f.stat().st_uid != os.getuid() or f.read_text().strip().lower() not in ('pol.exe','xiloader.exe','ffxi.exe'):
                continue
            stat = (f.parent/'stat').read_text().rsplit(')',1)[1].split()
            found[f.parent.name+'-'+stat[19]] = int(stat[21])*os.sysconf('SC_PAGE_SIZE')/1048576
        except (OSError, ValueError, IndexError, UnicodeError):
            continue
    return found

def steam_uri(loader, name="FFXI"):
    """Read binary shortcut records without printing launch options."""
    names = {name.casefold()}
    if name == 'FFXI':
        names.add('FFXI — Private Server'.casefold())
    if name in ('FFXI 2', 'FFXI — Private Server 2'):
        names.update(('ffxi 2', 'ffxi — private server 2'))
    matches = set()
    paths = list(steam.glob('userdata/*/config/shortcuts.vdf'))
    if not paths:
        raise ValueError('No Steam shortcuts.vdf found under '+str(steam/'userdata'))
    targets = []
    for path in paths:
        raw = path.read_bytes()
        pos = 0

        def string():
            nonlocal pos
            end = raw.index(b'\0', pos)
            value = raw[pos:end]
            pos = end + 1
            return value

        def record(depth=0):
            nonlocal pos
            if depth > 8:
                raise ValueError
            fields = {}
            while True:
                kind = raw[pos]
                pos += 1
                if kind == 8:
                    return fields
                key = string().lower()
                if kind == 0:
                    value = record(depth+1)
                elif kind == 1:
                    value = string()
                elif kind in (2, 3, 7):
                    size = 8 if kind == 7 else 4
                    value = int.from_bytes(raw[pos:pos+size], 'little')
                    pos += size
                else:
                    raise ValueError
                fields[key] = value

        try:
            entries = record()[b'shortcuts']
            for entry in entries.values():
                exe = os.fsdecode(entry.get(b'exe', b'')).strip().strip('"').strip()
                label = entry.get(b'appname', b'').decode('utf-8', 'replace').strip('\ufeff\u200b ')
                normalized = ' '.join(label.split()).casefold()
                if Path(exe).name.casefold() == 'xiloader.exe':
                    targets.append(f'{ascii(label[:50])} ({"correct" if Path(exe)==loader else "different"} path)')
                if Path(exe) == loader and normalized in names:
                    appid = entry[b'appid']
                    if not isinstance(appid, int) or not 0 < appid < 2**32:
                        raise ValueError
                    matches.add(appid)
        except (AttributeError, IndexError, KeyError, ValueError):
            raise ValueError('Cannot parse Steam shortcuts in '+str(path)) from None
    if len(matches) != 1:
        details = ', '.join(targets) or 'none saved. Fully exit and reopen Steam, then retry'
        raise ValueError(f'{name} has {len(matches)} matching Steam IDs. Saved xiloader shortcuts: {details}.')
    return 'steam://rungameid/'+str((matches.pop() << 32) | 0x02000000)

def launch(slot):
    default = prefix if slot == 1 else prefix.with_name('proton-private-2')
    data = Path(os.getenv('PSMS_PREFIX_'+str(slot), str(default)))
    loader = data/'pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/PlayOnlineViewer/xiloader.exe'
    name = 'FFXI' if slot == 1 else 'FFXI — Private Server 2'
    subprocess.Popen(['steam', steam_uri(loader, name)])

def cpu():
    ticks = list(map(int,(proc/'stat').read_text().splitlines()[0].split()[1:9]))
    return sum(ticks),sum(ticks[3:5])

def metrics(old,new,games):
    total = new[0]-old[0]
    busy = 100*(1-(new[1]-old[1])/total) if total>0 else None
    mem = {s[0]:int(s[1])/1024 for s in map(str.split,(proc/'meminfo').read_text().splitlines())}
    try:
        load = int(gpu.read_text()) if gpu else None
    except (OSError,ValueError):
        load = None
    return [busy,mem['MemTotal:']-mem['MemAvailable:'],mem['SwapTotal:']-mem['SwapFree:'],load,sum(games.values())]

def averages(rows):
    return [mean(col) if None not in col else None for col in zip(*rows)]

class Bench:
    def __init__(self):
        self.old = cpu()
        self.last = time.monotonic()
        self.games = clients()
        self.live = [None]*5
        self.solo = self.dual = self.active = None
        self.leader = None
        self.duration = 180
        self.message = ''
        self.pending = 0
        self.files = []
        self.history = []

    def tick(self):
        now = time.monotonic()
        if now-self.last < 1:
            return
        gap = now-self.last
        new = cpu()
        self.games = clients()
        self.live = metrics(self.old,new,self.games)
        self.old,self.last = new,now
        self.history = (self.history+[self.live[0]])[-90:]
        if self.pending and len(self.games)>=self.pending:
            self.message = ''
            self.pending = 0
        if self.solo and self.leader not in self.games and not self.dual:
            self.solo = None
            self.message = 'First client exited. Record a fresh baseline.'
        if not self.active:
            return
        if self.ids != set(self.games) or gap>2.5:
            self.active = None
            self.message = 'Capture discarded. Process list changed or sampling paused.'
            return
        self.rows.append(self.live)
        self.samples.append([round(now-self.start,3),*self.live])
        if now-self.start >= self.duration:
            try:
                output.mkdir(parents=True,exist_ok=True)
                path = output/(self.run+'-'+self.active+'.csv')
                with path.open('x',newline='') as f:
                    writer = csv.writer(f)
                    writer.writerow(['elapsed_s',*fields])
                    writer.writerows(self.samples)
                self.files.append(str(path))
                setattr(self,self.active,averages(self.rows))
                self.message = 'Saved '+self.active+' capture.'
            except OSError as e:
                self.message = str(e)
            self.active = None

    def action(self,event):
        self.games = clients()
        n = len(self.games)
        if event=='cancel':
            self.active = None
            self.message = 'Capture canceled.'
            return
        if self.active:
            raise ValueError('Capture in progress.')
        if event=='reset':
            self.__init__()
            return
        if event=='retry':
            self.pending = 0
            return
        if event=='launch' and not self.pending and (n==0 or (n==1 and self.solo and self.leader in self.games and not self.dual)):
            launch(n+1)
            self.pending = n+1
            self.message = 'Opening FFXI — Private Server through Steam.' if n==0 else 'Opening FFXI — Private Server 2 through Steam.'
            return
        if event=='solo' and n==1 and not self.solo:
            self.leader = next(iter(self.games))
            self.run = datetime.now().strftime('%Y%m%d-%H%M%S-%f')
        elif event=='dual' and n==2 and self.solo and self.leader in self.games and not self.dual:
            pass
        else:
            raise ValueError('Check the client count and capture order.')
        self.active = event
        self.rows,self.samples = [],[]
        self.ids = set(self.games)
        self.old = cpu()
        self.start = self.last = time.monotonic()
        self.message = ''

    def state(self):
        return dict(n=len(self.games),pids=[i.split('-')[0] for i in self.games],fields=fields,
                    live=self.live,solo=self.solo,dual=self.dual,active=self.active,
                    elapsed=int(self.last-self.start) if self.active else 0,duration=self.duration,
                    message=self.message,pending=self.pending,files=self.files,history=self.history)

PAGE = r"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>PSMS · Client Manager</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#0b111a;color:#edf2fa;font:15px system-ui}
aside{position:fixed;width:190px;background:#101a27;height:100%;padding:22px 14px;border-right:1px solid #243346}
h2{letter-spacing:3px;margin:0 10px 26px}b,small{color:#63e3c0}small{font-size:11px;letter-spacing:1.3px}
main{margin-left:190px;padding:20px 4%;max-width:1250px}nav{display:flex;gap:5px;border-bottom:1px solid #29384b;padding-bottom:10px;overflow:auto}
button{font:inherit;white-space:nowrap;border:0;border-radius:7px;padding:10px 13px;background:transparent;color:#adbdcf;cursor:pointer}
button:hover,.on{background:#203346;color:white}aside button{display:block;width:100%;text-align:left;margin-bottom:5px}
button:disabled{color:#79899e;cursor:default;background:transparent}button:disabled:after{content:' · soon';font-size:11px}
h1{margin:16px 0;font-size:26px}section,article{background:#121e2d;border:1px solid #26364b;padding:16px;border-radius:12px;margin:14px 0}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}article{margin:0;color:#abbdd2}strong{display:block;color:white;font-size:23px;margin-top:5px}
p,footer{color:#a3b5ca;line-height:1.5}#go{background:#62dfbd;color:#09251f;font-weight:bold}
table{width:100%;text-align:right;border-collapse:collapse}td,th{padding:8px;border-bottom:1px solid #283749}td:first-child,th:first-child{text-align:left}
progress{width:100%;accent-color:#62dfbd}svg{width:100%;height:90px;background:linear-gradient(#24384e 1px,transparent 1px) 0 0/100% 50%}
footer{font-size:13px;overflow-wrap:anywhere}#warn{color:#ffcb87}
@media(max-width:850px){aside{position:static;width:auto;height:auto;display:flex;overflow:auto;padding:8px}aside button{width:auto}h2{margin:6px}main{margin:0;padding:12px}.grid{grid-template-columns:repeat(2,1fr)}}
</style>
<aside><h2>PSMS<b>.</b></h2><button disabled>Dashboard</button><button disabled>Servers</button><button id=manager onclick="view(false)">Client Manager</button><button id=insights onclick="view(true)">Analytics</button><button disabled>Backups</button><button disabled>Settings</button></aside>
<main><nav><button class=on>FFXI · Local</button><button disabled>AzerothCore</button><button disabled>＋ Add server</button></nav>
<h1>Final Fantasy XI <small> &nbsp; LOCAL / 127.0.0.1</small></h1>
<nav><button disabled>Overview</button><button disabled>Server Controls</button><button id=client onclick="view(false)">Clients</button><button disabled>Accounts</button><button disabled>Mods</button><button id=analytics onclick="view(true)">Analytics</button></nav>
<section><small id=phase></small><p id=guide></p><progress hidden id=bar></progress>
<button id=go></button><button id=reset onclick="send('reset')">New run</button>
<p id=warn></p><div id=status></div></section>
<div class=grid id=cards></div>
<section id=chart><small>HOST CPU · LAST 90 SAMPLES · 0–100%</small><svg viewBox="0 0 900 100" preserveAspectRatio=none><polyline id=line stroke="#63e3c0" stroke-width="2" fill="none"/></svg></section>
<section><small>MEAN USAGE · DUAL MINUS SOLO</small><table><thead><tr><th>Metric</th><th>Solo</th><th>Dual</th><th>Change</th></tr></thead><tbody id=rows></tbody></table></section>
<footer>Host totals include LandSandBoat and other apps. Game RSS sums matching process memory and may double-count shared pages. CPU and GPU changes are percentage points. A dash means unavailable. Exit games normally. New run clears the comparison and keeps saved CSVs.<p id=files></p></footer></main>
<script>
const $=id=>document.getElementById(id), fmt=v=>v==null?'—':v.toFixed(1)
function view(a){
 for(let id of ['manager','client'])$(id).className=a?'':'on'
 for(let id of ['insights','analytics'])$(id).className=a?'on':''
 $('chart').hidden=!a
}
view(false)
let busy=false
async function send(action=''){
 if(busy)return
 busy=true
 try{
 let r=await fetch('/TOKEN/'+action,{method:'POST'})
 let s=await r.json()
 $('warn').textContent=s.message
 $('status').textContent=s.n+' matching process'+(s.n===1?'':'es')+(s.n?' · PID '+s.pids.join(', '):'')
 let [key,label,tip]=s.active?['cancel','Cancel capture','Recording '+s.active+' · '+s.elapsed+' / '+s.duration+' s. Keep playing.']:
 s.dual?['','', 'Comparison ready. Review changes below.']:
 s.pending?['retry','Clear launch wait','Waiting for the game. Only clear after a failed launch.']:
 s.n===0?['launch','Launch client 1','Start the local server and Steam. Client 1 uses your FFXI — Private Server Steam shortcut.']:
 s.n===1&&!s.solo?['solo','Record solo','Confirm one character is in-world. Play a repeatable route for three minutes.']:
 s.n===1?['launch','Launch client 2','Keep client 1 online. Use the FFXI — Private Server 2 Steam shortcut and a separate account. Disable background gamepad input in FFXI Config.']:
 s.n===2&&s.solo?['dual','Record together','Alt+Tab between games. Confirm only the focused character responds in both directions. Party up, set follow and repeat the route with client 1 focused.']:
 ['','','Return to one game process to start a baseline. Check for extra loaders.']
 $('phase').textContent=s.dual?'COMPLETE':s.solo?'02 / PARTY':'01 / SOLO BASELINE'
 $('guide').textContent=tip
 $('go').hidden=!key
 $('go').textContent=label
 $('go').onclick=()=>send(key)
 $('reset').hidden=!!s.active||!s.solo
 $('bar').hidden=!s.active
 $('bar').value=s.elapsed/s.duration
 $('cards').innerHTML=s.fields.slice(0,4).map((f,i)=>'<article>'+f+'<strong>'+fmt(s.live[i])+'</strong></article>').join('')
 $('line').setAttribute('points',s.history.map((v,i)=>[900-(s.history.length-1-i)*10,100-v].join(',')).join(' '))
 $('rows').innerHTML=s.fields.map((f,i)=>{
 let a=s.solo?.[i],b=s.dual?.[i],d=a==null||b==null?null:b-a
 return '<tr><td>'+f+'</td><td>'+fmt(a)+'</td><td>'+fmt(b)+'</td><td><b>'+(d>0?'+':'')+fmt(d)+'</b></td></tr>'
 }).join('')
 $('files').textContent=s.files.join(' · ')
 }catch(e){$('warn').textContent='Dashboard disconnected. Check the PSMS terminal.'}
 finally{busy=false}
}
send();setInterval(()=>send(),1000)
</script>"""

class Handler(BaseHTTPRequestHandler):
    timeout = 1
    def log_message(self,*args):
        pass

    def reply(self,data,kind):
        raw = data.encode()
        self.send_response(200)
        self.send_header('Content-Type',kind+'; charset=utf-8')
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Frame-Options','DENY')
        self.send_header('Content-Length',str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        if self.path!='/' or self.headers.get('Host')!=host:
            return self.send_error(404)
        self.reply(PAGE.replace('TOKEN',token),'text/html')

    def do_POST(self):
        if self.headers.get('Host')!=host or self.headers.get('Origin')!='http://'+host or not self.path.startswith('/'+token+'/'):
            return self.send_error(403)
        event = self.path.split('/')[-1]
        bench.tick()
        if event:
            try:
                bench.action(event)
            except (OSError,ValueError) as e:
                bench.message = str(e)
        self.reply(json.dumps(bench.state()),'application/json')

def serve():
    global host,bench
    bench = Bench()
    with HTTPServer(('127.0.0.1',0),Handler) as server:
        host = '127.0.0.1:'+str(server.server_port)
        server.timeout = .1
        print('http://'+host,flush=True)
        webbrowser.open('http://'+host)
        try:
            while True:
                server.handle_request()
                bench.tick()
        except KeyboardInterrupt:
            pass

if __name__=='__main__':
    serve()
