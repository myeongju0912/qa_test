#Testcase ID : TC-ME-003

import pytest #pytest는 무조건 넣어야함
from selenium.webdriver.common.by import By #요수 찾을 때 위치 찾는 기준을 제공하는 클래스 예)by.ID, by.Xpath,by.css_selector
from selenium.webdriver.support.ui import WebDriverWait #셀레니움에서 어떤 요소가 나타날 때까지 기달리는 기능
from selenium.webdriver.support import expected_conditions as EC #webdriverwait 쓰면 항상 같이 스는 짝궁!

def test_login_pw_wrong(driver):
    #password 잘못 입력
    email = "qa3team0501@elicer.com"
    wrong_pw = "wrongPassword123"

    #로그인 페이지 열기
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    driver.maximize_window()

    #이메일 입력
    driver.find_element(By.NAME, "loginId").send_keys(email)

    #잘못된 비밀번호 입력
    driver.find_element(By.NAME, "password").send_keys(wrong_pw)

    #로그인 버튼 클릭
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    #에러 메시지 나올때까지 기달렸다가 문구 확인
    error_element = WebDriverWait(driver, 5).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//*[contains(text(), 'Email or password does not match')]")
        )
    )

    #에러 문구가 화면에 노출되는지 체크
    assert error_element.is_displayed(), "에러 문구가 표시되지 않았습니다."
