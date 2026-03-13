import pytest
from selenium import webdriver
from config import *
from helpers import *

@pytest.fixture()
def driver():
    driver = webdriver.Chrome()
    driver.get(Config.URL)
    yield driver
    driver.quit()

@pytest.fixture()
def existing_user(driver):
    email = generate_random_email()
    password = generate_random_password()

    open_registration_form(driver)
    fill_registration_form(driver, email, password)
 
    create_account_button = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(RegisterPopupLocators.CREATE_ACCOUNT_BUTTON))
    create_account_button.click()    

    logout_button = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(HeaderLocators.LOGOUT_BUTTON))  
    logout_button.click()

    WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))

    return email, password   
      