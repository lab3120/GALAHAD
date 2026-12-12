from pathlib import Path
import json,sys,tempfile,threading,unittest,urllib.request,urllib.error
sys.path.insert(0,r'C:\Users\ctgau\Dropbox\_SHATTERDOME\BAY-001\ANTIGONUS\_KUPO\-EARPIECE')
from patella import Handler,ThreadingHTTPServer,connect
class ReadAskTest(unittest.TestCase):
 def test_public_hold_and_maintenance_boundaries(self):
  record=json.loads((Path(__file__).parents[2]/'public-holds'/'operator-3120-linkedin-irl.json').read_text())
  with tempfile.TemporaryDirectory() as t:
   server=ThreadingHTTPServer(('127.0.0.1',0),Handler);server.db=str(Path(t)/'test.sqlite');connect(server.db).close()
   server.config={'maintenance_mode':True,'maintenance_notice':'maintenance','public_read_holds':[record]}
   thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
   base='http://127.0.0.1:'+str(server.server_port)
   def get(path):
    try:q=urllib.request.urlopen(base+path,timeout=3)
    except urllib.error.HTTPError as e:q=e
    with q:return q.code,q.read()
   try:
    for key in [record['key'],*record['aliases']]:
     status,body=get('/read-ask/'+key);self.assertEqual(status,200)
     self.assertEqual(json.loads(body)['record'],record)
    for path,status in [('/read-ask/unknown',404),('/read-ask/secret/config',400),('/read-ask/https%3A%2F%2Fevil.test',400),('/trot/fixture',503),('/callback-register/fixture',503)]:
     self.assertEqual(get(path)[0],status)
    self.assertEqual(json.loads(get('/health')[1])['mode'],'maintenance')
    with connect(server.db) as db:self.assertEqual(db.execute('SELECT count(*) FROM exchanges').fetchone()[0],0)
   finally:server.shutdown();server.server_close();thread.join(3)
if __name__=='__main__':unittest.main()
