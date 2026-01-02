#Testcase ID : TC-ME-005

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_login_email_wrong(driver):
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    driver.maximize_window()

    #잘못된 이메일 형식 입력
    driver.find_element(By.NAME, "loginId").send_keys("wrongemail")
    driver.find_element(By.NAME, "password").send_keys("team05fighting!")

    #로그인 버튼 클릭
    driver.find_element(By.XPATH, "//button[contains(., 'Login')]").click()

    # ⏳ 에러 메시지가 나타날 때까지 기다리기
    error = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Invalid email format')]")
        )
    )

    #에러 문구 확인
    assert "Invalid email format" in error.text
