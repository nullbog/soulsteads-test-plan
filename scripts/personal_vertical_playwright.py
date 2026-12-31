"""Normal sandboxed Chromium, only local synthetic test fixture."""
from playwright.sync_api import sync_playwright
import urllib.parse
import pathlib
import os
import psutil
import sys
import hashlib
class BrowserUnavailable(RuntimeError): pass
class BrowserDriver:
    def __init__(self, driver, chrome, root, env, port):
        self.last_error=None
        # Separate exact new-release browser canary, not an arbitrary browser path.
        try:
            with chrome.open('rb') as stream:
                digest=hashlib.file_digest(stream,'sha256').hexdigest()
            if digest!='a8b58fe0879807d121e7e969032a896f890492a4a2ca125918cee67bff6665f9':
                raise BrowserUnavailable('exact Chrome executable SHA-256 mismatch')
        except OSError as error:
            raise BrowserUnavailable('exact Chrome executable unavailable') from error
        self.sessions=[]
        self.runner=sync_playwright().start()
        self.browser=None
        try:
            self.browser=self.runner.chromium.launch(executable_path=str(chrome),chromium_sandbox=True,
                env=env,headless=True,args=['--disable-background-networking','--disable-sync','--disable-component-update',
                '--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1'])
            assert self.browser.version=='159.0.8154.112'
            matches=[]
            for proc in psutil.Process(os.getpid()).children(recursive=True):
                try:
                    # Inspect the exact launched executable only, not other browser or agent processes.
                    if pathlib.Path(proc.exe()).resolve()!=chrome.resolve(strict=True):continue
                    matches.append(proc.cmdline())
                except (psutil.NoSuchProcess,psutil.AccessDenied,OSError):
                    continue
            assert matches, 'exact browser child command line not observable'
            forbidden={'--no-sandbox','--disable-setuid-sandbox','--disable-seccomp-filter-sandbox'}
            assert not any(a.split('=')[0] in forbidden for args in matches for a in args), 'forbidden sandbox flag'
            self.sandbox_processes_checked=len(matches)
        except Exception as e:
            print('launch diagnostic category:',type(e).__name__,
                  'missing_child' if isinstance(e,AssertionError) and 'not observable' in str(e) else 'other',file=sys.stderr,flush=True)
            self.close()
            raise BrowserUnavailable('normal sandboxed browser launch failed')
    def open(self):
        s=BrowserSession(self,len(self.sessions))
        self.sessions.append(s)
        return s
    def close(self):
        if self.browser:self.browser.close(); self.browser=None
        if self.runner:self.runner.stop(); self.runner=None
class BrowserSession:
    def __init__(self,driver,index):
        self.profile=index
        self.ctx=driver.browser.new_context(viewport={'width':1280,'height':800})
        self.ctx.route('**/*',lambda route:route.continue_() if urllib.parse.urlsplit(route.request.url).hostname=='127.0.0.1' else route.abort())
        self.page=self.ctx.new_page()
        self.versions={'chrome':driver.browser.version,'driver':'Playwright','sandbox_processes_checked':driver.sandbox_processes_checked}
    def login(self,origin,key):
        assert urllib.parse.urlsplit(origin).hostname=='127.0.0.1'
        self.page.goto(origin+'/login')
        self.page.locator('#access-key').fill(key)
        self.page.locator('form button[type=submit]').click()
        self.page.locator('#message').wait_for()
        self.page.wait_for_function('!document.querySelector("#message").disabled && !document.querySelector("#send").disabled')
        assert self.page.url.startswith(origin+'/')
    def chat(self,origin):
        assert self.page.url.startswith(origin+'/')
        result=self.page.evaluate("async()=>{const r=await fetch('/api/agents/worker/chat');return {status:r.status,body:await r.json()}}")
        assert result['status']==200
        return result['body']
    def send_once(self,origin,prompt):
        self.page.locator('#message').fill(prompt)
        count=[]
        self.page.on('request',lambda req: count.append(1) if req.url==origin+'/api/agents/worker/chat/turns' and req.method=='POST' else None)
        with self.page.expect_response(lambda r:r.url==origin+'/api/agents/worker/chat/turns' and r.request.method=='POST') as event:
            self.page.locator('#send').click()
        response=event.value
        assert response.status==202
        result=response.json()
        assert result['id'] and result['conversation']
        assert len(count)==1
        return result
    def visible_result(self,prompt,answer):
        transcript=self.page.locator('#transcript').inner_text()
        return transcript.count(prompt)==1 and transcript.count(answer)==1
    def close_last_tab(self):
        assert len(self.ctx.pages)==1
        self.page.close()
        assert len(self.ctx.pages)==0
        self.ctx.close()
