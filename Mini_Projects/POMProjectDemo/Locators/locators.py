from selenium.webdriver.common.by import By

class Locators():

    #login page objects
    username_textbox_name = (By.NAME, "username")
    password_textbox_name = (By.NAME, "password")
    login_button_xpath = (By.XPATH, "//button[@type='submit']")

    #homepage objects
    welcome_menu = (By.CLASS_NAME, "oxd-userdropdown-name")
    logout_link_xpath = (By.XPATH, "//a[text()='Logout']")