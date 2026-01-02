#Testcase ID : TC-ME-011

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_signup_with_all_checkboxes(driver):
    wait = WebDriverWait(driver, 10)

    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    driver.maximize_window()

    # Create account 클릭
    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Create account')]"))
    ).click()

    # Create with email 클릭
    wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Create account with email')]")
        )
    ).click()

    # 이메일 입력
    wait.until(
        EC.visibility_of_element_located((By.NAME, "loginId"))
    ).send_keys("test_mem@mail.com")

    # 비밀번호 입력
    wait.until(
        EC.visibility_of_element_located((By.NAME, "password"))
    ).send_keys("Testtest1!")

    # 이름 입력
    wait.until(
        EC.visibility_of_element_located((By.NAME, "fullname"))
    ).send_keys("testuser")

    # 약관 아코디언 펼치기
    try:
        expand_btn = WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//svg[@data-icon='chevron-down']")
            )
        )
        expand_btn.click()
    except:
        pass  # 이미 열려있으면 패스

    # 체크박스 클릭 - 나는 14세 이상입니다
    age_checkbox = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[.//span[text()=\"I'm 14 years or older.\"]]")
        )
    )
    age_checkbox.click()

    # Optional 체크박스 클릭
    optional_checkbox = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[.//span[text()='[Optional] Receive updates and promotional emails.']]")
        )
    )
    optional_checkbox.click()
