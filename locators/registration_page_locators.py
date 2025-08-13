from selenium.webdriver.common.by import By

class RegistrationPageLocators:
    # Personal Details
    FIRST_NAME = (By.NAME, "first_name")
    LAST_NAME = (By.NAME, "last_name")
    DOB_FIELD = (By.XPATH, "//input[@id='dob']")
    DOB_MONTH_SWITCH = (By.XPATH, "(//th[@class='datepicker-switch'])[1]")
    MONTHS = (By.XPATH, "//div[@class='datepicker-months']//tbody//tr//td//span")
    YEARS = (By.XPATH, "//div[@class='datepicker-years']//tbody//tr//td//span")
    DATES = (By.XPATH, "//div[@class='datepicker-days']//tbody/tr/td")
    GENDER_DROPDOWN = (By.XPATH, "//span[@id='select2-sex-container']")
    MALE_OPTION = (By.XPATH, "//li[text()='MALE']")
    AADHAAR = (By.NAME, "aadhaar_no")

    # Course Details
    PROGRAM_DROPDOWN = (By.XPATH, "//span[@id='select2-programme_id-container']")
    PROGRAM_LIST = (By.XPATH, "//ul[@class='select2-results__options']//li")
    COURSE_DROPDOWN = (By.XPATH, "//span[@id='select2-course_id-container']")
    STATE_DROPDOWN = (By.XPATH, "//span[@id='select2-inst_state_id-container']")
    DISTRICT_DROPDOWN = (By.XPATH, "//span[@id='select2-inst_dist_id-container']")
    INSTITUTION_DROPDOWN = (By.XPATH, "//span[@id='select2-inst_id-container']")

    # Contact Details
    MOBILE = (By.NAME, "mob_no")
    EMAIL = (By.NAME, "email_id")
    RE_EMAIL = (By.NAME, "re_email_id")

    # Password
    PASSWORD = (By.NAME, "pass")
    CONFIRM_PASSWORD = (By.NAME, "confirm_pass")

    # Button
    REGISTER_BUTTON = (By.XPATH, "//button[@name='register']")
