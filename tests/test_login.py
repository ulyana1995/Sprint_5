from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
import pytest

from config import *
from locators import *
from helpers import *
from data import *

class TestLogin:
    def test_login_success(self, driver, existing_user):
        email, password = existing_user
        fill_login_form(driver, email, password)
        assert_user_logged_in(driver)
