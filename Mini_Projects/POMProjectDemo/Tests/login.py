from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "...", "..."))
import HtmlTestRunner

from Mini_Projects.POMProjectDemo.Pages.loginPage import LoginPage
from Mini_Projects.POMProjectDemo.Pages.homePage import HomePage

class LoginTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        options = Options()
        options.binary_location = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        options.add_experimental_option("detach", True)
        cls.driver = webdriver.Chrome(options=options)
        cls.driver.maximize_window()

    def test_login_valid(self):
        driver = self.driver

        driver.get("https://opensource-demo.orangehrmlive.com/")
        wait = WebDriverWait(driver, 20)

        wait.until(EC.presence_of_element_located((By.NAME, "username")))

        login = LoginPage(driver)
        login.enter_username("Admin")
        login.enter_password("admin123")
        login.click_login()

        homepage = HomePage(driver)
        homepage.click_welcome_menu()
        homepage.click_logout_link()

    def test_login_invalid(self):
        driver = self.driver

        driver.get("https://opensource-demo.orangehrmlive.com/")
        wait = WebDriverWait(driver, 20)

        wait.until(EC.presence_of_element_located((By.NAME, "username")))

        login = LoginPage(driver)
        login.enter_username("Admin1")
        login.enter_password("admin123")
        login.click_login()

        # Tunggu muncul alert error yang mengandung teks "Invalid credentials"
        error_message = wait.until(EC.presence_of_element_located((
            By.CSS_SELECTOR, "p.oxd-text.oxd-text--p.oxd-alert-content-text"
        )))

        # Validasi pesan error
        self.assertIn(error_message.text, "Invalid credentials")

    @classmethod
    def tearDownClass(cls):
        try:
            cls.driver.close()
            cls.driver.quit()
        except:
            pass
            print("✅ Selenium berjalan lancar dengan WebDriverWait!")
        

if __name__ == "__main__":
    unittest.main(testRunner=HtmlTestRunner.HTMLTestRunner(output='/Users/user/selenium-python/reports'))



