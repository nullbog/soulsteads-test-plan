#!/usr/bin/env python3
"""Actual released products; synthetic local provider and test participants only.
One HTTP client closes after admission; real Harness ACP owner keeps running.
The separate reviewer is an authorized Workboard actor, not a simulated review.
HTTP is the default; browser is a separately qualified lane. No external provider,
external notification, or multiuser claim.
"""
from personal_vertical_browser import BrowserDriver, BrowserUnavailable
from personal_vertical_fixture import ProviderHandler, ProviderServer, cleanup_fixture, goal_matches
import argparse, platform, hashlib, http.client, http.server, json, os, pathlib, secrets, signal, socket, subprocess, sys, tempfile, threading, time, urllib.parse
if not __debug__:
    raise SystemExit("Do not run with Python optimization: fixture assertions are required")
if platform.system() != "Linux" or platform.machine() != "x86_64":
    raise SystemExit("This fixture qualifies exact Linux x86_64 releases only")
parser = argparse.ArgumentParser(description=__doc__)
pins = {
    "messaging": ("soulsteads-agent-messaging 0.7.0", "836c390c231a69642251e48c38a0fd96c2d7fda26cc0041826188bd490112b77"),
    "harness": ("soulsteads-harness 0.3.0", "419a1f08191338127a0d2378936a28b479066b819a70f3f77d710629ce777662"),
    "workboard": ("soulsteads-workboard 0.5.0", "04562b72dd2755319f608330780ed2bd16c73de6750a39b007598149c22795b3"),
}
for product in pins:
    parser.add_argument("--" + product, required=True, type=pathlib.Path,
                        help="Path to the exact verified released executable")
parser.add_argument("--messaging-version", choices=("0.7.0", "0.8.0"), default="0.7.0",
                    help="Stable control (default) or separately pinned prerelease canary")
parser.add_argument('--harness-version', choices=('0.3.0', '0.2.0'), default='0.3.0',
                    help='Default reviewed-job control or exact Manager catalog version')
parser.add_argument('--new-release-lane', choices=('eager-reviewed', 'deferred-refusal'),
                    help='Separate exact 0.9/0.4/0.6 Linux prerelease lane; historical controls unchanged')
parser.add_argument('--client', choices=('http', 'browser'), default='http')
parser.add_argument('--chromedriver', type=pathlib.Path)
parser.add_argument('--chrome', type=pathlib.Path)
options = parser.parse_args()
if options.new_release_lane and (options.messaging_version != '0.7.0' or options.harness_version != '0.3.0' or (options.new_release_lane == 'deferred-refusal' and options.client != 'http')):
    parser.error('New-release lanes use their own exact pins; deferred refusal uses HTTP only')
if options.harness_version == '0.2.0' and (options.messaging_version != '0.7.0' or options.client != 'http'):
    parser.error('Harness v0.2.0 is admitted only in the distinct Messaging v0.7.0 Manager-catalog HTTP control')
if options.harness_version == '0.2.0':
    pins['harness'] = ('soulsteads-harness 0.2.0', '1b6f9b9d006550527e1b72c2191c52512147366bc0c0defc2e10dcf3be57da98')
qualification_lane = ('manager_catalog_control' if options.harness_version == '0.2.0' else
                      'stable_control' if options.messaging_version == '0.7.0' else 'prerelease_canary')
if options.client == 'browser':
    if options.new_release_lane:
        if not options.chrome:
            raise SystemExit('BLOCKED: exact preinstalled Chrome executable path is required')
        try:
            from personal_vertical_playwright import BrowserDriver, BrowserUnavailable
        except ImportError:
            print(json.dumps({'result':'BLOCKED','reason':'Playwright or psutil unavailable'}))
            raise SystemExit(78)
    elif not (options.chromedriver and options.chrome):
        raise SystemExit('BLOCKED: preinstalled Chrome and ChromeDriver paths are required')
if options.messaging_version == "0.8.0":
    pins["messaging"] = ("soulsteads-agent-messaging 0.8.0", "39acc56eb20b21c18c7c0d91dd96f57ad8de749c43da859a3fbc620a670ed4cb")
