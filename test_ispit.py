from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
#from selenium.webdriver.support import expected_conditions as EC, wait
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time


##https://demo.testautomationtv.com/


def loadautomationtv(url):
    driver=webdriver.Chrome(service=Service('chromedriver.exe'))
    driver.maximize_window()
    driver.get(url)
    return driver

def test_home_page_load_and_title():
    driver = webdriver.Chrome()
    driver.get("https://demo.testautomationtv.com/")

    wait = WebDriverWait(driver, 10)
    wait.until(EC.title_contains("Test Automation TV"))
    time.sleep(1)

    assert driver.page_source is not None
    assert len(driver.page_source) > 0

    expected_title = "Test Automation TV"
    actual_title = driver.title

    assert expected_title in actual_title, f"Title nije ispravan: {actual_title}"

    driver.quit()


def test_login_admin1():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    time.sleep(5)
    assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
    close_chrome(driver)

def test_login_admin2():
        driver = loadautomationtv('https://demo.testautomationtv.com/')
        driver.find_element(By.ID, 'email').send_keys('user@testautomationtv.com')
        driver.find_element(By.ID, 'password').send_keys('user123')
        driver.find_element(By.ID, 'submitBtn').click()
        time.sleep(5)
        assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
        close_chrome(driver)


def test_login_admin3():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('demo@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('demo123')
    driver.find_element(By.ID, 'submitBtn').click()
    time.sleep(5)
    assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
    close_chrome(driver)

def test_login_admin4():
        driver = loadautomationtv('https://demo.testautomationtv.com/')
        driver.find_element(By.ID, 'email').send_keys('neko@gmail.com')
        driver.find_element(By.ID, 'password').send_keys('admin123')
        driver.find_element(By.ID, 'submitBtn').click()
        time.sleep(5)
        assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
        close_chrome(driver)

def test_login_admin5():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('neko123')
    driver.find_element(By.ID, 'submitBtn').click()
    time.sleep(5)
    assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
    close_chrome(driver)

def test_login_admin6():
        driver = loadautomationtv('https://demo.testautomationtv.com/')
        driver.find_element(By.ID, 'email').send_keys('')
        driver.find_element(By.ID, 'password').send_keys('')
        driver.find_element(By.ID, 'submitBtn').click()
        time.sleep(5)
        assert 'Get started' in driver.find_element(By.CLASS_NAME, 'container').text
        close_chrome(driver)

def test_logout():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    time.sleep(5)

    wait = WebDriverWait(driver, 10)
    wait.until( EC.element_to_be_clickable((By.XPATH, "//a[contains(@class,'dropdown-toggle')]"))).click()

    driver.find_element(By.CLASS_NAME,'dropdown-item').click()
    time.sleep(5)
    logout_message = wait.until( EC.visibility_of_element_located((By.CLASS_NAME, "alert-info")))

    assert "You have been logged out successfully" in logout_message.text


    close_chrome(driver)


def test_open_page():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.CSS_SELECTOR, 'a[href="/community/welcome"]').click()

    time.sleep(5)
    assert 'community/welcome' in driver.current_url

    close_chrome(driver)

def test_open_page_in_new_tab():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.XPATH,"//a[@href='https://playwright.testautomationtv.com']").click()
    tabs = driver.window_handles

    assert len(tabs) == 2, "Novi tab nije otvoren nakon klika na link"
    driver.switch_to.window(tabs[1])
    assert driver.current_url == "https://playwright.testautomationtv.com/",  f"Pogrešan URL: {driver.current_url}"

    time.sleep(5)


    close_chrome(driver)

def test_fill_the_form():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    wait = WebDriverWait(driver, 10)
    driver.find_element(By.ID, 'email').send_keys('demo@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('demo123')
    driver.find_element(By.ID, 'submitBtn').click()
    time.sleep(1)
    guestbook_link = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'a[href="/guestbook"]')))



    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", guestbook_link)


    guestbook_link.click()
    time.sleep(2)
    wait.until(EC.visibility_of_element_located((By.ID, 'name')))
    driver.find_element(By.ID, 'name').send_keys('Ljiljana')
    driver.find_element(By.ID,'phone').send_keys('+2-52525252525')
    driver.find_element(By.ID, 'email').send_keys('ljiljana@test.com')
    driver.find_element(By.ID, 'message').send_keys('Test poruka.')

    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, 'submit')))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)

    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, 'submit')))
    time.sleep(3)
    submit_btn.click()
    success_message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, 'card-text')))
    assert 'Test poruka' in success_message.text

