import os
from pathlib import Path
from dotenv import load_dotenv
from playwright.sync_api import Page

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

class MasterLogin:
    def __init__(self, page: Page):
        self.page = page
        self.espnUsername = os.getenv("ESPN_USERNAME")
        self.espnPassword = os.getenv("ESPN_PASSWORD")
        #Safety Check 
        if not self.espnUsername or not self.espnPassword:
            raise ValueError("ESPN credentials not found. Check your .env file.")


    def espn_login(self):
        self.page.goto("https://www.espn.com")
        self.page.get_by_role("link", name="Log In ≠").hover()
        self.page.get_by_role("link", name="Log In", exact=True).click()
        self.page.locator("iframe[name=\"oneid-iframe\"]").content_frame.get_by_test_id("InputIdentityFlowValue").fill(self.espnUsername)
        self.page.locator("iframe[name=\"oneid-iframe\"]").content_frame.get_by_test_id("BtnSubmit").click()
        self.page.locator("iframe[name=\"oneid-iframe\"]").content_frame.get_by_test_id("InputPassword").fill(self.espnPassword)
        self.page.locator("iframe[name=\"oneid-iframe\"]").content_frame.get_by_test_id("BtnSubmit").click()