if options.new_release_lane:
    pins = {
        "messaging": ("soulsteads-agent-messaging 0.9.0", "e832e4fe3905c57cb26abb1c34a6823b8d384730b8ff7fdcfeaa46e09eba6058"),
        "harness": ("soulsteads-harness 0.4.0", "dbe89a3e41cf2662e98c33c41f8f53e67732fa884ab79a359a7bd5f0229b68a5"),
        "workboard": ("soulsteads-workboard 0.6.0", "1a42d6f9d261cc35b2b6d31c5d258827081daf031dc85be07f9b6a46ab0ef7d8"),
    }
    qualification_lane = "new_linux_prerelease_" + options.new_release_lane
eager = options.new_release_lane == 'eager-reviewed'
refusal = options.new_release_lane == 'deferred-refusal'
CAP_MESSAGE = 'deferred MCP schema allowance reached (8 selections, 32 KiB total); use an already selected tool or report which additional tool is needed'
REFUSAL_TEXT = 'The documented deferred schema budget prevented the approved Workboard tool selection.'
class ExpectedDeferredRefusal(Exception):
    pass
binaries = {}
for product, (version, binary_digest) in pins.items():
    path = getattr(options, product).resolve(strict=True)
    if not path.is_file() or not os.access(path, os.X_OK):
        raise SystemExit(f"{product}: expected a regular executable")
    with path.open("rb") as source:
        actual = hashlib.file_digest(source, "sha256").hexdigest()
    if actual != binary_digest:
        raise SystemExit(f"{product}: binary SHA-256 does not match the release pin")
    binaries[product] = path
msg, har, wb = (binaries[name] for name in pins)
fixture = tempfile.TemporaryDirectory(prefix="soulsteads-personal-vertical-")
root = pathlib.Path(fixture.name)
root.chmod(0o700)
for name in ('home','workspace','harness-state','messaging-work','messaging-agents','messaging-agents/worker'):
    (root/name).mkdir(mode=0o700)
workspace=root/'workspace'; artifact=workspace/'report.txt'; expected=b'personal-assistant-fixture-report\n'; digest=hashlib.sha256(expected).hexdigest()
env={'PATH':'/usr/bin:/bin','HOME':str(root/'home'),'LANG':'C.UTF-8'}
db=root/'board.sqlite3'
procs=[]; logs=[]; secrets_to_redact=[]
def safe(x):
    s=str(x)
    for token in secrets_to_redact:
        s=s.replace(token,'[redacted-fixture-secret]')
    return s
def run(args, extra=None):
    p=subprocess.run([str(x) for x in args],cwd=root,env={**env,**(extra or {})},capture_output=True,text=True,timeout=25)
    if p.returncode!=0: raise RuntimeError('command failed: '+pathlib.Path(args[0]).name+' (exit '+str(p.returncode)+')')
    return p.stdout
def board(op,actor=None,auth=None,**fields):
    args=[wb,'--db',db]
    if actor:args+=['--actor',actor]
    args+=['run',json.dumps({'op':op,**fields})]
    return json.loads(run(args,{'WORKBOARD_API_KEY':auth} if auth else None))['result']
def issue(key='QA-1'):
    return board('issue_get',actor='coordinator',key=key)['issue']
def port():
    with socket.socket() as s:s.bind(('127.0.0.1',0));return s.getsockname()[1]
def start(exe,args,extra,logname):
    out=(root/logname).open('w');logs.append(out)
    p=subprocess.Popen([str(exe),*[str(x) for x in args]],cwd=root,env={**env,**extra},stdin=subprocess.DEVNULL,stdout=out,stderr=subprocess.STDOUT)
    procs.append(p);return p
def stop(p):
    if p.poll() is None:
        p.terminate()
        try:p.wait(timeout=10)
        except subprocess.TimeoutExpired:p.kill();p.wait(timeout=5)
def request(port,method,path,body=None,headers=None):
    con=http.client.HTTPConnection('127.0.0.1',port,timeout=3)
    try:
        con.request(method,path,body=body,headers=headers or {})
        r=con.getresponse(); return r.status,dict(r.getheaders()),r.read()
    finally:con.close()
def wait_for(fn,label,timeout=25):
    until=time.monotonic()+timeout; last=None
    while time.monotonic()<until:
        try:
            for p in procs:
                if p.poll() is not None and p not in intentional_stops: raise RuntimeError('service exited before '+label)
            last=fn()
            if last:return last
        except (ConnectionError,TimeoutError,OSError,json.JSONDecodeError) as e:last=type(e).__name__
        time.sleep(.08)
    raise RuntimeError('timeout '+label+' last='+safe(last)[:800])
