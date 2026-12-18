#!/usr/bin/env python3
"""make_flasher.py - build the Yinxing flasher page: upstream's flasher (read with `git show upstream/main:flasher/index.html`,
or a file given as the first argument) with upstream's patch blocks replaced by one Yinxing patch per radio, and the title changed.
Patches: yinxing/<RADIO>-Yinxing-<version>.json, made with ha1g_patch.py / ha2_patch.py make.
  usage: make_flasher.py [UPSTREAM_INDEX.html]      writes flasher/index.html and yinxing/flasher.html"""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VERSIONS = {'HA1G': 'v1.2.0Y', 'HA1UV': 'v1.2.0Y', 'HA2': 'v1.2.1Y'}   # each radio is versioned on its own
if len(sys.argv) > 1: base = open(sys.argv[1], encoding='utf-8').read()
else: base = subprocess.check_output(['git', 'show', 'upstream/main:flasher/index.html'], cwd=ROOT).decode('utf-8')
base = base.replace('<title>Tempest Flasher</title>', '<title>Tempest: Yinxing Edition</title>').replace('<h1>Tempest Flasher</h1>', '<h1>Tempest: Yinxing Edition</h1>')
base = re.sub(r'<script type="application/json" class="tpatch".*?</script>\n', '', base, flags=re.S)   # upstream's own releases
blocks = ''
for radio in ('HA1G', 'HA1UV', 'HA2'):
    VERSION = VERSIONS[radio]
    p = json.load(open(os.path.join(ROOT, 'yinxing', '%s-Yinxing-%s.json' % (radio, VERSION))))
    blocks += '<script type="application/json" class="tpatch" id="patch-%s-%s" data-radio="%s" data-version="%s">%s</script>\n' % (
        radio, VERSION, radio, VERSION, json.dumps(p, separators=(',', ':')))
m = re.search(r'<!-- Mod patches.*?-->\n', base, re.S); assert m
base = base[:m.end()] + blocks + base[m.end():]
for out in ('flasher/index.html', 'yinxing/flasher.html'):
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(base)
print('ok', len(base))
