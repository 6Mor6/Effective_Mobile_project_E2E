from selenium import webdriver # Основной модуль драйвера
from selenium.webdriver.common.by import By # Поиск элемента
from selenium.webdriver.support.ui import WebDriverWait # Класс явного ожидания
from selenium.webdriver.support import expected_conditions as EC # часто используемые условия
from webdriver_manager.chrome import ChromeDriverManager # кэширует и актуализирует chrome
from selenium.webdriver.chrome.service import Service # управление процесом драйверов
from selenium.common.exceptions import NoSuchElementException # испорт исключений
import time





def test_task():

    # Настройка драйвера 
    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--disable-notifications")

    chrome_options.add_argument("--incognito") 




    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()), 
        options=chrome_options
    )
    

    



    try:
        # 1. Открытие сайта 
        driver.get('https://www.saucedemo.com/')

        # 2 Авторизация
        # Вводит логин: standard_user.
        driver.find_element(By.NAME,'user-name').send_keys('standard_user')
        # Вводит пароль: secret_sauce.
        driver.find_element(By.NAME, 'password').send_keys('secret_sauce')
        # Нажимает кнопку входа.
        driver.find_element(By.ID, 'login-button').click()

        # 3.Проверяет, что пользователь залогинился (например, по наличию заголовка "Products").
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "title"), "Products"))
     
        # 4.Добавляем товар в корзину
        driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

        # 5.Переходит в корзину.
        driver.find_element(By.XPATH, '//div[@id="shopping_cart_container"]').click()
        time.sleep(10)

        # 6.Проверяет, что товар есть в корзине.
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element((By.CLASS_NAME, "inventory_item_name"), "Sauce Labs Backpack"))
        
        
        # 7.Нажимает "Checkout".
        driver.find_element(By.ID, 'checkout').click()

        # 8. Проверяем то, что мы на нужной странцие и заполняет форму:
        WebDriverWait(driver,10).until(EC.text_to_be_present_in_element((By.CLASS_NAME,'title'),'Checkout: Your Information'))

        # Заполнение FirstName
        driver.find_element(By.NAME, 'firstName').send_keys('John')
        # Заполнение LastName
        driver.find_element(By.NAME, 'lastName').send_keys('Doe')
        # Заполнение Zip/postalCod
        driver.find_element(By.NAME, 'postalCode').send_keys('12345')
        time.sleep(5)

        # Нажимаем продолжить 
        driver.find_element(By.NAME, 'continue').click()


        # 9. Проверяем то, что всё в заказе указано верно и завершаем покупку.
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element((By.CLASS_NAME, 'title'), 'Checkout: Overview'))
        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element((By.CLASS_NAME, 'inventory_item_name'), 'Sauce Labs Backpack'))
        time.sleep(2)

        # Нажимаем Finish
        driver.find_element(By.NAME, 'finish').click()

        # 10. Проверяет, что появилось сообщение об успешной покупке: "Thank you for your order!"

        WebDriverWait(driver, 10).until(EC.text_to_be_present_in_element((By.CLASS_NAME, 'complete-header'), 'Thank you for your order!'))
        time.sleep(10)

        # 11. Вернутся на главную страницу https://www.saucedemo.com/.
        driver.find_element(By.NAME, 'back-to-products').click

    finally:
        driver.quit()








