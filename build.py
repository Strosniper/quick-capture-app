"""Builds the installable web copy from ../Quick Capture.html. Edit that file, then run: python build.py"""
import io, pathlib
here = pathlib.Path(__file__).parent
s = (here.parent / 'Quick Capture.html').read_text(encoding='utf-8')
head = '<link rel="manifest" href="manifest.webmanifest">\n<link rel="icon" href="icon-192.png">\n<link rel="apple-touch-icon" href="icon-192.png">\n</head>'
body = "<script>if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});</script>\n</body>"
assert s.count('</head>') == 1 and s.count('</body>') == 1
(here / 'index.html').write_text(s.replace('</head>', head).replace('</body>', body), encoding='utf-8')
print('built index.html')
