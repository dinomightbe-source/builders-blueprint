"""Opens the app in headless Chrome and checks that it really starts."""
import functools, http.server, json, shutil, subprocess, sys, threading
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory='.'))
threading.Thread(target=s.serve_forever, daemon=True).start()
chrome = next(c for c in (shutil.which(n) for n in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser')) if c)
r = subprocess.run([chrome, '--headless=new', '--no-sandbox', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
                    '--virtual-time-budget=8000', '--dump-dom', 'http://127.0.0.1:%d/' % s.server_port], capture_output=True, text=True, timeout=120)
need = ['<body data-tab="', "APPV='%s'" % json.load(open('version.json'))['version']]
bad = [n for n in need if n not in r.stdout]
print('The app did not start. Missing: %s' % bad if bad else 'The app starts.')
sys.exit(bool(bad))
