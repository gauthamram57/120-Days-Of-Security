import json, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

BASE='http://challenge.tcshackquest.com:34912'
HOST='challenge.tcshackquest.com'
admin=json.load(open('artifacts/live/rpc_session_token.json'))['result']['sessionToken']

opts=Options(); opts.binary_location='/usr/bin/chromium'
for a in ['--headless=new','--no-sandbox','--disable-dev-shm-usage','--window-size=1600,1000','--hide-scrollbars']:
    opts.add_argument(a)
d=webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=opts)
d.set_window_size(1600,1000)

def shot(path,pad=120,width=1600):
    h=d.execute_script("return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, window.innerHeight)")
    d.set_window_size(width, max(800,int(h)+pad)); time.sleep(0.6)
    d.save_screenshot(path); print('saved',path,'h',h)

def set_cookie(name,value):
    d.get(BASE+'/')
    d.delete_all_cookies()
    d.add_cookie({'name':name,'value':value,'domain':HOST,'path':'/'})

try:
    # 01 landing page
    d.get(BASE+'/'); time.sleep(0.8)
    shot('screenshots/01-login.png')

    # 02 guest login -> locked /secrets
    d.get(BASE+'/')
    d.find_element(By.ID,'guest-login-btn').click()
    time.sleep(1.5)
    print('after guest login url:', d.current_url, 'title:', d.title)
    shot('screenshots/02-secrets-locked.png')

    # 03 /api/docs
    d.get(BASE+'/api/docs'); time.sleep(0.8)
    shot('screenshots/03-api-docs.png')

    # 04 captcha
    d.get('file:///home/gt/Bug Bounty/bug-hunter/TCS HACQUEST/Birth of an Admin/artifacts/captcha_page.html')
    time.sleep(0.8)
    shot('screenshots/04-captcha.png',width=1100)

    # 05 discovery + methods panel
    d.get('file:///home/gt/Bug Bounty/bug-hunter/TCS HACQUEST/Birth of an Admin/artifacts/panel_methods.html')
    time.sleep(0.8)
    shot('screenshots/05-discovery-and-methods.png',width=1400)

    # 06 admin key + session panel
    d.get('file:///home/gt/Bug Bounty/bug-hunter/TCS HACQUEST/Birth of an Admin/artifacts/panel_admin.html')
    time.sleep(0.8)
    shot('screenshots/06-admin-key-and-session.png',width=1400)

    # 07 admin /secrets
    set_cookie('session_token',admin)
    d.get(BASE+'/secrets'); time.sleep(1.0)
    print('admin secrets title:', d.title)
    shot('screenshots/07-flag.png')
finally:
    d.quit()
