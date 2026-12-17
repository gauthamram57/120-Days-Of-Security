import time, re, sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

user = sys.argv[1] if len(sys.argv)>1 else 'camy.anderson@atomicmail.io'
pw = sys.argv[2] if len(sys.argv)>2 else 'papamama'
opts=Options(); opts.binary_location='/usr/bin/chromium'
for a in ['--headless=new','--no-sandbox','--disable-dev-shm-usage','--window-size=1400,1000','--hide-scrollbars','--incognito']:
    opts.add_argument(a)
d=webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=opts)
try:
    d.get('https://github.com/login')
    time.sleep(1)
    d.find_element(By.ID,'login_field').clear()
    d.find_element(By.ID,'login_field').send_keys(user)
    d.find_element(By.ID,'password').clear()
    d.find_element(By.ID,'password').send_keys(pw)
    d.find_element(By.NAME,'commit').click()
    time.sleep(4)
    print('url:', d.current_url)
    print('title:', d.title)
    body=d.find_element(By.TAG_NAME,'body').text
    print('body:', body[:1200].replace('\n',' | '))
    open('github_login_once.html','w').write(d.page_source)
    low=body.lower()
    if 'incorrect username or password' in low: print('RESULT: BAD_PASSWORD')
    elif 'failed attempts' in low or 'try again later' in low: print('RESULT: LOCKED')
    elif 'two-factor' in low or 'verification code' in low or 'device verification' in low: print('RESULT: 2FA')
    elif 'dashboard' in low or 'your repositories' in low or 'camy-anderson' in low: print('RESULT: LOGGED_IN')
    else: print('RESULT: UNKNOWN')
    if d.current_url.rstrip('/') not in ('https://github.com/login','https://github.com/session'):
        d.get('https://github.com/camy-anderson/To-do-List')
        time.sleep(2)
        print('repo url:', d.current_url)
        print('repo title:', d.title)
        print('repo body:', d.find_element(By.TAG_NAME,'body').text[:800].replace('\n',' | '))
        open('github_repo_once.html','w').write(d.page_source)
finally:
    d.quit()
