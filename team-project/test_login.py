#Testcase ID : TC-ME-001

from user_login import login #user_login.py에서 login함수 가져오기

def test_login_success(driver):
    #엘스트에서 공유해준 계정
    email = "qa3team0501@elicer.com"
    password = "team05fighting!"

    login(driver, email, password)

    #로그인 후 URL 또는 요소 검증
    #url안에 ai-helpy-chat 글자가 있는지 확인
    #assert 조건이 참이면 계속 실행, 거짓이면 실패
    assert "ai-helpy-chat" in driver.current_url 
