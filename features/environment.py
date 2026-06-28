# features/environment.py
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os

def before_scenario(context, scenario):
    """Создает браузер перед каждым сценарием"""
    # Настройки для Chrome
    options = Options()
    # options.add_argument('--headless')  # Раскомментируйте для безголового режима
    options.add_argument('--window-size=1920,1080')
    options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')

    # Создаем браузер
    context.browser = webdriver.Chrome(options=options)
    context.browser.implicitly_wait(5)  # Неявное ожидание

def after_scenario(context, scenario):
    """Закрывает браузер после каждого сценария"""
    if hasattr(context, 'browser'):
        context.browser.quit()

def after_all(context):
    """Действия после всех тестов"""
    pass