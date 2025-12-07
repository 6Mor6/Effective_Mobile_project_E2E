# E2E Тест: Покупка товара на saucedemo.com (Python + Selenium)

## 🎯 Цель
Автоматизированный end-to-end тест для проверки сценария покупки товара на сайте [saucedemo.com](https://www.saucedemo.com/) с использованием **Python** и **Selenium**.

Тест имитирует реальное поведение пользователя:
1. Авторизуется под стандартным аккаунтом  
2. Добавляет товар в корзину  
3. Оформляет заказ с заполнением данных  
4. Проверяет успешное завершение покупки

---

## 📦 Технологии
- **Python 3.8+**
- **Selenium** — для управления браузером
- **webdriver-manager** — автоматическая загрузка ChromeDriver
- **pytest** — для запуска тестов
- **Chrome в режиме инкогнито** — для изоляции тестов

---

## 🛠️ Установка

1. **Склонируй репозиторий**:
   ```bash
   git clone https://github.com/ваш-пользователь/qa-saucedemo.git
   cd qa-saucedemo
   ```

2. Создай и активируй виртуальное окружение:

```bash
python -m venv venv
source venv/bin/activate         # macOS/Linux
venv\Scripts\activate            # Windows
```

3. Установи зависимости:

``` bash
pip install -r requirements.txt
```

## ▶️ Запуск теста


Выполни в терминале:

```bash
pytest tests/test_saucedemo.py -v
```


💡 Тест запустит Chrome в режиме инкогнито, откроет saucedemo.com, пройдёт весь сценарий и закроет браузер.



## ✅ Что проверяет тест:
1. ✅ Авторизация под standard_user / secret_sauce
2. ✅ Переход на страницу продуктов
3. ✅ Добавление "Sauce Labs Backpack" в корзину
4. ✅ Переход в корзину и проверка содержимого
5. ✅ Нажатие "Checkout"
6. ✅ Заполнение формы: FirstName, LastName, Postal Code
7. ✅ Подтверждение заказа и проверка сообщения "Thank you for your order!"
8. ✅ Возврат на главную страницу через кнопку "Back to Products"




## Project Structure
qa-test-saucedemo/
│
├── tests/
│ └── test_saucedemo.py # основной тест
├── requirements.txt # зависимости
└── README.md # эта инструкция

