from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class HomePage():
    def __init__(self, driver):
        self.driver = driver

        self.welcome_menu = (By.CLASS_NAME, "oxd-userdropdown-name")
        self.logout_link_xpath = (By.XPATH, "//a[text()='Logout']")

    def click_welcome_menu(self):
        WebDriverWait(self.driver, 10).until(EC.presence_of_element_located(self.welcome_menu)).click()
        
    def click_logout_link(self):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(self.logout_link_xpath)).click()
        