"""Minimal Selenium WebDriver protocol client for the isolated fixture only."""
import base64
import http.client
import json
import pathlib
import subprocess
import time
import urllib.parse

class BrowserUnavailable(RuntimeError):
    pass

class BrowserDriver:
    def __init__(self, driver, chrome, root, env, port):
        try:
            self.driver=driver.resolve(strict=True)
            self.chrome=chrome.resolve(strict=True)
        except OSError:
            raise BrowserUnavailable('preinstalled browser executable unavailable')
        self.root=root
        self.port=port
        self.sessions=[]
        self.last_error=None
        self.process=None
        try:
            self.process=subprocess.Popen([str(self.driver), f'--port={port}'],
                cwd=root, env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            self.wait(lambda:self.call('GET','/status').get('ready'), 10)
        except (OSError,RuntimeError,TimeoutError):
            self.close()
            raise BrowserUnavailable('driver did not start')

    def call(self,method,path,data=None):
        connection=http.client.HTTPConnection('127.0.0.1',self.port,timeout=15)
        try:
            connection.request(method,path,None if data is None else json.dumps(data),
                               {'Content-Type':'application/json'})
            response=connection.getresponse()
            result=json.loads(response.read())
            if response.status!=200:
                # Never expose driver error payloads (may contain fixture inputs).
                operation=path
                if path.startswith('/session/'):
                    operation='/session/*/'+path.split('/',3)[3] if len(path.split('/',3))==4 else '/session/*'
                if operation.startswith('/session/*/element/'):
                    operation='/session/*/element/*/'+operation.rsplit('/',1)[-1]
                if operation.endswith('/goog/cdp/execute'):
                    operation+=':'+data['cmd']
                code=result.get('value',{}).get('error','unknown')
                if code not in ('unknown command','unsupported operation','invalid argument','no such element',
                                'invalid session id','no such window','element not interactable',
                                'element click intercepted','stale element reference','javascript error',
                                'session not created','timeout','unknown error'):
                    code='other'
                network_codes=('ERR_NAME_NOT_RESOLVED','ERR_CONNECTION_REFUSED','ERR_PROXY_CONNECTION_FAILED',
                               'ERR_TUNNEL_CONNECTION_FAILED','ERR_NO_SUPPORTED_PROXIES',
                               'ERR_ADDRESS_UNREACHABLE','ERR_BLOCKED_BY_CLIENT','ERR_FAILED',
                               'ERR_TIMED_OUT','ERR_NETWORK_ACCESS_DENIED','ERR_CONNECTION_RESET')
                message=result.get('value',{}).get('message','')
                network_error=next((item for item in network_codes if item in message),None)
                self.last_error={'method':method,'operation':operation,'status':response.status,
                                 'code':code,'network_error':network_error}
                raise RuntimeError('WebDriver operation failed')
            return result['value']
        finally:
            connection.close()

    def wait(self,fn,seconds=20):
        until=time.monotonic()+seconds
        while time.monotonic()<until:
            try:
                result=fn()
                if result:return result
            except (OSError,RuntimeError):
                pass
            time.sleep(.1)
        raise TimeoutError('browser did not reach expected state')

    def open(self):
        profile=self.root / f'browser-profile-{len(self.sessions)+1}'
        profile.mkdir(mode=0o700)
        try:
            value=self.call('POST','/session',{'capabilities':{'alwaysMatch':{
                'browserName':'chrome','goog:chromeOptions':{
                    'binary':str(self.chrome),
                    'args':['--headless=new','--no-first-run','--disable-background-networking',
                            '--disable-sync','--disable-component-update',
                            '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1',
                            f'--user-data-dir={profile}']},
                'goog:loggingPrefs':{'performance':'ALL'}}}})
        except (OSError,RuntimeError,TimeoutError):
            raise BrowserUnavailable('normal sandboxed browser launch failed')
        session=BrowserSession(self,value,profile)
        self.sessions.append(session)
        args=session.cdp('Browser.getBrowserCommandLine',{})['arguments']
        assert not any(a.split('=')[0] in ('--no-sandbox','--disable-setuid-sandbox',
                          '--disable-seccomp-filter-sandbox') for a in args)
        return session

    def close(self):
        for session in self.sessions:
            if not session.closed:
                try:session.call('DELETE','')
                except (OSError,RuntimeError,TimeoutError):pass
        if self.process and self.process.poll() is None:
            self.process.terminate()
            try:self.process.wait(timeout=5)
            except subprocess.TimeoutExpired:self.process.kill();self.process.wait(timeout=5)

class BrowserSession:
    def __init__(self,driver,value,profile):
        self.driver=driver
        self.id=value['sessionId']
        self.profile=profile
        self.closed=False
        capabilities=value['capabilities']
        self.versions={'chrome':capabilities['browserVersion'],
                       'webdriver':capabilities['chrome']['chromedriverVersion'].split()[0]}

    def call(self,method,path,data=None):
        return self.driver.call(method,f'/session/{self.id}'+path,data)

    def cdp(self,cmd,params):
        return self.call('POST','/goog/cdp/execute',{'cmd':cmd,'params':params})

    def element(self,selector):
        result=self.call('POST','/element',{'using':'css selector','value':selector})
        return result['element-6066-11e4-a52e-4f735466cecf']

    def type(self,element,text):
        self.call('POST',f'/element/{element}/value',{'text':text,'value':list(text)})

    def click(self,element):
        self.call('POST',f'/element/{element}/click',{})

    def js(self,script,*args):
        return self.call('POST','/execute/sync',{'script':script,'args':list(args)})

    def login(self,origin,key):
        assert urllib.parse.urlsplit(origin).hostname=='127.0.0.1'
        self.call('POST','/url',{'url':origin+'/login'})
        self.type(self.driver.wait(lambda:self.element('#access-key')),key)
        self.click(self.element('form button[type=submit]'))
        self.driver.wait(lambda:self.element('#message'))
        assert self.call('GET','/url').startswith(origin+'/')
        self.driver.wait(lambda:self.js('return !document.querySelector("#message").disabled && !document.querySelector("#send").disabled'))

    def chat(self,origin):
        assert self.call('GET','/url').startswith(origin+'/')
        # Browser-side credentialed read; no cookie is ever exported.
        result=self.call('POST','/execute/async',{'script':
            "const done=arguments[arguments.length-1]; fetch('/api/agents/worker/chat').then(async r=>done({status:r.status,body:await r.json()})).catch(()=>done(null));",
            'args':[]})
        assert result and result['status']==200
        return result['body']

    def send_once(self,origin,prompt):
        self.cdp('Network.enable',{})
        self.call('POST','/se/log',{'type':'performance'})
        self.type(self.element('#message'),prompt)
        self.click(self.element('#send'))
        matched=set();finished=set()
        def receipt():
            for entry in self.call('POST','/se/log',{'type':'performance'}):
                message=json.loads(entry['message'])['message']
                params=message.get('params',{})
                if message['method']=='Network.responseReceived':
                    response=params['response']
                    if response['url']==origin+'/api/agents/worker/chat/turns':
                        assert response['status']==202,response['status']
                        matched.add(params['requestId'])
                elif message['method']=='Network.loadingFinished':
                    finished.add(params['requestId'])
            assert len(matched)<=1
            ready=matched & finished
            if not ready:return None
            result=self.cdp('Network.getResponseBody',{'requestId':next(iter(ready))})
            body=base64.b64decode(result['body']) if result['base64Encoded'] else result['body']
            admitted=json.loads(body)
            assert admitted['id'] and admitted['conversation']
            return admitted
        return self.driver.wait(receipt,15)

    def visible_result(self,prompt,answer):
        transcript=self.js('return document.querySelector("#transcript").innerText')
        return transcript.count(prompt)==1 and transcript.count(answer)==1

    def close_last_tab(self):
        assert len(self.call('GET','/window/handles'))==1
        assert self.call('DELETE','/window')==[]
        self.closed=True
