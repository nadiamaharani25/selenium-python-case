from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Mini_Projects.POMProjectDemo.Locators.locators import Locators

class LoginPage():
    def __init__(self, driver):
        self.driver = driver

        self.username_textbox_name = Locators.username_textbox_name
        self.password_textbox_name = (By.NAME, "password")
        self.login_button_xpath = (By.XPATH, "//button[@type='submit']")
        self.invalidUsername_message = (By.XPATH, "//div[text()='Invalid credentials']")

    def enter_username(self, username):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(Locators.username_textbox_name)).send_keys(username)
        
    def enter_password(self, password):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.password_textbox_name)).send_keys(password)
        
    def click_login(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.login_button_xpath)).click()

    def check_invalid_username_message(self):
        msg = self.driver.find_element(By.XPATH, self.invalidUsername_message).text
        return msg
