"""Builds the version for its own website from ../app into ../docs. Usage: python3 web/build.py"""
import sys,re,shutil,json,hashlib,pathlib
H=pathlib.Path(__file__).resolve().parent;SRC=H.parent/'app';OUT=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else H.parent/'docs'
shutil.rmtree(OUT,ignore_errors=True);shutil.copytree(SRC,OUT)
for f in(H/'extra').iterdir():
    if f.name!='sw.template.js':shutil.copy(f,OUT/f.name)
p=OUT/'index.html';s=p.read_text()
s=s.replace('<html lang="en">','<html lang="en" data-web>',1);s=re.sub(r'<meta name="claude:search"[^>]*>','<meta name="description" content="Learn music theory and train your ear, step by step.">\n<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="icon-180.png"><link rel="icon" href="icon-192.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="Music trainer">',s,count=1)
s=s.replace('</body>',"<script>if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js');navigator.storage?.persist?.()</script></body>",1)
assert 'data-web>' in s and 'manifest' in s and 'sw.js' in s
p.write_text(s)
fs=['./']+sorted(f.relative_to(OUT).as_posix() for f in OUT.rglob('*') if f.is_file() and f.name!='index.html')
v=hashlib.sha1(b''.join(f.read_bytes() for f in sorted(OUT.rglob('*')) if f.is_file())).hexdigest()[:10]
(OUT/'sw.js').write_text((H/'extra/sw.template.js').read_text().replace('__VERSION__',v).replace('__FILES__',json.dumps(fs)));(OUT/'.nojekyll').touch()
print('built',v,len(fs),'files')
