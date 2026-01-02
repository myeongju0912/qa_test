#Testcase ID : TC-ME-007

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 잘못된 이메일 테스트 데이터
invalid_emails = [
    "홍길동@gmail.com",
    "@#$@gmail.com",
    "漢子@gmail.com",
    "test.gmail@com",
]

#여러 입력값으로 같은 테스트 함수 반복 실행하기 위해서 아래와 같이 사용 @pytest.mark.parametrize("변수명", 값1,값2..)
@pytest.mark.parametrize("email", invalid_emails)
def test_signup_invalid_email(driver, email):
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    driver.maximize_window()

    # Create account
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Create account')]"))
    ).click()

    # Create with email
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Create account with email')]")
        )
    ).click()

    # 이메일 입력창 로딩
    login_id = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located((By.NAME, "loginId"))
    )
    login_id.send_keys(email)

    # 이메일 입력 후 자동 검증 → 에러 메시지 노출 기다리기
    error_msg = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Email address is incorrect')]")
        )
    )

    assert "Email address is incorrect" in error_msg.text
