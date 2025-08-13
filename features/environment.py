from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from utilities.Configreader import Configurations


homepage_url = Configurations.get_url()


def before_scenario(context,driver):

    browser_name = Configurations.get_browser()

    if browser_name.__eq__("chrome"):
        context.driver = webdriver.Chrome()
    elif browser_name.__eq__("firefox"):
        context.driver = webdriver.Firefox()

    context.driver.maximize_window()
    context.driver.get(homepage_url)

def after_scenario(context,driver):
    context.driver.quit()