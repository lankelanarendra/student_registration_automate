import os
import sys

# Add project root to sys.path BEFORE importing pages
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pytest
from selenium import webdriver
from pages.registration_page import RegistrationPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    yield driver
    driver.quit()

def test_registration_form(driver):
    page = RegistrationPage(driver)
    page.open()
    page.fill_name("Narendra", "Lankela")
    page.select_dob("Feb", "2003", "13")
    page.select_gender("MALE")
    page.fill_aadhaar("532562025737")
    page.select_program("UG")
    page.select_course("B.C.A.-Bachelor of Computer Applications")
    page.select_state("Andhra Pradesh")
    page.select_district("Y.S.R.")
    page.select_institution("YOGI VEMANA UNIVERSITY, KADAPA")
    page.fill_contact("6301945225", "Narendra@gmail.com")
    page.fill_password("Narendra@123")
    # page.submit()  # Uncomment if you want to actually submit
