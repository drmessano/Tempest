#!/usr/bin/env python3
"""make_flasher.py - build the Yinxing flasher page: upstream's flasher (read with `git show upstream/main:flasher/index.html`,
or a file given as the first argument) with one Yinxing patch block added in front of each radio's blocks (newest first:
the Yinxing build is the default, upstream's own release is "previous version, to go back"), and the title changed.
Patches: yinxing/<RADIO>-Yinxing-<version>.json, made with ha1g_patch.py / ha2_patch.py make.
  usage: make_flasher.py [UPSTREAM_INDEX.html]      writes flasher/index.html and yinxing/flasher.html"""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VERSION = 'v1.2.0Y'
if len(sys.argv) > 1: base = open(sys.argv[1], encoding='utf-8').read()
else: base = subprocess.check_output(['git', 'show', 'upstream/main:flasher/index.html'], cwd=ROOT).decode('utf-8')
base = base.replace('<title>Tempest Flasher</title>', '<title>Tempest: Yinxing Edition</title>').replace('<h1>Tempest Flasher</h1>', '<h1>Tempest: Yinxing Edition</h1>')
for radio in ('HA1G', 'HA1UV', 'HA2'):
    p = json.load(open(os.path.join(ROOT, 'yinxing', '%s-Yinxing-%s.json' % (radio, VERSION))))
    block = '<script type="application/json" class="tpatch" id="patch-%s-%s" data-radio="%s" data-version="%s">%s</script>\n' % (
        radio, VERSION, radio, VERSION, json.dumps(p, separators=(',', ':')))
    m = re.search(r'<script type="application/json" class="tpatch" id="patch-%s-' % radio, base)
    assert m, radio
    base = base[:m.start()] + block + base[m.start():]
for out in ('flasher/index.html', 'yinxing/flasher.html'):
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(base)
print('ok', len(base))
