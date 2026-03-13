from selenium.webdriver.common.by import By
from constants import *

class HeaderLocators:
    LOGIN_AND_REGISTRATION_BUTTON = (By.XPATH, f"//button[text()='{TEXT_LOGIN_AND_REGISTER}']")
    PROFILE_AVATAR = (By.CSS_SELECTOR, "button.circleSmall")
    USER_NAME_LABEL = (By.XPATH, "//div[contains(@class,'columnSmall')]/h3[contains(@class,'profileText') and contains(@class,'name')]")
    LOGOUT_BUTTON = (By.XPATH, f"//div[contains(@class,'columnSmall')]/button[text()='{TEXT_LOGOUT}']")

class RegisterPopupLocators:
    CREATE_ACCOUNT_BUTTON = (By.XPATH, f"//div[contains(@class,'popUp_buttonRow')]/button[text()='{TEXT_CREATE_ACCOUNT}']") #CREATE_ACCOUNT_REGISTER_POPUP_BUTTON
    NO_ACCOUNT_POPUP_BUTTON = (By.XPATH, f"//div[contains(@class,'popUp_buttonRow')]/button[text()='{TEXT_NO_ACCOUNT}']")
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    REPEAT_PASSWORD_INPUT = (By.NAME, "submitPassword")

class RegisterErrorLocators:
    ERROR_EMAIL_INPUT = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='email']")
    ERROR_PASSWORD_INPUT = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='password']")
    ERROR_REPEAT_PASSWORD_INPUT = (By.XPATH, "//div[contains(@class,'input_inputError')]/input[@name='submitPassword']")
    EMAIL_ERROR_TEXT = (By.XPATH, "//div[contains(@class,'input_inputError')]/parent::div/following-sibling::span[text()='Ошибка']")

class LoginFormLocators:
    LOGIN_EMAIL_INPUT = (By.XPATH, "//div[contains(@class,'input_inputDefault')]/input[@name='email']")
    LOGIN_PASSWORD_INPUT = (By.XPATH, "//div[contains(@class,'input_inputDefault')]/input[@name='password']")
    LOGIN_BUTTON = (By.XPATH, f"//div[contains(@class,'popUp_buttonRow')]/button[text()='{TEXT_LOGIN}']") 

class AdvertisementLocators:
    PLACE_AD_BUTTON = (By.XPATH, f"//button[text()='{TEXT_PLACE_AD}']")
    AD_POPUP_TITLE = (By.XPATH, f"//div[contains(@class,'popUp_titleRow')]/h1[text()='{AD_POPUP_TITLE_TEXT}']")
    AD_PRODUCT_NAME_INPUT = (By.NAME, "name")
    AD_PRODUCT_DESCRIPTION_INPUT = (By.TAG_NAME, "textarea")
    AD_PRODUCT_COST_INPUT = (By.NAME, "price")

    AD_CATEGORY_DROPDOWN_BUTTON = (By.CSS_SELECTOR, "input[name='category'] + button")
    AD_CATEGORY_DROPDOWN_OPTIONS = (By.XPATH, "//div[contains(@class,'dropDownMenu_options')]/button")

    AD_CITY_DROPDOWN_BUTTONT = (By.CSS_SELECTOR, "input[name='city'] + button")
    AD_CITY_DROPDOWN_OPTIONS = (By.XPATH, "//div[contains(@class,'dropDownMenu_options')]/button") 

    RADIO_BUTTONS = (By.CSS_SELECTOR, "input[name='condition'] + div")
    POST_BUTTON = (By.XPATH, f"//button[text()='{TEXT_POST_BUTTON}']") 

class UserAdvertisementLocators:
    CARDS_ITEMS = (By.CSS_SELECTOR, ".card")
    FORWARD_BUTTON = (By.XPATH, "//button[contains(@class, 'arrowButton--right') and not(@disabled)]")

    CARD_TITLE_ELEMENT = (By.XPATH, "//div[contains(@class,'about')]/h2")
    CARD_CITY_ELEMENT = (By.XPATH, "//div[contains(@class,'about')]/h3")  
    CARD_PRICE_ELEMENT = (By.XPATH, "//div[contains(@class,'price')]/h2")       
    