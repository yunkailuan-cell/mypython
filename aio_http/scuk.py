import scrapy
from scrapy.crawler import CrawlerProcess
import os

# 图片保存目录
IMAGES_STORE = r'C:\Users\HONOR\Desktop\image4'
os.makedirs(IMAGES_STORE, exist_ok=True)

class InterdatingSpider(scrapy.Spider):
    name = 'interdating'
    allowed_domains = ['interdating.ua']
    base_url = 'https://www.interdating.ua/'

    # 从第1页爬到397页
    def start_requests(self):
        for page in range(1, 398):
            url = f'{self.base_url}?lang=en&p={page}'
            yield scrapy.Request(
                url=url,
                callback=self.parse_list,
                meta={'page': page}
            )

    # 解析列表页：提取每个女孩详情页
    def parse_list(self, response):
        page = response.meta['page']
        self.logger.info(f'列表页 {page} 解析完成')

        girl_links = response.css('div.girl a::attr(href)').getall()
        for link in girl_links:
            yield response.follow(
                url=link,
                callback=self.parse_girl
            )

    # 解析女孩详情页：提取所有照片
    def parse_girl(self, response):
        img_urls = response.css('div.photos img::attr(src)').getall()
        for src in img_urls:
            if src:
                img_url = response.urljoin(src)
                yield scrapy.Request(
                    url=img_url,
                    callback=self.save_image
                )

    # 下载并保存图片
    def save_image(self, response):
        filename = response.url.split('/')[-1]
        path = os.path.join(IMAGES_STORE, filename)

        with open(path, 'wb') as f:
            f.write(response.body)

        self.logger.info(f'已保存: {filename}')

# 运行爬虫
if __name__ == '__main__':
    process = CrawlerProcess(settings={
        'USER_AGENT': None,
        'CONCURRENT_REQUESTS': 100,          # 总并发
        'CONCURRENT_REQUESTS_PER_DOMAIN': 100,# 单域名并发
        'DOWNLOAD_DELAY': 0,              # 防封基础延迟
        'ROBOTSTXT_OBEY': False,
        'LOG_LEVEL': 'INFO',
        'COOKIES_ENABLED': False,
        'RETRY_ENABLED': True,
        'RETRY_TIMES': 3,
    })

    process.crawl(InterdatingSpider)
    process.start()