intentional_stops=set()
provider_steps=[]; errors=[]; client_closed=threading.Event(); provider_arrived=threading.Event(); fixture_aborted=threading.Event()
browser=None; browser_versions=None; browser_phase=None
provider=None; provider_thread=None
def cancelled(signum, _frame):
    raise SystemExit(128 + signum)
signal.signal(signal.SIGTERM, cancelled)
refusal_observed=threading.Event()

schema_evidence=None
fixture_phase='verify exact binary versions'
try:
    for product, (version, binary_digest) in pins.items():
        assert run([binaries[product], '--version']).strip() == version, product
    fixture_phase="Workboard fixture setup"
    board('agent_register',actor='coordinator',id='coordinator',name='Coordinator')
    board('agent_register',actor='coordinator',id='worker',name='Fixture worker')
    board('agent_register',actor='coordinator',id='reviewer',name='Independent reviewer')
    board('project_create',actor='coordinator',key='QA',name='Personal vertical fixture')
    epic=board('issue_create',actor='coordinator',project='QA',kind='epic',title='Write and review a synthetic report',assignee='worker')
    worker=board('api_key_create',actor='coordinator',agent='worker',label='Disposable worker')['api_key']
    reviewer=board('api_key_create',actor='coordinator',agent='reviewer',label='Disposable reviewer')['api_key']
    viewer='wbv_'+secrets.token_hex(32)
    secrets_to_redact.extend([worker,reviewer,viewer])
    # These actual key-authenticated local CLI operations are fixture setup.
    board('issue_transition',auth=worker,key='QA-1',expected_revision=issue()['revision'],state='ready')
    board('issue_transition',auth=worker,key='QA-1',expected_revision=issue()['revision'],state='in_progress')
    initial_revision=issue()['revision']
    if options.new_release_lane:
        # Ordinary MCP tools/list, with the same synthetic worker identity and no calls.
        requests=[{'jsonrpc':'2.0','id':1,'method':'initialize','params':{
            'protocolVersion':'2025-11-25','capabilities':{},'clientInfo':{'name':'fixture-schema-probe','version':'1'}}},
            {'jsonrpc':'2.0','id':2,'method':'tools/list'}]
        listing=subprocess.run(
            [str(wb),'--db',str(db),'mcp'],input=''.join(json.dumps(q)+'\n' for q in requests),
            cwd=root,env={**env,'WORKBOARD_API_KEY':worker},capture_output=True,text=True,timeout=10)
        assert listing.returncode==0
        tools=[json.loads(line) for line in listing.stdout.splitlines()][1]['result']['tools']
        assert len(tools)==1 and tools[0]['name']=='workboard_execute'
        compact=lambda x:json.dumps(x,separators=(',',':'),ensure_ascii=False).encode()
        size=len(compact(tools[0]['inputSchema']))
        charged=len(compact({'name':'mcp__board__workboard_execute','description':tools[0]['description'],'parameters':tools[0]['inputSchema']}))+128
        assert size==35930 and charged==36450 and 32768<charged<65536
        schema_evidence={'input_schema_bytes':size,'deferred_charge_bytes':charged,'deferred_budget_bytes':32768,'admission_limit_bytes':65536}

    fixture_phase="Workboard web readiness"
    wbport=port()
    boardproc=start(wb,['--db',db,'web','--listen',f'127.0.0.1:{wbport}'],{'WORKBOARD_DASHBOARD_VIEWER_KEY_SHA256':hashlib.sha256(viewer.encode()).hexdigest()},'board.log')
    wait_for(lambda:request(wbport,'GET','/api/issues/QA-1',headers={'Authorization':'Bearer '+viewer})[0]==200,'board')
    wb_origin=f'http://127.0.0.1:{wbport}'
    def response(message):
        return {'model':'fixture','choices':[{'message':{'role':'assistant',**message},'finish_reason':'tool_calls' if 'tool_calls' in message else 'stop'}]}
    def toolcall(name,id,args):
        return response({'content':None,'tool_calls':[{'id':id,'type':'function','function':{'name':name,'arguments':json.dumps(args)}}]})
    class Provider(ProviderHandler):
        def handle_provider_post(self):
            try:
                assert self.path=='/v1/chat/completions',self.path
                b=json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                offered={t['function']['name'] for t in b.get('tools',[])}
                stage=len(provider_steps)
                sends_refusal=refusal and stage==2
                if stage==0:
                    provider_arrived.set()
                    assert client_closed.wait(30 if options.client=='browser' else 15),'client never closed'
                    assert not fixture_aborted.is_set(),'fixture cancelled without successful admission/closure'
                    assert 'write_file' in offered,sorted(offered)
                    provider_steps.append('write_file')
                    data=toolcall('write_file','fixture-write',{'path':'report.txt','content':expected.decode()})
                elif stage==1 and not eager:
                    assert artifact.read_bytes()==expected
                    selector=next(x for x in offered if x.startswith('mcp_discover'))
                    provider_steps.append('discover_board')
                    data=toolcall(selector,'fixture-discover',{'tool':'mcp__board__workboard_execute'})
                elif sends_refusal:
                    assert 'mcp__board__workboard_execute' not in offered
                    results=[m for m in b.get('messages',[]) if m.get('role')=='tool' and m.get('tool_call_id')=='fixture-discover']
                    assert len(results)==1 and CAP_MESSAGE in str(results[0].get('content',''))
                    data=response({'content':REFUSAL_TEXT})
                elif stage==(1 if eager else 2):
                    assert artifact.read_bytes()==expected
                    assert 'mcp__board__workboard_execute' in offered,sorted(offered)
                    provider_steps.append('submit_board')
                    data=toolcall('mcp__board__workboard_execute','fixture-submit',{'op':'issue_submit','key':'QA-1','expected_revision':initial_revision,'summary':'Synthetic report written and verified by worker','evidence':[{'reference':'fixture://report.txt','summary':'Synthetic report'}],'artifact':{'version':1,'files':[{'path':'report.txt','sha256':digest}]}})
                elif stage==(2 if eager else 3):
                    state=issue()
                    assert state['state']=='in_review',safe(state)
                    provider_steps.append('assistant_final')
                    data=response({'content':'Synthetic report submitted for independent review.'})
                else:raise RuntimeError('unexpected extra provider request')
                raw=json.dumps(data).encode();self.send_response(200);self.send_header('Content-Type','application/json');self.send_header('Content-Length',str(len(raw)));self.end_headers();self.wfile.write(raw)
                if sends_refusal:
                    self.wfile.flush()
                    provider_steps.append('expected_deferred_refusal')
                    refusal_observed.set()
            except Exception as e:
                errors.append(safe(e)[:800]);self.send_error(500,'Controlled provider fixture assertion failed')
    fixture_phase="configure loopback provider and Harness"
    provider=ProviderServer(('127.0.0.1',0),Provider)
    provider_thread=threading.Thread(target=provider.serve_forever,daemon=True)
    provider_thread.start()
    model_origin=f'http://127.0.0.1:{provider.server_port}/v1'
    cfg=root/'agent.toml'
    cfg.write_text(f'''[agent]
id = "fixture"
instructions = "Perform the requested harmless report task. Use only explicitly granted tools."
[provider]
base_url = {json.dumps(model_origin)}
model = "fixture"
[grants]
workspace = {json.dumps(str(workspace))}
tools = ["write_file"]
[limits]
max_turns = 10
max_tool_calls = 10
deadline_secs = 120
mcp_max_schema_bytes = 65536
[goal]
url = {json.dumps(wb_origin)}
viewer_key_env = "WORKBOARD_VIEWER_KEY"
project = "QA"
epic = "QA-1"
created_at = {epic['created_at']}
worker = "worker"
wait_for_review = true
writer_mcp_server = "board"
writer_origin = {json.dumps(wb_origin)}
artifact_paths = ["report.txt"]
[[mcp_servers]]
name = "board"
{("defer_tools = false" + chr(10)) if eager else ""}transport = "stdio"
command = {json.dumps(str(wb))}
args = {json.dumps(["--db",str(db),"mcp"])}
env_pass = ["WORKBOARD_API_KEY"]
default_approval = "deny"
[mcp_servers.tools]
workboard_execute = "allow"
''')
    cfg.chmod(0o600)
    msgport=port(); origin=f'http://127.0.0.1:{msgport}'
    manifest=root/'gateway.json'
    manifest.write_text(json.dumps({'stateDir':str(root/'messaging-agents'),'agents':[{'id':'worker','config':{'rateLimitSeconds':0,'acp':{'defaultBackend':'soulsteads','backends':{'soulsteads':{'command':str(har),'args':['--config',str(cfg),'--home',str(root/'harness-state'),'acp'],'agentHome':str(workspace),'env':{'WORKBOARD_VIEWER_KEY':'{env:WORKBOARD_VIEWER_KEY}','WORKBOARD_API_KEY':'{env:WORKBOARD_API_KEY}'}}}}}}],'privateWorkspace':{'directory':str(root/'messaging-work'),'owner':'fixture-owner','origin':origin,'browserLogin':True,'agents':['worker'],'goalStatus':{'agent':'worker','workboardOrigin':wb_origin}}}))
    manifest.chmod(0o600)
    access=run([msg,'workspace','issue-key','--directory',root/'messaging-work']).strip();secrets_to_redact.append(access)
    extra={'WORKBOARD_VIEWER_KEY':viewer,'WORKBOARD_API_KEY':worker}
    fixture_phase="Messaging config admission and readiness"
    run([msg,'--check-config','--config',manifest],extra)
    mp=start(msg,['--serve','--config',manifest],extra,'messaging.log')
    wait_for(lambda:request(msgport,'GET','/login')[0]==200,'messaging login')
    def login():
        s,h,_=request(msgport,'POST','/login',urllib.parse.urlencode({'access_key':access}),{'Content-Type':'application/x-www-form-urlencoded','Origin':origin})
        assert s==303,s
        cookie=h['set-cookie'].split(';',1)[0] if 'set-cookie' in h else h['Set-Cookie'].split(';',1)[0];secrets_to_redact.append(cookie)
        return {'Cookie':cookie,'Origin':origin}
    fixture_phase="admit one task and close client"
    prompt='Write report.txt with the synthetic personal assistant fixture report and submit it for independent review.'
    if options.client=='browser':
        browser_phase='start driver'
        browser=BrowserDriver(options.chromedriver,options.chrome,root,env,port())
        browser_phase='open first sandboxed profile'
        first=browser.open()
        browser_phase='sign in first profile'
        first.login(origin,access)
        browser_phase='initial browser read'
        initial=first.chat(origin)
        assert initial['revision']==0 and initial.get('id') is None
        browser_phase='submit and observe browser admission'
        accepted=first.send_once(origin,prompt)
        assert provider_arrived.wait(15),'provider did not start while browser tab open'
        assert not provider_steps,'provider responded before browser closure'
        browser_versions=first.versions
        browser_phase='close admitted tab'
        first.close_last_tab()
        assert not provider_steps,'provider responded before confirmed browser closure'
        client_closed.set()
    else:
        auth=login()
        # A real authenticated HTTP request to actual released Messaging. request()
        # closes that connection, so the provider proves dispatch after closure.
        code,_,body=request(msgport,'GET','/api/agents/worker/chat',headers=auth)
        assert code==200,code
        initial=json.loads(body);assert initial['revision']==0 and initial.get('id') is None
        code,_,body=request(msgport,'POST','/api/agents/worker/chat/turns',json.dumps({'revision':0,'text':prompt}),{**auth,'Content-Type':'application/json'})
        assert code==202,(code,safe(body)[:500]);accepted=json.loads(body)
        client_closed.set()
    # The original sending connection is closed; no extra prompt or action.
    if refusal:
        fixture_phase="await sent deferred refusal response"
        def refusal_sent():
            assert not errors, 'provider failed before sending the refusal'
            return refusal_observed.is_set()
        wait_for(refusal_sent, 'sent deferred refusal response')

        fixture_phase="read settled refusal from fresh Messaging login"
        returned=login()
        assert returned['Cookie']!=auth['Cookie'], 'expected a separate owner session'
        turn_id=accepted['id']; conversation_id=accepted['conversation']
        assert turn_id and conversation_id and accepted['state']=='running'
        def settled_refusal():
            s,_,body=request(msgport,'GET','/api/agents/worker/chat',headers=returned)
            assert s==200, s
            chat=json.loads(body)
            assert chat['id']==conversation_id and chat['agent']=='worker'
            assert len(chat['turns'])==1 and chat['before'] is None
            turn=chat['turns'][0]
            assert (turn['id'],turn['conversation'],turn['text'])==(turn_id,conversation_id,prompt)
            if turn['state']=='running':
                return None
            # Harness v0.4.0 maps Blocked to an ACP error. Messaging v0.9.0
            # persists that error as interrupted, with no completed chat reply.
            assert (turn['state'],turn['reply'],turn['reply_truncated'])==('interrupted','',False)
            return turn
        settled=wait_for(settled_refusal,'one interrupted Messaging refusal turn',30)

        fixture_phase="verify settled refusal Workboard and Harness evidence"
        state=issue()
        scope={'key':'QA-1','project':'QA','created_at':epic['created_at'],
               'assignee':'worker','revision':initial_revision,'state':'in_progress',
               'submission':None,'review':None}
        assert {k:state[k] for k in scope}==scope
        status,_,body=request(wbport,'GET','/api/issues/QA-1',headers={'Authorization':'Bearer '+viewer})
        assert status==200, status
        viewed=json.loads(body)['issue']
        assert {k:viewed[k] for k in scope}==scope
        assert artifact.read_bytes()==expected
        journals=list((root/'harness-state'/'agents'/'fixture'/'sessions').glob('*.jsonl'))
        assert len(journals)==1
        rows=[json.loads(l) for l in journals[0].read_text().splitlines()]
        user,=[r for r in rows if r['kind']=='user_message']
        assert user['content']==prompt
        run_id=user['run_id']
        run_rows=[r for r in rows if r['kind'] in ('tool_attempt','tool_result','assistant_message','run_finished')]
        assert all(r['run_id']==run_id for r in run_rows)
        attempts=[r for r in run_rows if r['kind']=='tool_attempt']
        assert [(r['name'],r['call_id']) for r in attempts]==[('write_file','fixture-write'),('mcp_discover','fixture-discover')]
        results=[r for r in run_rows if r['kind']=='tool_result']
        assert [(r['attempt_id'],r['call_id'],r['status']) for r in results]==[
            (a['attempt_id'],a['call_id'],status) for a,status in zip(attempts,('ok','error'))]
        assert results[1]['content']=='ERROR: '+CAP_MESSAGE and not results[1]['truncated']
        reply,finished=run_rows[-2:]
        assert reply['kind']=='assistant_message' and reply['content']==REFUSAL_TEXT and reply['tool_calls']==[]
        assert finished['kind']=='run_finished' and finished['status']=='blocked'
        assert finished['reason'].startswith('goal_no_actionable_work:')
        assert sum(r['kind']=='run_finished' for r in run_rows)==1
        provider_request_count=provider.request_count
        assert provider_request_count==3 and not errors
        assert provider_steps==['write_file','discover_board','expected_deferred_refusal']
        result={
            'qualification_lane':qualification_lane,'result':'EXPECTED_REFUSAL',
            'release':{n:{'version':v[0],'binary_sha256':v[1]} for n,v in pins.items()},
            'schema':schema_evidence,'turn_id':turn_id,'conversation_id':conversation_id,
            'messaging_turn_state':settled['state'],'harness_session':journals[0].stem,
            'harness_run_status':finished['status'],'provider_steps':provider_steps,
            'provider_request_count':provider_request_count,'tool_attempt_count':len(attempts),
            'actual_file_writes':sum(a['name']=='write_file' for a in attempts),
            'workboard_project':state['project'],'workboard_issue':state['key'],
            'workboard_revision':state['revision'],'workboard_state':state['state'],
            'workboard_submission':state['submission'] is not None,'workboard_review':state['review'] is not None,
            'writer_attempted':False,'reviewed_completion':False,
            'note':'Intentional bounded refusal; this is not a successful reviewed-task or restart lane.',
        }
        raise ExpectedDeferredRefusal()
    fixture_phase="await real Workboard MCP submission"
    wait_for(lambda:issue()['state']=='in_review','actual Workboard MCP submission',50)
    assert artifact.read_bytes()==expected
    assert provider_steps[:(2 if eager else 3)]==(['write_file','submit_board'] if eager else ['write_file','discover_board','submit_board']),provider_steps
    before=issue();submission=before['submission']['id']
    assert before['submission']['artifact']['files']==[{'path':'report.txt','sha256':digest}],safe(before['submission'])
    # Observe actual Harness journal/status while waiting before reviewing.
    def session_path():
        paths=list((root/'harness-state'/'agents'/'fixture'/'sessions').glob('*.jsonl'))
        return paths[0] if len(paths)==1 else None
    journal=wait_for(session_path,'Harness journal')
    session=journal.stem
    def goal():
        return json.loads(run([har,'--config',cfg,'--home',root/'harness-state','goal-status',session,'--format','json'],extra))
    def waiting():
        g=goal()
        return g if goal_matches(g, session, 'waiting', 'independent_review') else None
    fixture_phase="Harness waiting for independent review"
    try: waiting_status=wait_for(waiting,'Harness waiting for independent review',35)
    except RuntimeError as e:
        if errors:raise RuntimeError('provider fixture failed '+safe(errors))
        raise
    # A different real Workboard principal independently checks exact bytes.
    assert hashlib.sha256(artifact.read_bytes()).hexdigest()==digest
    fixture_phase="independent Workboard review and Done"
    board('issue_review',auth=reviewer,key='QA-1',expected_revision=before['revision'],submission_id=submission,approved=True,note='Independent fixture reviewer checked SHA-256 '+digest)
    board('issue_transition',auth=reviewer,key='QA-1',expected_revision=issue()['revision'],state='done')
    assert issue()['state']=='done'
    fixture_phase="recover same completed result"
    # Return in a separate freshly authenticated client; not a second turn.
    if options.client=='browser':
        browser_phase='open fresh sandboxed profile'
        second=browser.open()
        browser_phase='sign in fresh profile'
        second.login(origin,access)
        assert second.profile != first.profile
        def complete():
            x=second.chat(origin);ts=x.get('turns',[])
            return x if len(ts)==1 and ts[0].get('state')=='completed' else None
        browser_phase='read one completed turn and visible transcript'
        saved=wait_for(complete,'one completed Messaging result',30)
        wait_for(lambda:second.visible_result(prompt,'Synthetic report submitted for independent review.'),
                 'actual visible browser transcript',30)
        browser_phase='close fresh tab'
        second.close_last_tab()
        browser.close()
    else:
        returned=login()
        def complete():
            s,_,b=request(msgport,'GET','/api/agents/worker/chat',headers=returned)
            if s!=200:return None
            x=json.loads(b);ts=x.get('turns',[])
            return x if len(ts)==1 and ts[0].get('state')=='completed' else None
        saved=wait_for(complete,'one completed Messaging result',30)
    saved_turn=saved['turns'][0]; assert saved_turn['id']==accepted['id']
    assert saved_turn['conversation']==accepted['conversation']
    assert goal_matches(goal(), session, 'verified'), 'selected Harness goal is not verified'
    assert provider_steps==(['write_file','submit_board','assistant_final'] if eager else ['write_file','discover_board','submit_board','assistant_final']),provider_steps
    assert not errors,errors
    journal_before_restart=journal.read_bytes()
    records=[json.loads(l) for l in journal_before_restart.splitlines()]
    writes=sum(r.get('kind')=='tool_attempt' and r.get('name')=='write_file' for r in records)
    assert writes==1,writes
    assert artifact.read_bytes()==expected
    # Unauthorized client is not a second real human: baseline singleton owner.
    unauth=request(msgport,'GET','/api/agents/worker/chat')[0]
    assert unauth in (401,403),unauth
    prior=saved_turn.copy()
    # Restart only idle Messaging, not a live ACP disconnect.
    fixture_phase="idle Messaging restart and readback"
    intentional_stops.add(mp);stop(mp)
    mp=start(msg,['--serve','--config',manifest],extra,'messaging-restart.log')
    wait_for(lambda:request(msgport,'GET','/login')[0]==200,'messaging restart')
    restored=login()
    code,_,b=request(msgport,'GET','/api/agents/worker/chat',headers=restored);assert code==200
    r=json.loads(b)
    assert r['id']==saved['id'] and len(r['turns'])==1,(r.get('id'),len(r.get('turns',[])))
    # The released API intentionally decorates turns with volatile activity availability.
    # Verify every durable field; report only the known dynamic field difference.
    post=r['turns'][0]
    delta={k for k in set(prior)|set(post) if prior.get(k)!=post.get(k)}
    assert delta <= {'activityAvailable'},delta
    assert {k:v for k,v in prior.items() if k!='activityAvailable'}=={k:v for k,v in post.items() if k!='activityAvailable'}
    assert session_path()==journal,'Harness journal identity changed after restart'
    journal_after_restart=journal.read_bytes()
    records=[json.loads(l) for l in journal_after_restart.splitlines()]
    writes=sum(r.get('kind')=='tool_attempt' and r.get('name')=='write_file' for r in records)
    assert writes==1,'Harness write count changed after restart'
    assert journal_after_restart==journal_before_restart,'Harness journal changed after restart'
    assert artifact.read_bytes()==expected,'artifact changed after restart'
    assert not errors,'provider request failed during idle restart'
    assert saved.get('goalStatus') is not None,'no live goal projection before restart'
    assert r.get('goalStatus') is None,'unexpected retained volatile goal status after restart'
    assert len(provider_steps)==(3 if eager else 4)
    # Output only fixture IDs/evidence summaries, never keys or raw provider data.
    result={'qualification_lane':qualification_lane,'messaging_release_lane':'new_linux_prerelease' if options.new_release_lane else ('stable_control' if options.messaging_version=='0.7.0' else 'prerelease_canary'),'release':{name:{'version':pin[0],'binary_sha256':pin[1]} for name,pin in pins.items()},'client':'actual Chrome tab admission and closure before first provider response; fresh browser context sign-in and visible transcript' if options.client=='browser' else 'actual authenticated HTTP; original connection closed before first provider response; no browser','browser_versions':browser_versions,'turn_id':accepted['id'],'conversation_id':accepted['conversation'],'harness_session':session,'workboard_issue':'QA-1','review_submission_id':submission,'workboard_state':issue()['state'],'artifact_sha256':digest,'workboard_artifact_manifest_verified':True,'harness_goal_verification':'verified','provider_steps':provider_steps,'actual_file_writes':writes,'result_count':1,'unauthenticated_status':unauth,'idle_messaging_restart_readback':True,'volatile_turn_fields_changed':sorted(delta),'goal_projection_clears_on_restart':True,'reviewer':'separately key-authenticated Workboard reviewer; no model reviewer','not_qualified':['Manager receipt installation/configuration']+(['actual browser closure'] if options.client=='http' else [])+['physical phone or foldable','named multiuser','external completion delivery','background persistence across live service/ACP loss','Manager status','PostgreSQL']}
    if eager:result['schema']=schema_evidence
