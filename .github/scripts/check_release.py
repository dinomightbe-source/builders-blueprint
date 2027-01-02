"""Stops a pull request that would publish private files or a mixed-up version. Needs only Python 3 and git."""
import io, json, os, re, subprocess, sys, zipfile
APP = ['index.html', 'viewer-source.txt', 'sw.js', 'version.json', 'manifest.webmanifest', '.nojekyll',
       'icon-180.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png']
bad = []

def look(path, data):
    name = path.lower()
    if re.search(r'\.(mcstructure|mcworld|mcpack|mcaddon|mctemplate)$', name) or 'private' in os.path.basename(name) or 'textures/blocks' in name:
        bad.append(path + ': private, world, structure or texture file'); return
    if name.endswith('.zip'):
        try:
            z = zipfile.ZipFile(io.BytesIO(data))
            for n in z.namelist(): look(path + '/' + n, z.read(n))
        except zipfile.BadZipFile: bad.append(path + ': damaged zip')
    elif name.endswith(('.json', '.html', '.txt', '.js', '.md')):
        t = data.decode('utf8', 'ignore')
        if re.search(r'"format"\s*:\s*"builders-blueprint-(library|private)"', t): bad.append(path + ': library backup or private farm file')
        if re.search(r'"run"\s*:\s*"[a-z][0-9A-Z]', t): bad.append(path + ': contains a private farm map')

for root, dirs, files in os.walk('.'):
    dirs[:] = [d for d in dirs if d != '.git']
    for f in files:
        p = os.path.join(root, f)
        look(os.path.relpath(p, '.').replace(os.sep, '/'), open(p, 'rb').read())

missing = [f for f in APP if not os.path.exists(f)]
if missing: bad.append('missing app files: ' + ', '.join(missing))
else:
    info = json.load(open('version.json', encoding='utf8')); v = info['version']
    if "APPV='%s'" % v not in open('index.html', encoding='utf8').read(): bad.append('index.html is not version ' + v)
    if "'bb-%s'" % v not in open('sw.js', encoding='utf8').read(): bad.append('sw.js is not version ' + v)
    base, head = os.environ.get('BASE_REF'), os.environ.get('HEAD_REF', '')
    if base:
        git = lambda *a: subprocess.run(['git', *a], capture_output=True, text=True)
        changed = git('diff', '--name-only', 'origin/%s...HEAD' % base).stdout.split('\n')
        if set(changed) & set(APP) and not head.startswith('rollback/'):
            old = json.loads(git('show', 'origin/%s:version.json' % base).stdout or '{}').get('version', '0.0.0')
            num = lambda s: tuple(int(x) for x in s.split('.'))
            if num(v) <= num(old): bad.append('version %s must be higher than the published %s' % (v, old))
            if info.get('channel') != 'stable': bad.append('version.json must say "channel": "stable"')
print('\n'.join(bad) or 'Release check passed.')
sys.exit(bool(bad))
