from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

#엘리스 로그인 페이지 이동하는 코드
def login(driver, email, password):
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    #화면 사이즈 크게 변경
    driver.maximize_window()
    time.sleep(2)

    # 이메일 요소 찾아서 입력
    email_input = driver.find_element(By.NAME, "loginId")
    email_input.clear()  # 혹시 모를 기존 값 제거
    email_input.send_keys(email)

    # 비밀번호 요소 찾아서 입력
    pw_input = driver.find_element(By.NAME, "password")
    pw_input.clear()
    pw_input.send_keys(password)

    # 로그인 버튼 클릭
    driver.find_element(By.XPATH, "//button[contains(text(), 'Login')]").click()

    time.sleep(2)
    print("로그인 완료!")