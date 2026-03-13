from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest

from config import *
from locators import *
from helpers import *
from data import *

class TestRegistration:
    def test_user_registration_success(self, driver):
        email = generate_random_email()
        password = generate_random_password()

        open_registration_form(driver)
        fill_registration_form(driver, email, password)        

        create_account_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(RegisterPopupLocators.CREATE_ACCOUNT_BUTTON))
        create_account_button.click()
        assert_user_logged_in(driver)          

    @pytest.mark.parametrize('incorrect_email', [
        'testtest.com', 
        'test@testcom',
        '@test.com',
        'testtestcom', 
        ''                 
    ])
    def test_user_registration_incorrect_email(self, driver, incorrect_email):
        password = generate_random_password()

        open_registration_form(driver)
        fill_registration_form(driver, incorrect_email, password)        

        create_account_popup_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(RegisterPopupLocators.CREATE_ACCOUNT_BUTTON))
        create_account_popup_button.click()               

        assert_registration_errors_displayed(driver)

    def test_register_existing_user(self, driver, existing_user):
        email, password = existing_user

        open_registration_form(driver)
        fill_registration_form(driver, email, password)   

        create_account_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(RegisterPopupLocators.CREATE_ACCOUNT_BUTTON))
        create_account_button.click()

        assert_registration_errors_displayed(driver)
