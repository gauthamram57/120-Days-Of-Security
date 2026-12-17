import base64, json, os, re, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

BASE = "http://challenge.tcshackquest.com:22299"
HOST = "challenge.tcshackquest.com"
OUT = "screenshots"
os.makedirs(OUT, exist_ok=True)

guest = open("artifacts/guest_token.txt").read().strip()
forged = open("artifacts/forged_nobody.jwt").read().strip()

opts = Options()
opts.binary_location = "/usr/bin/chromium"
for a in ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
          "--window-size=1600,1000", "--hide-scrollbars"]:
    opts.add_argument(a)
d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
d.set_window_size(1600, 1000)
wait = WebDriverWait(d, 25)

def set_token(tok):
    d.get(BASE + "/")
    d.delete_all_cookies()
    d.add_cookie({"name": "token", "value": tok, "domain": HOST, "path": "/"})

def shot(path, pad=140):
    h = d.execute_script("return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, window.innerHeight)")
    d.set_window_size(1600, max(1000, int(h) + pad))
    time.sleep(0.6)
    d.save_screenshot(path)
    print("saved", path, "height", h)

def decode_on_jwt_page(tok, shot_path, expect):
    set_token(tok)
    d.get(BASE + "/jwt")
    wait.until(lambda x: x.execute_script("return typeof KJUR !== 'undefined'"))
    wait.until(EC.presence_of_element_located((By.ID, "jwtInput")))
    d.find_element(By.ID, "jwtInput").clear()
    d.find_element(By.ID, "jwtInput").send_keys(tok)
    radio = d.find_element(By.ID, "defaultKeyOption")
    if not radio.is_selected():
        radio.click()
    wait.until(lambda x: x.execute_script("return document.getElementById('publicKeyInput').value.indexOf('BEGIN PUBLIC KEY') !== -1"))
    d.find_element(By.ID, "decodeButton").click()
    wait.until(lambda x: expect in x.find_element(By.ID, "decodedOutput").text or "Error" in x.find_element(By.ID, "decodedOutput").text)
    out = d.find_element(By.ID, "decodedOutput").text
    print("jwt page output:", out[:300].replace("\n", " "))
    shot(shot_path)

try:
    # 01 login page, TCS HackQuester selected
    d.get(BASE + "/")
    Select(d.find_element(By.ID, "role")).select_by_value("nobody")
    time.sleep(0.5)
    shot(f"{OUT}/01-login.png")

    # 02 guest dashboard (normal user view)
    set_token(guest)
    d.get(BASE + "/dashboard")
    time.sleep(0.5)
    shot(f"{OUT}/02-guest-dashboard.png")

    # 03 live /key response
    set_token(guest)
    d.get(BASE + "/key")
    time.sleep(0.3)
    d.execute_script("""
      const t = document.body.innerText;
      document.body.innerHTML = '';
      document.body.style.margin = '0';
      document.body.style.background = '#070b07';
      const pre = document.createElement('pre');
      pre.textContent = t;
      pre.style.cssText = 'color:#78e08f;background:#070b07;padding:28px;font:17px/1.6 monospace;white-space:pre-wrap;margin:0;min-height:100vh;box-sizing:border-box;';
      document.body.appendChild(pre);
    """)
    time.sleep(0.3)
    shot(f"{OUT}/03-server-public-key.png")

    # 04 JWT decoder with the real guest token
    decode_on_jwt_page(guest, f"{OUT}/04-guest-token-decoded.png", '"guest"')

    # 05 JWT decoder with the forged nobody token
    decode_on_jwt_page(forged, f"{OUT}/05-forged-nobody-token.png", '"nobody"')

    # 06 dashboard with the flag
    set_token(forged)
    d.get(BASE + "/dashboard")
    time.sleep(0.8)
    html = d.page_source
    m = re.search(r"HQ11\{[^}]+\}", html)
    print("flag:", m.group(0) if m else "NOT FOUND")
    if m:
        open("flag.txt", "w").write(m.group(0) + "\n")
        open("artifacts/dashboard_flag_final.html", "w").write(html)
    shot(f"{OUT}/06-flag-dashboard.png")

    # 07 key origin: PyJWT docs RS256 example (private key published)
    d.get("https://pyjwt.readthedocs.io/en/stable/usage.html")
    wait.until(lambda x: x.execute_script("return document.readyState") == "complete")
    time.sleep(1.0)
    pre = d.find_element(By.XPATH, "//pre[contains(text(),'BEGIN RSA PRIVATE KEY')]")
    d.execute_script("arguments[0].scrollIntoView({block:'center'});", pre)
    time.sleep(0.5)
    pre.screenshot(f"{OUT}/07-key-origin-pyjwt-docs.png")
    print("saved docs key block")
finally:
    d.quit()
