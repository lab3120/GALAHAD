import json,sys,urllib.request,urllib.error
from pathlib import Path
from datetime import datetime,timezone
base=sys.argv[1].rstrip('/')
headers={'User-Agent':'Lab3120-read-ask-check/1.0','Content-Type':'application/json','Accept':'application/json, text/event-stream'}
def get(path):
 try:q=urllib.request.urlopen(urllib.request.Request(base+path,headers=headers),timeout=30)
 except urllib.error.HTTPError as e:q=e
 with q:return q.code,json.load(q)
def rpc(method,params=None):
 packet={'jsonrpc':'2.0','id':1,'method':method}
 if params is not None:packet['params']=params
 with urllib.request.urlopen(urllib.request.Request(base+'/mcp',data=json.dumps(packet).encode(),headers=headers),timeout=30) as q:
  data=json.load(q);assert 'error' not in data,data;return data['result']
for key in ['operator-3120-linkedin-irl','operator-3120-linkedin-url']:
 status,data=get('/read-ask/'+key);assert status==200 and data['record']['value']=='https://www.linkedin.com/in/cgaughan83/'
assert get('/read-ask/unknown-public-record')[0]==404
assert get('/read-ask/private/config')[0]==400
init=rpc('initialize',{'protocolVersion':'2025-03-26','capabilities':{},'clientInfo':{'name':'read-ask-check','version':'1'}})
tools=rpc('tools/list');assert {x['name'] for x in tools['tools']}=={'resolve','read_ask'}
for key in ['operator-3120-linkedin-irl','operator-3120-linkedin-url']:
 data=rpc('tools/call',{'name':'read_ask','arguments':{'key':key}})
 assert not data.get('isError') and data['structuredContent']['record']['value']=='https://www.linkedin.com/in/cgaughan83/'
assert rpc('tools/call',{'name':'read_ask','arguments':{'key':'unknown-public-record'}}).get('isError')
home=rpc('tools/call',{'name':'resolve','arguments':{'tag':'homepage'}});assert '/HOME' in json.dumps(home)
show=rpc('tools/call',{'name':'resolve','arguments':{'tag':'showtime'}});assert show['structuredContent']['matches']==[]
receipt={'checked_at':datetime.now(timezone.utc).isoformat(),'base':base,'checks':['GET canonical key','GET alias','404 unknown key','400 malformed key','MCP initialize','MCP tools/list resolve+read_ask','MCP read_ask both keys','MCP unknown key returns error','existing HOME resolution','SHOWTIME excluded'],'result':'passed','server':init['serverInfo']}
name='Live Read-Ask Verification.json' if base=='https://mcp.lab3120.earth' else 'Preview Read-Ask Verification.json'
(Path(__file__).parent/name).write_text(json.dumps(receipt,indent=2),encoding='utf-8')
print(json.dumps(receipt,indent=2))
