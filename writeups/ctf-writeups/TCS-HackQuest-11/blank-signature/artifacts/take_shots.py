import os, sys, time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)
import solve

BASE = solve.BASE
HOST = "challenge.tcshackquest.com"


def make_driver():
    opts = Options()
    opts.binary_location = "/usr/bin/chromium"
    for a in ["--headless=new", "--no-sandbox", "--disable-dev-shm-usage",
              "--window-size=1600,1000", "--hide-scrollbars"]:
        opts.add_argument(a)
    d = webdriver.Chrome(service=Service("/usr/bin/chromedriver"), options=opts)
    d.set_window_size(1600, 1000)
    return d


def shot(d, path, pad=110, width=1600):
    h = d.execute_script(
        "return Math.max(document.body.scrollHeight, document.documentElement.scrollHeight, window.innerHeight)"
    )
    d.set_window_size(width, max(800, int(h) + pad))
    time.sleep(0.5)
    d.save_screenshot(path)
    print("saved", path, "h", h)


def set_cookie(d, value):
    d.get(BASE + "/")
    d.execute_cdp_cmd("Network.clearBrowserCookies", {})
    d.add_cookie({"name": "token", "value": value, "domain": HOST, "path": "/"})
    got = {c["name"]: c["value"] for c in d.get_cookies()}
    assert got.get("token") == value, "cookie did not stick"


try:
    # --- session 1: no credentials / normal user ---
    d = make_driver()
    try:
        # 01 landing page
        d.get(BASE + "/")
        time.sleep(0.8)
        shot(d, os.path.join(ROOT, "screenshots/01-login.png"))

        # 02 failed login page (demo creds are in its console script)
        d.get("file://" + os.path.join(HERE, "auth-failed.html"))
        time.sleep(0.8)
        try:
            d.switch_to.alert.accept()
        except Exception:
            pass
        shot(d, os.path.join(ROOT, "screenshots/02-auth-failed.png"), width=1200)

        # 03 normal user dashboard
        set_cookie(d, solve.login())
        d.get(BASE + "/private")
        time.sleep(0.8)
        print("user url:", d.current_url, "title:", d.title)
        shot(d, os.path.join(ROOT, "screenshots/03-user-dashboard.png"))
    finally:
        d.quit()

    # --- session 2: fresh browser, forged admin token only ---
    d = make_driver()
    try:
        set_cookie(d, solve.forge("admin"))
        d.get(BASE + "/private")
        time.sleep(0.8)
        print("admin url:", d.current_url, "title:", d.title)
        assert "ADMIN" in d.page_source, "admin dashboard not reached"
        shot(d, os.path.join(ROOT, "screenshots/04-admin-flag.png"))
    finally:
        d.quit()
finally:
    pass
