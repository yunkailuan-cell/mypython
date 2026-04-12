import asyncio
import aiohttp
from bs4 import BeautifulSoup
async def download_file(session,url):
    source='https://www.interdating.ua/'
    target='C://Users/HONOR/Desktop/image4/'
    response = await session.get(source+url)
    text = await response.read()
    with open(target+url.split('/')[-1], 'wb+') as f:
        f.write(text)
        print(target+url.split('/')[-1]+" have been downloaded")
    await response.release()
async def download2(session,url):
    source = 'https://www.interdating.ua/'
    print(f"start downloading small page {source+url}")
    response = await session.get(source+url)
    text = await response.read()
    soup = BeautifulSoup(text, 'lxml')
    photos= soup.find('div',class_='photos')
    images = photos.find_all('img')
    coroutine_list = [download_file(session,img['src']) for img in images]
    await asyncio.gather(*coroutine_list)
    print(f"small page {url} downloaded")
    await response.release()
async def download1(session,i:int):
    url = 'https://www.interdating.ua/?lang=en&p=' + str(i)
    print(f"start downloading large {i} page")
    response = await session.get(url)
    text = await response.read()
    soup = BeautifulSoup(text, 'lxml')
    girl_list = soup.find_all('div', class_='girl')
    coroutine_list = [download2(session, girl.find('a')['href']) for girl in girl_list]
    await asyncio.gather(*coroutine_list)
    print(f"{i} pages downloaded")
    await response.release()
async def main():
    session = aiohttp.ClientSession()
    st=61
    while st+5<=398:
      coroutine_list=[download1(session,i) for i in range(st,st+5)]
      await asyncio.gather(*coroutine_list)
      st+=5
    await download1(session,396)
    await download1(session,397)
    await session.close()
if __name__ == '__main__':
    asyncio.run(main())