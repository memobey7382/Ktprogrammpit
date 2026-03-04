import json
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager

def scrape_books():
    # Настройки браузера
    chrome_options = Options()
    # chrome_options.add_argument("--headless") # Раскомментируйте, если не нужен графический интерфейс
    
    # Инициализация драйвера
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
    
    books_data = []
    base_url = "http://books.toscrape.com/catalogue/page-{}.html"

    try:
        # ЭТАП 1: Парсинг 5 страниц
        print("Начинаю парсинг 5 страниц...")
        for page_num in range(1, 6):
            url = base_url.format(page_num)
            driver.get(url)
            print(f"Обработка страницы {page_num}...")

            # Находим все контейнеры с книгами
            books = driver.find_elements(By.CLASS_NAME, "product_pod")

            for book in books:
                # Название (берем из атрибута title у ссылки, так как в тексте оно может быть обрезано)
                title = book.find_element(By.TAG_NAME, "h3").find_element(By.TAG_NAME, "a").get_attribute("title")
                
                # Цена
                price = book.find_element(By.CLASS_NAME, "price_color").text
                
                # Наличие
                availability = book.find_element(By.CLASS_NAME, "instock.availability").text.strip()

                books_data.append({
                    "title": title,
                    "price": price,
                    "availability": availability
                })

        # Сохранение в JSON
        with open('books.json', 'w', encoding='utf-8') as f:
            json.dump(books_data, f, ensure_ascii=False, indent=4)
        print(f"Данные успешно сохранены в books.json. Всего книг: {len(books_data)}")

        # ЭТАП 2: Поиск книги "Thirst" и скриншот
        print("Ищу книгу 'Thirst'...")
        
        # Переходим на главную или используем поиск. 
        # На этом сайте проще всего найти книгу, перебрав страницы или зная, что она есть в каталоге.
        # Для надежности пройдемся по страницам, пока не найдем ссылку с текстом 'Thirst'
        found = False
        for page_num in range(1, 51): # Пройдем до конца если надо
            driver.get(base_url.format(page_num))
            try:
                # Ищем ссылку по тексту
                book_link = driver.find_element(By.PARTIAL_LINK_TEXT, "Thirst")
                book_link.click()
                found = True
                break
            except:
                continue
        
        if found:
            time.sleep(1) # Ждем прогрузки
            # Делаем скриншот
            driver.save_screenshot("thirst_book.png")
            print("Скриншот книги 'Thirst' сохранен как thirst_book.png")
        else:
            print("Книга 'Thirst' не найдена.")

    except Exception as e:
        print(f"Произошла ошибка: {e}")
    
    finally:
        driver.quit()

if __name__ == "__main__":
    scrape_books()