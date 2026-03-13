from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

from config import *
from locators import *
from helpers import *
from data import *

class TestLogout:
    def test_logout_success(self, driver, existing_user):
        email, password = existing_user
        fill_login_form(driver, email, password)

        logout_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(HeaderLocators.LOGOUT_BUTTON))  
        logout_button.click()

        WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))
        
        assert WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.invisibility_of_element_located(HeaderLocators.PROFILE_AVATAR)), 'Profile avatar is displayed.'

        assert WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.invisibility_of_element_located(HeaderLocators.USER_NAME_LABEL)), 'User name is displayed.' 
        
        login_and_registration_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))
        assert login_and_registration_button.is_displayed(), 'Login and Registration button is not displayed.'
        