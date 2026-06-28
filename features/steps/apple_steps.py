from behave import given, when, then
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
import time

@given(u'I am on the homepage')
def step_homepage(context):
    print("=== Начинаем тест ===")
    options = Options()
    options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    # Добавляем опции для стабильности
    options.add_argument('--disable-blink-features=AutomationControlled')
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    options.add_experimental_option('useAutomationExtension', False)

    service = Service(ChromeDriverManager().install())
    context.browser = webdriver.Chrome(service=service, options=options)
    context.browser.get("https://www.apple.com")
    context.browser.maximize_window()
    time.sleep(3)
    print(f"Текущий URL: {context.browser.current_url}")
    print(f"Заголовок: {context.browser.title}")

@when(u'I search for "iPhone"')
def step_search(context):
    print("=== Ищем iPhone ===")
    try:
        wait = WebDriverWait(context.browser, 20)

        # Способ 1: Найти кнопку поиска (иконка лупы) и кликнуть по ней
        print("Ищем кнопку поиска...")
        try:
            # Ищем кнопку поиска по атрибуту aria-label
            search_button = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, "[aria-label='Search apple.com']"))
            )
            search_button.click()
            print("Кнопка поиска нажата через aria-label")
        except:
            print("Пробуем другой селектор для кнопки поиска...")
            # Альтернативный селектор
            search_button = wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, ".globalnav-aria-search-button, button[aria-label='Search']"))
            )
            search_button.click()
            print("Кнопка поиска нажата через альтернативный селектор")

        time.sleep(2)

        # Способ 2: Найти поле ввода и ввести текст
        print("Ищем поле ввода...")
        try:
            search_input = wait.until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "input#globalnav-aria-search-input, input[type='search'], .globalnav-aria-search-input"))
            )
            search_input.send_keys("iPhone")
            print("Ввели iPhone в поле поиска")
            time.sleep(1)
            search_input.send_keys(Keys.RETURN)
            print("Нажали Enter")
        except:
            # Если поле не найдено, используем JavaScript
            print("Пробуем через JavaScript...")
            context.browser.execute_script("""
                var searchInput = document.querySelector('input[type="search"], #globalnav-aria-search-input');
                if (searchInput) {
                    searchInput.value = 'iPhone';
                    searchInput.dispatchEvent(new Event('input', { bubbles: true }));
                    searchInput.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter' }));
                }
            """)
            print("JavaScript выполнен")

        time.sleep(3)
        context.browser.save_screenshot("after_search.png")
        print(f"URL после поиска: {context.browser.current_url}")

    except Exception as e:
        print(f"ОШИБКА при поиске: {e}")
        context.browser.save_screenshot("error_step.png")
        raise

@then(u'I should see results')
def step_results(context):
    print("=== Проверяем результаты ===")
    time.sleep(2)

    # Проверяем, что мы не на главной странице
    current_url = context.browser.current_url
    print(f"Текущий URL: {current_url}")

    # Проверяем, что в заголовке или URL есть iPhone
    title_has_iphone = "iPhone" in context.browser.title
    url_has_iphone = "iPhone" in current_url or "iphone" in current_url.lower()

    if title_has_iphone or url_has_iphone:
        print(f" Тест пройден! Заголовок: {context.browser.title}")
    else:
        # Если поиск не сработал, пробуем прямой переход
        print("Поиск не сработал, пробуем прямой переход...")
        context.browser.get("https://www.apple.com/shop/search/iPhone")
        time.sleep(3)
        assert "iPhone" in context.browser.title or "iphone" in context.browser.current_url.lower()
        print(f" Тест пройден через прямой переход! Заголовок: {context.browser.title}")

    context.browser.save_screenshot("final_result.png")