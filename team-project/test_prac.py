from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_prac(driver):
    driver.get("https://qaproject.elice.io/ai-helpy-chat")
    driver.maximize_window()

    # Create account 이동
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), 'Create account')]"))
    ).click()

    # Create account with email 클릭
    WebDriverWait(driver, 5).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//button[contains(text(), 'Create account with email')]")
        )
    ).click()

    # ---- 정책 아코디언 열려있는지 확인 ----
    try:
        # chevron-down 있는지 확인 → 닫혀있다는 뜻
        expand_btn = WebDriverWait(driver, 2).until(
            EC.element_to_be_clickable(
                (By.XPATH, "//svg[@data-icon='chevron-down']")
            )
        )
        expand_btn.click()
    except:
        # 이미 열려있으면 아무것도 안함
        pass

    # ---- 체크박스 클릭 (label 전체 클릭) ----

    # I'm 14 years or older
    age_checkbox = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[.//span[text()=\"I'm 14 years or older.\"]]")
        )
    )
    age_checkbox.click()

    # Optional 체크박스
    optional_checkbox = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//label[.//span[text()='[Optional] Receive updates and promotional emails.']]")
        )
    )
    optional_checkbox.click()