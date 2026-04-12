import requests
import aiohttp
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
def download_file(url):
    source='https://www.interdating.ua/'
    target='C://Users/HONOR/Desktop/image2/'
    response = requests.get(source+url)
    response.raise_for_status()
    with open(target+url.split('/')[-1], 'wb+') as f:
        f.write(response.content)
        print(target+url.split('/')[-1])
def dowmload(pool,i):
    url = 'https://www.interdating.ua/?lang=en&p='+str(i)
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'lxml')
    girl_list = soup.find_all('div', class_='girl')
    for girl in girl_list:
        girl_img = girl.find('img')['src']
        pool.submit(download_file,girl_img)
    print("download " + str(i) + " page")
if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=20) as executor:
        for i in range(331,401):
            dowmload(executor,i)








