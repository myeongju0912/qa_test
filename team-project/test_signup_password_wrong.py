#Testcase ID : TC-ME-008

import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# 잘못된 비밀번호 테스트 데이터
invalid_passwords = [
    "12345678",
    "abcdefgh",
    #"Abcdefg",
    #"Abcdefg@",
    #"Abcdefg2",
]

#여러 입력값으로 같은 테스트 함수 반복 실행하기 위해서 아래와 같이 사용 @pytest.mark.parametrize("변수명", 값1,값2..)
@pytest.mark.parametrize("password", invalid_passwords)
def test_signup_invalid_password(driver, password):

    driver.get("https://qaproject.elice.io/ai-helpy-chat")

    # Create account 클릭
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.LINK_TEXT, "Create account"))
    ).click()

    # Create account with email 클릭
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Create account with email')]")
        )
    ).click()

    # 이메일 입력
    email_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='Email']")
        )
    )
    email_input.send_keys("test123@naver.com")

    # 비밀번호 입력
    password_input = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//input[@placeholder='Password']")
        )
    )
    password_input.send_keys(password)

    # 비밀번호 에러 문구 확인
    error_message = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(),'Please make your password stronger!')]")
        )
    )
    assert "Please make your password stronger!" in error_message.text

    # Create account 버튼 찾기 (랜덤 ID 대신 텍스트로 찾음)
    create_btn = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.XPATH, "//button[contains(text(), 'Create account')]")
        )
    )

    # 버튼 disabled 속성 존재 여부 확인
    assert create_btn.get_attribute("disabled") is not None