def test_delete_message():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    wait = WebDriverWait(driver, 10)
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.CSS_SELECTOR, 'a[href="/guestbook"]').click()
    time.sleep(2)
    driver.find_element(By.ID, 'name').send_keys('Ljiljana')
    driver.find_element(By.ID,'phone').send_keys('+2-52525252525')
    driver.find_element(By.ID, 'email').send_keys('ljiljana@test.com')
    driver.find_element(By.ID, 'message').send_keys('Test brisanja poruke.')

    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, 'submit')))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", submit_btn)
    time.sleep(5)
    submit_btn.click()
    time.sleep(5)
    success_message = wait.until(EC.visibility_of_element_located((By.CLASS_NAME, 'card-text')))
    assert 'Test brisanja poruke' in success_message.text
    time.sleep(5)

    message_text = "Test brisanja poruke."
    delete_btn = wait.until(EC.element_to_be_clickable((By.XPATH, f"//p[contains(text(),'{message_text}')]/preceding-sibling::div//form/button[contains(@class,'btn-outline-danger')]")))
    delete_btn.click()
    alert = wait.until(EC.alert_is_present())
    alert.accept()
    wait.until( EC.invisibility_of_element_located((By.XPATH, "//p[contains(text(),'Test brisanja poruke.')]")) )

def test_header_tabs_clickable_logged_in():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('demo@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('demo123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.CSS_SELECTOR, 'a[href="/community/welcome"]').click()
    time.sleep(5)

    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    wait = WebDriverWait(driver, 10)

    driver.get("https://demo.testautomationtv.com/docs/intro")
    qa_form_link = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "a[aria-label='Open QA Form']")))
    qa_form_link.click()
    modal = wait.until(EC.visibility_of_element_located((By.ID, "qaFormModal") ))
    form_title = wait.until( EC.visibility_of_element_located((By.XPATH, "//h1 | //h2")))

    assert "Test Automation TV Playwright Course" in form_title.text

def test_add_new_user():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.XPATH, '/html/body/nav/div/ul/li[4]/a').click()
    time.sleep(5)

    wait = WebDriverWait(driver, 5)
    wait.until(EC.element_to_be_clickable((By.ID, 'first-name'))).click()
    driver.find_element(By.ID, 'first-name').send_keys('Jelena')
    driver.find_element(By.ID, 'last-name').send_keys('Jovanovic')
    driver.find_element(By.ID, 'email').send_keys('Jelena555@testautomationtv.com')
    time.sleep(5)

    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.add-user-btn"))).click()
    time.sleep(6)

    email_to_check = "Jelena555@testautomationtv.com"

    wait = WebDriverWait(driver, 5)
    wait.until(lambda d: d.find_elements(By.CSS_SELECTOR, "#user-management-table tbody tr") )

    rows = driver.find_elements(By.CSS_SELECTOR, "#user-management-table tbody tr")

    target_row = None

    for row in rows:
        email_cell = row.find_element(By.XPATH, "./td[4]")
        if email_cell.text.strip().lower() == email_to_check.lower():
            target_row = row
            break

    assert target_row is not None, f"User with email {email_to_check} was not found in the table"

    driver.execute_script("arguments[0].scrollIntoView({ block: 'center' });",target_row)


    driver.execute_script("arguments[0].scrollIntoView({ behavior: 'smooth', block: 'center' });",target_row )


    time.sleep(2)
    driver.quit()

def test_add_new_user1():
    driver = loadautomationtv('https://demo.testautomationtv.com/')
    driver.find_element(By.ID, 'email').send_keys('admin@testautomationtv.com')
    driver.find_element(By.ID, 'password').send_keys('admin123')
    driver.find_element(By.ID, 'submitBtn').click()
    driver.find_element(By.XPATH, '/html/body/nav/div/ul/li[4]/a').click()
    time.sleep(5)

    wait = WebDriverWait(driver, 5)
    wait.until(EC.element_to_be_clickable((By.ID, 'first-name'))).click()
    driver.find_element(By.ID, 'first-name').send_keys('Ana')
    driver.find_element(By.ID, 'last-name').send_keys('Davidovic')
    driver.find_element(By.ID, 'email').send_keys('')
    time.sleep(5)

    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.add-user-btn"))).click()
    time.sleep(5)
    error_message = wait.until(EC.visibility_of_element_located((By.ID, "email")))

    assert error_message.is_displayed(), "Please fill out this field"
    driver.quit()
def close_chrome(driver):
    driver.minimize_window()
    driver.quit()
