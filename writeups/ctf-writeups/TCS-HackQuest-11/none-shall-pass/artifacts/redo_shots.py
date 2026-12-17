import time, re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
BASE='http://challenge.tcshackquest.com:22299'
HOST='challenge.tcshackquest.com'
guest=open('artifacts/guest_token.txt').read().strip()
forged=open('artifacts/forged_nobody.jwt').read().strip()
opts=Options(); opts.binary_location='/usr/bin/chromium'
for a in ['--headless=new','--no-sandbox','--disable-dev-shm-usage','--window-size=1600,1000','--hide-scrollbars']: opts.add_argument(a)
d=webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=opts)
d.set_window_size(1600,1000); wait=WebDriverWait(d,25)
def set_token(tok):
    d.get(BASE+'/'); d.delete_all_cookies()
    d.add_cookie({'name':'token','value':tok,'domain':HOST,'path':'/'})
def shot(path,pad=140):
    h=d.execute_script("return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, window.innerHeight)")
    d.set_window_size(1600, max(1000,int(h)+pad)); time.sleep(0.6)
    d.save_screenshot(path); print('saved',path,'h',h)
try:
    # 03 raw /key
    set_token(guest); d.get(BASE+'/key'); time.sleep(0.3)
    raw=d.execute_async_script("""
      const cb=arguments[arguments.length-1];
      fetch('/key').then(r=>r.text()).then(t=>cb(t)).catch(e=>cb('ERR '+e));
    """)
    d.execute_script("""
      document.body.innerHTML=''; document.body.style.margin='0'; document.body.style.background='#070b07';
      const pre=document.createElement('pre'); pre.textContent=arguments[0];
      pre.style.cssText='color:#78e08f;background:#070b07;padding:28px;font:17px/1.6 monospace;white-space:pre-wrap;margin:0;min-height:100vh;box-sizing:border-box;';
      document.body.appendChild(pre);
    """, raw)
    time.sleep(0.3); shot('screenshots/03-server-public-key.png')
    # 04/05 jwt decode with scroll reset
    for tok,path,expect in [(guest,'screenshots/04-guest-token-decoded.png','"guest"'),(forged,'screenshots/05-forged-nobody-token.png','"nobody"')]:
        set_token(tok); d.get(BASE+'/jwt')
        wait.until(lambda x: x.execute_script("return typeof KJUR !== 'undefined'"))
        wait.until(EC.presence_of_element_located((By.ID,'jwtInput')))
        ta=d.find_element(By.ID,'jwtInput'); ta.clear(); ta.send_keys(tok)
        radio=d.find_element(By.ID,'defaultKeyOption')
        if not radio.is_selected(): radio.click()
        wait.until(lambda x: 'BEGIN PUBLIC KEY' in x.execute_script("return document.getElementById('publicKeyInput').value"))
        d.execute_script("const t=document.getElementById('jwtInput'); t.scrollTop=0; t.scrollLeft=0; t.style.height='150px';")
        d.find_element(By.ID,'decodeButton').click()
        wait.until(lambda x: expect in x.find_element(By.ID,'decodedOutput').text or 'Error' in x.find_element(By.ID,'decodedOutput').text)
        time.sleep(0.4); shot(path)
finally:
    d.quit()
