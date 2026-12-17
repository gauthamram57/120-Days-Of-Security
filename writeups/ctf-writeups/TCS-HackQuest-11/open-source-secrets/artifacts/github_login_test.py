import time, re
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts=Options(); opts.binary_location='/usr/bin/chromium'
for a in ['--headless=new','--no-sandbox','--disable-dev-shm-usage','--window-size=1400,1000','--hide-scrollbars','--incognito']:
    opts.add_argument(a)
d=webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=opts)
d.set_window_size(1400,1000)
try:
    d.get('https://github.com/login')
    time.sleep(1)
    print('login page title:', d.title)
    d.find_element(By.ID,'login_field').clear()
    d.find_element(By.ID,'login_field').send_keys('camy.anderson@atomicmail.io')
    d.find_element(By.ID,'password').clear()
    d.find_element(By.ID,'password').send_keys('papamama')
    d.find_element(By.NAME,'commit').click()
    time.sleep(4)
    print('after login url:', d.current_url)
    print('after login title:', d.title)
    body=d.find_element(By.TAG_NAME,'body').text
    print('body first 1500:', body[:1500].replace('\n',' | '))
    open('github_login_result.html','w').write(d.page_source)
    print('logged_in_marker:', any(x in body.lower() for x in ['dashboard','your repositories','signed in','camy-anderson']))
    if 'incorrect username or password' in body.lower() or 'invalid' in body.lower():
        print('LOGIN_FAILED')
    if 'two-factor' in body.lower() or 'verification code' in body.lower() or 'device verification' in body.lower():
        print('2FA_OR_DEVICE_VERIFICATION')
    # try the repo regardless
    d.get('https://github.com/camy-anderson/To-do-List')
    time.sleep(2)
    print('repo url:', d.current_url)
    print('repo title:', d.title)
    rb=d.find_element(By.TAG_NAME,'body').text[:1500]
    print('repo body:', rb.replace('\n',' | '))
    open('github_repo_access.html','w').write(d.page_source)
finally:
    d.quit()
