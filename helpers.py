from faker import Faker
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from locators import *
from config import *
from data import *

fake = Faker()

def generate_random_email():
    return fake.email()

def generate_random_password():
    return fake.password()

def open_registration_form(driver):
    login_and_registration_button = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))
    login_and_registration_button.click()

    no_account_popup_button = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(RegisterPopupLocators.NO_ACCOUNT_POPUP_BUTTON))
    no_account_popup_button.click()

def fill_registration_form(driver, email, password):
    email_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterPopupLocators.EMAIL_INPUT))
    email_input.send_keys(email)

    password_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterPopupLocators.PASSWORD_INPUT))
    password_input.send_keys(password)

    repeat_password_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterPopupLocators.REPEAT_PASSWORD_INPUT))
    repeat_password_input.send_keys(password)

def assert_registration_errors_displayed(driver):
    error_email_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterErrorLocators.ERROR_EMAIL_INPUT))
    assert error_email_input.is_displayed(), '"Email" field is not highlighted in red.' 

    error_password_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterErrorLocators.ERROR_PASSWORD_INPUT))
    assert error_password_input.is_displayed(), '"Password" field is not highlighted in red.'

    error_repeat_password_input = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterErrorLocators.ERROR_REPEAT_PASSWORD_INPUT))
    assert error_repeat_password_input.is_displayed(), '"Repeat password" field is not highlighted in red.'    

    email_error_text = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(RegisterErrorLocators.EMAIL_ERROR_TEXT))
    assert email_error_text.text == 'Ошибка',  'Incorrect error title for the "Email" field.'

def fill_login_form(driver, email, password):
    login_and_registration_button = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.element_to_be_clickable(HeaderLocators.LOGIN_AND_REGISTRATION_BUTTON))
    login_and_registration_button.click()

    login_email_input = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_EMAIL_INPUT))
    login_email_input.send_keys(email)
    
    login_password_input = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(LoginFormLocators.LOGIN_PASSWORD_INPUT))
    login_password_input.send_keys(password)

    login_button = driver.find_element(*LoginFormLocators.LOGIN_BUTTON)
    login_button.click()

def assert_user_logged_in(driver):   
    WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.url_contains(Config.URL))
    assert Config.URL in driver.current_url, 'Incorrect URL.'

    profile_avatar = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(HeaderLocators.PROFILE_AVATAR)
    )
    assert profile_avatar.is_displayed(), 'Profile avatar is not displayed.'

    user_name_label = WebDriverWait(driver, Config.TIMEOUT).until(
        expected_conditions.visibility_of_element_located(HeaderLocators.USER_NAME_LABEL))
    assert user_name_label.text == USER_NAME, 'Incorrect user name.'
  