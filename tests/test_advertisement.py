from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException

from locators import *
from helpers import *
from data import *
from constants import *
import random

class TestAdvertisement:
    def test_creating_ad_unauthorized_user(self, driver):
        place_ad_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(AdvertisementLocators.PLACE_AD_BUTTON))
        place_ad_button.click()

        ad_popup_title = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(AdvertisementLocators.AD_POPUP_TITLE)) 
        assert ad_popup_title.text == AD_POPUP_TITLE_TEXT

    def test_creating_ad_authorized_user(self, driver, existing_user):
        email, password = existing_user

        fill_login_form(driver, email, password)
        assert_user_logged_in(driver)        

        place_ad_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(AdvertisementLocators.PLACE_AD_BUTTON))
        place_ad_button.click()

        ad_product_name_input = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(AdvertisementLocators.AD_PRODUCT_NAME_INPUT)
        )
        ad_product_name = fake.text(max_nb_chars=10)
        ad_product_name_input.send_keys(ad_product_name)

        ad_product_description_input = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(AdvertisementLocators.AD_PRODUCT_DESCRIPTION_INPUT)
        )
        ad_product_description = fake.text(max_nb_chars=50)
        ad_product_description_input.send_keys(ad_product_description)

        ad_product_cost_input = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.visibility_of_element_located(AdvertisementLocators.AD_PRODUCT_COST_INPUT)
        )
        cost_product = random.randint(0, 100000)
        ad_product_cost_input.send_keys(str(cost_product))

        ad_category_dropdown_button = driver.find_element(*AdvertisementLocators.AD_CATEGORY_DROPDOWN_BUTTON)
        ad_category_dropdown_button.click()
        ad_category_options = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.presence_of_all_elements_located(AdvertisementLocators.AD_CATEGORY_DROPDOWN_OPTIONS)
        )
        selected_category = random.choice(ad_category_options)
        selected_category.click()

        ad_city_dropdown_button = driver.find_element(*AdvertisementLocators.AD_CITY_DROPDOWN_BUTTONT)
        ad_city_dropdown_button.click()
        ad_city_dropdown_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.presence_of_all_elements_located(AdvertisementLocators.AD_CITY_DROPDOWN_OPTIONS)
        )
        selected_city = random.choice(ad_city_dropdown_button)
        selected_city_text = selected_city.text
        selected_city.click()

        radio_buttons = driver.find_elements(*AdvertisementLocators.RADIO_BUTTONS)
        selected_radio = random.choice(radio_buttons)
        selected_radio.click()

        post_button = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(AdvertisementLocators.POST_BUTTON))
        post_button.click()

        WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.url_changes(driver.current_url)
        )  
        profile_avatar = WebDriverWait(driver, Config.TIMEOUT).until(
            expected_conditions.element_to_be_clickable(HeaderLocators.PROFILE_AVATAR)
        )
        profile_avatar.click()

        card_is_exist = False
        go_to_next_page = True

        while go_to_next_page:
            cards = WebDriverWait(driver, Config.TIMEOUT).until(
                expected_conditions.presence_of_all_elements_located(UserAdvertisementLocators.CARDS_ITEMS)
            )

            for card in cards:
                try:
                    title_element = card.find_element(*UserAdvertisementLocators.CARD_TITLE_ELEMENT)  
                    city_element = card.find_element(*UserAdvertisementLocators.CARD_CITY_ELEMENT)
                    price_element = card.find_element(*UserAdvertisementLocators.CARD_PRICE_ELEMENT)                    

                    title_element_text = title_element.text
                    city_element_text = city_element.text
                    price_element_text = price_element.text.replace(" ", "").replace("₽", "") 
                                                  
                    if title_element_text == ad_product_name and city_element_text == selected_city_text and price_element_text == str(cost_product):
                        card_is_exist = True
                except StaleElementReferenceException:
                    continue

            forward_button_active = driver.find_elements(*UserAdvertisementLocators.FORWARD_BUTTON)
            if forward_button_active:
                forward_button_active[0].click()
                WebDriverWait(driver, Config.TIMEOUT).until(
                    expected_conditions.presence_of_all_elements_located(UserAdvertisementLocators.CARDS_ITEMS)
                )
            else:
                go_to_next_page = False

        assert card_is_exist,  'Card item not found.'        
        