except ExpectedDeferredRefusal:
    pass
except BrowserUnavailable:
    print(json.dumps({'result':'BLOCKED','reason':'preinstalled Chrome/ChromeDriver unavailable or normal sandboxed launch failed'}))
    raise SystemExit(78)
except Exception as e:
    # Do not dump command output, provider payloads, raw logs, or credentials.
    print(json.dumps({"result": "FAIL", "error_type": type(e).__name__,
                      "failure_line": __import__("traceback").extract_tb(e.__traceback__)[-1].lineno,
                      "fixture_phase": fixture_phase, "provider_steps_completed": provider_steps,
                      "provider_assertion_failures": len(errors), "browser_phase": browser_phase,
                      "webdriver_last_error": browser.last_error if browser else None}))
    raise SystemExit(1)
finally:
    # A wrapper timeout can arrive during teardown; don't skip later actions.
    signal.signal(signal.SIGTERM, signal.SIG_IGN)
    cleanup_errors = cleanup_fixture(
        client_closed, fixture_aborted, browser, procs, stop,
        provider.shutdown if provider_thread and provider_thread.is_alive() else None,
        provider.server_close if provider else None, logs, fixture.cleanup,
    )
    if cleanup_errors:
        print(json.dumps({'result': 'FAIL', 'cleanup_failed': cleanup_errors}))
        if sys.exc_info()[0] is None:
            raise SystemExit(1)

if provider.request_count != (3 if eager or refusal else 4) or errors:
    print(json.dumps({'result': 'FAIL', 'reason': 'unexpected settled provider request count or failure',
                      'provider_request_count': provider.request_count}))
    raise SystemExit(1)
result['provider_request_count'] = provider.request_count
print(json.dumps(result,indent=2))
