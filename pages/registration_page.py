from locators.registration_page_locators import RegistrationPageLocators as Loc
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
class RegistrationPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get("https://wbscc.wb.gov.in/Applicant_Registration")
        self.driver.maximize_window()
        time.sleep(5)
    def fill_name(self, first, last):
        self.wait.until(EC.presence_of_element_located(Loc.FIRST_NAME)).send_keys(first)
        time.sleep(5)
        self.driver.find_element(*Loc.LAST_NAME).send_keys(last)
        time.sleep(5)

    def select_dob(self, month, year, date):
        self.driver.find_element(*Loc.DOB_FIELD).click()
        time.sleep(5)
        self.wait.until(EC.element_to_be_clickable(Loc.DOB_MONTH_SWITCH)).click()

        for m in self.driver.find_elements(*Loc.MONTHS):
            if m.text == month:
                m.click()
                break
        time.sleep(5)
        for y in self.driver.find_elements(*Loc.YEARS):
            if y.text == year:
                y.click()
                break
        time.sleep(5)
        for d in self.driver.find_elements(*Loc.DATES):
            if d.text == date:
                d.click()
                break
        time.sleep(5)
    def select_gender(self, gender="MALE"):
        self.driver.find_element(*Loc.GENDER_DROPDOWN).click()
        time.sleep(5)
        if gender.upper() == "MALE":
            self.driver.find_element(*Loc.MALE_OPTION).click()

    def fill_aadhaar(self, aadhaar):
        self.driver.find_element(*Loc.AADHAAR).send_keys(aadhaar)
        time.sleep(5)
    def select_program(self, program_name):
        self.driver.find_element(*Loc.PROGRAM_DROPDOWN).click()
        time.sleep(5)
        for p in self.driver.find_elements(*Loc.PROGRAM_LIST):
            if p.text == program_name:
                p.click()
                break
        time.sleep(5)
    def select_course(self, course_name):
        self.driver.find_element(*Loc.COURSE_DROPDOWN).click()
        time.sleep(5)
        for c in self.driver.find_elements(*Loc.PROGRAM_LIST):
            if c.text == course_name:
                c.click()
                break
        time.sleep(5)

    def select_state(self, state_name):
        self.driver.find_element(*Loc.STATE_DROPDOWN).click()
        time.sleep(5)
        for s in self.driver.find_elements(*Loc.PROGRAM_LIST):
            if s.text == state_name:
                s.click()
                break
        time.sleep(5)
    def select_district(self, district_name):
        self.driver.find_element(*Loc.DISTRICT_DROPDOWN).click()
        time.sleep(5)
        for d in self.driver.find_elements(*Loc.PROGRAM_LIST):
            if d.text == district_name:
                d.click()
                break
        time.sleep(5)

    def select_institution(self, institution_name):
        self.driver.find_element(*Loc.INSTITUTION_DROPDOWN).click()
        time.sleep(5)
        for i in self.driver.find_elements(*Loc.PROGRAM_LIST):
            if i.text == institution_name:
                i.click()
                break
        time.sleep(5)

    def fill_contact(self, mobile, email):
        self.driver.find_element(*Loc.MOBILE).send_keys(mobile)
        time.sleep(5)
        self.driver.find_element(*Loc.EMAIL).send_keys(email)
        time.sleep(5)
        self.driver.find_element(*Loc.RE_EMAIL).send_keys(email)
        time.sleep(5)

    def fill_password(self, password):
        self.driver.find_element(*Loc.PASSWORD).send_keys(password)
        time.sleep(5)
        self.driver.find_element(*Loc.CONFIRM_PASSWORD).send_keys(password)
        time.sleep(5)

    def submit(self):
        self.driver.find_element(*Loc.REGISTER_BUTTON).click()
