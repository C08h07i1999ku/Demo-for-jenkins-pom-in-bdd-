import time
from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.chrome import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from features.page_objects.BasePage import BasePage


class HomePage(BasePage):

    aboutus_xpath = "//a[contains(@class,'drop-down')][normalize-space()='About Us']"
    services_xpath = "//a[normalize-space()='Services']"
    who_we_are_xpath = "//button[normalize-space()='Who we are?']"
    our_vision_mission_xpath = "//button[normalize-space()='Our Vision & Mission']"
    our_values_xpath = "//button[normalize-space()='Our Values']"
    about_us_xpath = "//a[contains(@class,'drop-down')][normalize-space()='About Us']"
    company_logo_xpath = "//img[@alt='Company Logo']"
    your_full_name_xpath = "//input[@placeholder='Your Full Name']"
    your_email_xpath = "//input[@placeholder='Your Email']"
    your_contact_number_xpath = "//input[@placeholder='Your Contact Number']"
    write_your_meassage_xpath = "//textarea[@id='msg-text']"

    def __init__(self,driver):
        super().__init__(driver)

    def click_on_about_us(self):
        self.element_click(self.aboutus_xpath)

    def click_on_services(self):
        self.element_click(self.services_xpath)

    def print_title(self):
        print(self.driver.title)
