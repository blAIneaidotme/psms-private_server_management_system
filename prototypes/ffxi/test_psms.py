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
