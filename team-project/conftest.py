import pytest #테스트 프레임워크
from selenium import webdriver #웹브라우저 제어
from webdriver_manager.chrome import ChromeDriverManager #드라이버 자동설치
from selenium.webdriver.chrome.service import Service #실행 방식 설정

#데코레이터 : 테스트 함수에서 driver라는 이름을 인자로 넣으면 Pytest가 자동으로 아래의 driver()를 실행시켜줌
@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    yield driver #yield 이전 브라우저 생성 단계, 이후는 테스트가 끝난 후 실행되는 정리(clean-up)
    driver.quit()
