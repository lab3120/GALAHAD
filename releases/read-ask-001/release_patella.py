from pathlib import Path
from datetime import datetime,timezone
import base64,hashlib,json,subprocess
ROOT=Path(__file__).resolve().parent
CODE=ROOT/'patella.py'
payload=base64.b64encode(CODE.read_bytes()).decode()
record=json.loads((ROOT.parents[1]/'public-holds'/'operator-3120-linkedin-irl.json').read_text(encoding='utf-8'))
script='''from pathlib import Path
import base64,hashlib,json,os,shutil,sqlite3,subprocess
os.umask(0o077)
base=Path('/home/ubuntu/patella-3120').resolve()
backup=base/'release-backups'/'public-read-ask-001'
assert backup.resolve().is_relative_to(base)
assert not backup.exists(), 'Existing release backup; inspect before retry.'
code=base/'patella.py';config=base/'config.json';db=base/'exchanges.sqlite'
original=code.read_bytes()
assert hashlib.sha256(original).hexdigest()=='e7498d6ab6118c0ec3ae6a39feed37dfb5db2ac3c17785246b2a746906c45d04', 'Remote code drift.'
new=base64.b64decode(PAYLOAD)
compile(new,str(code),'exec')
backup.mkdir(parents=True,mode=0o700)
shutil.copy2(code,backup/'patella.before.py')
shutil.copy2(config,backup/'config.before.json');os.chmod(backup/'config.before.json',0o600)
with sqlite3.connect('file:'+str(db)+'?mode=ro',uri=True) as source:
 count=source.execute('SELECT count(*) FROM exchanges').fetchone()[0]
 with sqlite3.connect(backup/'exchanges.before.sqlite') as dest:source.backup(dest)
os.chmod(backup/'exchanges.before.sqlite',0o600)
cfg=json.loads(config.read_text());assert cfg.get('maintenance_mode') is True
record=PUBLIC_RECORD
cfg['public_read_holds']=[row for row in cfg.get('public_read_holds',[]) if row.get('key')!=record['key']]+[record]
temp=base/'patella.next.py';temp.write_bytes(new);temp.replace(code)
temp=base/'config.next.json';temp.write_text(json.dumps(cfg,indent=2)+'\\n');os.chmod(temp,0o600);temp.replace(config)
try:
 subprocess.run(['sudo','-n','systemctl','restart','patella-3120.service'],check=True,capture_output=True,timeout=25)
 subprocess.run(['systemctl','is-active','--quiet','patella-3120.service'],check=True,timeout=10)
except Exception:
 shutil.copy2(backup/'patella.before.py',code);shutil.copy2(backup/'config.before.json',config)
 subprocess.run(['sudo','-n','systemctl','restart','patella-3120.service'],capture_output=True,timeout=25)
 raise RuntimeError('Service activation failed; code and config restored. Database unchanged.')
with sqlite3.connect('file:'+str(db)+'?mode=ro',uri=True) as connection:
 after=connection.execute('SELECT count(*) FROM exchanges').fetchone()[0]
assert after>=count, 'Exchange count decreased unexpectedly.'
print(json.dumps({'service':'patella-3120','mode':'maintenance','backup':str(backup),'database_rows_before':count,'database_rows_after':after,'code_sha256':hashlib.sha256(code.read_bytes()).hexdigest(),'secrets':'Config and database recovery copies remain on-host, mode 0600.'}))
'''.replace('PAYLOAD',repr(payload)).replace('PUBLIC_RECORD',repr(record))
cmd=['ssh','-o','BatchMode=yes','-o','StrictHostKeyChecking=yes','-o','ConnectTimeout=8','-i',str(Path.home()/'.ssh/oci_recovery_ed25519'),'ubuntu@100.102.79.2','python3 -']
p=subprocess.run(cmd,input=script.encode(),capture_output=True,timeout=60)
if p.returncode:raise RuntimeError('Scoped Patella release failed; inspect remote state. No secrets returned.')
receipt=json.loads(p.stdout.decode());receipt['released_at']=datetime.now(timezone.utc).isoformat()
(ROOT/'Patella Release Receipt.json').write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
