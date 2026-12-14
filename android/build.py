#!/usr/bin/env python3
import argparse,hashlib,os,subprocess,shutil,zipfile,urllib.request
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--keystore',required=True);p.add_argument('--password-file',required=True);p.add_argument('--out',default='android/output');a=p.parse_args()
repo=Path(__file__).resolve().parents[1];work=repo/'android/.build';work.mkdir(parents=True,exist_ok=True);target=work/'app'
for name,url in {'apktool.jar':'https://github.com/iBotPeaches/Apktool/releases/download/v2.11.1/apktool_2.11.1.jar','signer.jar':'https://github.com/patrickfav/uber-apk-signer/releases/download/v1.3.0/uber-apk-signer-1.3.0.jar','acorn.cjs':'https://cdn.jsdelivr.net/npm/acorn@8.14.1/dist/acorn.js'}.items():
 f=work/name
 if not f.exists():urllib.request.urlretrieve(url,f)
 assert hashlib.sha256(f.read_bytes()).hexdigest()==__import__('json').loads((repo/'android/tool-checksums.json').read_text())[name], 'Tool checksum mismatch: '+name
if target.exists():shutil.rmtree(target)
with zipfile.ZipFile(repo/'android/source.zip') as z:z.extractall(target)
assets=target/'assets';shutil.copytree(repo/'dist/play/real-theatre',assets)
subprocess.run(['node',str(target/'refresh-runtime.cjs'),str(repo),str(work/'acorn.cjs'),str(assets/'index.html')],check=True)
subprocess.run(['node',str(repo/'android/bundle-video.cjs'),str(assets/'index.html')],check=True)
subprocess.run(['java','-jar',str(work/'apktool.jar'),'b',str(target),'-p',str(work/'framework'),'-o',str(work/'unsigned.apk')],check=True)
pw=Path(a.password_file).read_text().strip();dest=repo/a.out;dest.mkdir(parents=True,exist_ok=True)
r=subprocess.run(['java','-jar',str(work/'signer.jar'),'--apks',str(work/'unsigned.apk'),'--ks',str(Path(a.keystore).resolve()),'--ksAlias','real-theatre-next','--ksPass',pw,'--ksKeyPass',pw,'--out',str(dest)],capture_output=True,text=True)
print((r.stdout+r.stderr).replace(pw,'[REDACTED]'));r.check_returncode()
print('APK directory:',dest)
