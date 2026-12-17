import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
opts=Options(); opts.binary_location='/usr/bin/chromium'
for a in ['--headless=new','--no-sandbox','--disable-dev-shm-usage','--window-size=1340,1200','--hide-scrollbars']: opts.add_argument(a)
d=webdriver.Chrome(service=Service('/usr/bin/chromedriver'), options=opts)
try:
    d.get('file:///home/gt/Bug Bounty/bug-hunter/TCS HACQUEST/None Shall Pass/artifacts/key_origin.html')
    time.sleep(1)
    h=d.execute_script("return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight)")
    d.set_window_size(1340, int(h)+20)
    time.sleep(0.5)
    d.save_screenshot('screenshots/07-key-origin.png')
    print('height', h, 'saved')
finally:
    d.quit()
