from behave import *
from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from features.page_objects.HomePage import HomePage

@given(u'I navigate to About Us page')
def step_impl(context):
    context.hp = HomePage(context.driver)
    context.hp.click_on_about_us()
    time.sleep(5)


@when(u'I click on Services button')
def step_impl(context):
    context.hp = HomePage(context.driver)
    context.hp.click_on_services()
    time.sleep(5)


@then(u'The title of the page is printed')
def step_impl(context):
    context.hp = HomePage(context.driver)
    context.hp.print_title()
