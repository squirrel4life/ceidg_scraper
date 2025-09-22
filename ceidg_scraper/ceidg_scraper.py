import re
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from ceidg_dto import HumanData, CompanyData, BusinessRecord
from ceidg_silent_browser import SilentBrowser
from ceidg_constants import (
    CITY_INPUT_ID, STREET_INPUT_ID, HOUSE_NUMBER_INPUT_ID, ADDRESS_TYPE_SELECT_ID,
    SEARCH_BUTTON_ID, NIP_LABEL_ID, STATUS_LABEL_ID, FIRST_NAME_LABEL_ID,
    LAST_NAME_LABEL_ID, CITIZENSHIP_LABEL_ID, COMPANY_NAME_LABEL_ID, REGON_LABEL_ID,
    DETAILS_BUTTONS_SELECTOR, ADDRESS_TYPE_OPTIONS, SEARCH_URL, SUSPENDED_STATUS,
    AWAIT_ELEMENT_TIMEOUT as timeout
)

def fetch_ceidg_by_address(address):
    processed_nips = []
    records = []   

    with SilentBrowser(headless=True) as driver:
        def await_element(identifier):
            return WebDriverWait(driver, timeout).until(EC.presence_of_element_located((By.ID, identifier)))

        def fill_input_field(element_id, input_text):
            # wait until the element is present
            input_element = await_element(element_id)
            # clear existing text
            input_element.send_keys(Keys.CONTROL + "a")
            input_element.send_keys(Keys.DELETE)
            # enter new text
            input_element.send_keys(input_text)

        def get_data_from_element(element_id):
            return await_element(element_id).text.strip()
        
        def search_for_companies(address_type_option):
            driver.get(SEARCH_URL)
            
            if address.city:
                fill_input_field(CITY_INPUT_ID, address.city)
            if address.street:
                fill_input_field(STREET_INPUT_ID, address.street)
            if address.house_number:
                fill_input_field(HOUSE_NUMBER_INPUT_ID, address.house_number)
            select = Select(driver.find_element(By.ID, ADDRESS_TYPE_SELECT_ID))
            select.select_by_visible_text(address_type_option)
            
            driver.find_element(By.ID, SEARCH_BUTTON_ID).click()
            time.sleep(3)
            
            process_results()

        def process_results():
            details_buttons = driver.find_elements(By.CSS_SELECTOR, DETAILS_BUTTONS_SELECTOR)
            details_links = [btn.get_attribute('href') for btn in details_buttons]
            for details_link in details_links:
                fetch_data(details_link)                

        def fetch_data(details_link):
            driver.get(details_link)
            time.sleep(2)

            nip = get_data_from_element(NIP_LABEL_ID)
            if nip in processed_nips:
                return

            status = get_data_from_element(STATUS_LABEL_ID)
            if status == SUSPENDED_STATUS:
                return

            first_name = get_data_from_element(FIRST_NAME_LABEL_ID)
            last_name = get_data_from_element(LAST_NAME_LABEL_ID)
            citizenship = get_data_from_element(CITIZENSHIP_LABEL_ID)
            human_data = HumanData(first_name, last_name, citizenship)

            company_name = get_data_from_element(COMPANY_NAME_LABEL_ID)
            regon = get_data_from_element(REGON_LABEL_ID)
            company_data = CompanyData(company_name, nip, regon)

            business_area = driver.find_elements(By.TAG_NAME, "strong")[2].text.strip()
            
            records.append(BusinessRecord(human_data, company_data, business_area))

            processed_nips.append(nip)        
        
        for option in ADDRESS_TYPE_OPTIONS:
            search_for_companies(option)

    return records        
