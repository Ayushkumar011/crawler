from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time

def get_product_details(driver, url):
    """
    Gets the detailed information for a single product using an existing driver.
    """
    details = {}
    try:
        driver.get(url)
        time.sleep(2) # A shorter wait should be enough here

        soup = BeautifulSoup(driver.page_source, 'html.parser')

        description_element = soup.find('div', class_='css-19duwlz')
        seller_name_element = soup.find('h4', {'data-testid': 'user-profile-user-name'})
        location_element = soup.find('p', class_='css-9pna1a')

        if description_element:
            details['description'] = description_element.get_text().strip()
        if seller_name_element:
            details['seller_name'] = seller_name_element.get_text().strip()
        if location_element:
            details['location'] = location_element.get_text().strip()

    except Exception as e:
        # print(f"Could not get details for {url}: {e}")
        pass

    return details

def search_olx(query):
    """
    Searches OLX for a given query and returns a list of products with details.
    """
    url = f"https://www.olx.pl/oferty/q-{query}/"

    options = webdriver.ChromeOptions()
    options.add_argument('--headless')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36")

    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=options)
    products = []

    try:
        driver.get(url)
        time.sleep(5)

        soup = BeautifulSoup(driver.page_source, 'html.parser')

        listings = soup.find_all('div', class_='css-1sw7q4x')

        for listing in listings:
            try:
                title_element = listing.find('h4', class_='css-hzlye5')
                price_element = listing.find('p', {'data-testid': 'ad-price'})
                link_element = listing.find('a', class_='css-1tqlkj0')

                if title_element and price_element and link_element and link_element.has_attr('href'):
                    title = title_element.get_text().strip()
                    price = price_element.get_text().strip()
                    link = "https://www.olx.pl" + link_element['href']

                    product_details = get_product_details(driver, link)

                    products.append({
                        'title': title,
                        'price': price,
                        'link': link,
                        'description': product_details.get('description', ''),
                        'seller_name': product_details.get('seller_name', ''),
                        'location': product_details.get('location', '')
                    })
            except Exception as e:
                pass

    finally:
        driver.quit()

    return products

if __name__ == '__main__':
    products = search_olx('laptop')
    for product in products:
        print(product)
