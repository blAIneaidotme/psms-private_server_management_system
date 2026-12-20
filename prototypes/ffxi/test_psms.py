"""Linux integration check with temporary stand-ins. Run python3 test_psms.py."""
import subprocess, tempfile, shutil, time, csv
from pathlib import Path
from unittest.mock import patch
import psms as p

with tempfile.TemporaryDirectory() as d, patch.object(p,'output',Path(d)):
    exe = p.output/'xiloader.exe'
    shutil.copy('/bin/sleep',exe)
    b = p.Bench()
    assert not b.games, 'Close actual clients before this test'
    b.duration = 2
    jobs = []
    def launch(slot):
        jobs.append(subprocess.Popen([exe,'40']))
    def tick():
        time.sleep(1.05)
        b.tick()
    try:
        with patch.object(p,'launch',launch):
            b.action('launch')
            tick()
            assert len(b.games)==1
            try:
                b.action('launch')
            except ValueError:
                pass
            else:
                raise AssertionError('Premature launch')
            b.action('solo')
            tick()
            tick()
            assert b.solo
            b.action('launch')
            tick()
            b.action('dual')
            jobs[-1].terminate()
            jobs[-1].wait()
            tick()
            assert not b.active and not b.dual and b.solo
            b.action('launch')
            tick()
            b.action('dual')
            tick()
            tick()
            assert b.dual and len(b.files)==2
            for path in b.files:
                with open(path) as stream:
                    assert len(list(csv.reader(stream)))==3
            print('PASS: solo, launch gate, interrupted dual, retry, CSV exports')
    finally:
        for j in jobs:
            j.terminate()
            j.wait()

with tempfile.TemporaryDirectory() as d, patch.object(p, 'steam', Path(d)):
    path = Path(d)/'userdata/1/config/shortcuts.vdf'
    path.parent.mkdir(parents=True)
    loader = p.prefix/'pfx/drive_c/Program Files (x86)/PlayOnline/SquareEnix/PlayOnlineViewer/xiloader.exe'
    def entry(i, appid, exe):
        return (b'\x00'+str(i).encode()+b'\0\x02appid\0'+appid.to_bytes(4,'little')
                +b'\x01AppName\0FFXI \0\x01Exe\0"'+bytes(exe)+b'"\0\x00tags\0\x08\x08')
    first = b'\0shortcuts\0'+entry(0, 123, loader.with_name('pol.exe'))
    second = entry(1, 0xf0123456, loader)
    path.write_bytes(first+second+b'\x08\x08')
    with patch.object(p.subprocess,'Popen') as start, patch.dict(p.os.environ,PSMS_PREFIX_1=str(p.prefix)):
        p.launch(1)
        start.assert_called_once_with(['steam','steam://rungameid/'+str(0xf012345602000000)])
    third = entry(2, 456, loader).replace(b'FFXI ', b'FFXI 2')
    path.write_bytes(first+second+third+b'\x08\x08')
    with patch.object(p.subprocess,'Popen') as start, patch.dict(p.os.environ,PSMS_PREFIX_2=str(p.prefix)):
        p.launch(2)
        start.assert_called_once_with(['steam','steam://rungameid/'+str((456 << 32) | 0x02000000)])
    private = second.replace(b'FFXI ', 'FFXI — Private Server'.encode())
    path.write_bytes(first+private+third+b'\x08\x08')
    assert p.steam_uri(loader).endswith(str(0xf012345602000000))
    assert p.steam_uri(loader,'FFXI 2').endswith(str((456 << 32) | 0x02000000))
    isolated = third.replace(b'/proton-private/', b'/proton-private-2/')
    path.write_bytes(first+private+isolated+b'\x08\x08')
    with patch.object(p.subprocess,'Popen') as start, patch.dict(p.os.environ,clear=True):
        p.launch(1)
        start.assert_called_with(['steam','steam://rungameid/'+str(0xf012345602000000)])
        p.launch(2)
        start.assert_called_with(['steam','steam://rungameid/'+str((456 << 32) | 0x02000000)])
    renamed = isolated.replace(b'FFXI 2', 'FFXI — Private Server 2'.encode())
    path.write_bytes(first+private+renamed+b'\x08\x08')
    with patch.object(p.subprocess,'Popen') as start, patch.dict(p.os.environ,clear=True):
        p.launch(2)
        start.assert_called_once_with(['steam','steam://rungameid/'+str((456 << 32) | 0x02000000)])
    numbered = second.replace(b'FFXI ', 'FFXI — Private Server 1'.encode())
    path.write_bytes(first+numbered+renamed+b'\x08\x08')
    with patch.object(p.subprocess,'Popen') as start, patch.dict(p.os.environ,clear=True):
        p.launch(1)
        start.assert_called_with(['steam','steam://rungameid/'+str(0xf012345602000000)])
        p.launch(2)
        start.assert_called_with(['steam','steam://rungameid/'+str((456 << 32) | 0x02000000)])
    spaced = second.replace(b'FFXI ', 'FFXI \u00a0'.encode()) + third.replace(b'FFXI 2', 'FFXI\u00a0 2'.encode())
    path.write_bytes(first+spaced+b'\x08\x08')
    assert p.steam_uri(loader).endswith(str(0xf012345602000000))
    assert p.steam_uri(loader,'FFXI 2').endswith(str((456 << 32) | 0x02000000))
    for data in (first,first+second+entry(2,456,loader),b'bad file'):
        path.write_bytes(data+b'\x08\x08')
        try:
            p.steam_uri(loader)
        except ValueError:
            continue
        raise AssertionError('Unexpected shortcut accepted')
    print('PASS: Steam shortcut selection and invalid data handling')
