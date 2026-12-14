import hashlib,json,shutil
from pathlib import Path
base=Path(__file__).resolve().parent;release=base/'releases/20261214-2';m=json.loads((release/'manifest.json').read_text());p=release/m['apk'];data=p.read_bytes();assert len(data)==m['size'];assert hashlib.sha256(data).hexdigest()==m['sha256']
out=base/'output';out.mkdir(exist_ok=True);dest=out/m['apk'];shutil.copyfile(p,dest);print(dest, len(data),m['sha256'])
