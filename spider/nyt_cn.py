import time
from datetime import datetime, timedelta
import sys
import signal
import pudb

import undetected_chromedriver as uc
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys
from scripts.get_publish_time import get_publish_time
from scripts.get_category import get_category
from scripts.mysql_manager import MySQLManager


def spider_news(urls=[""]):
    try:
        print(f"准备爬取网页:{urls}")

        mysql_manager = MySQLManager("nyt_cn")
        options = Options()
        # options.add_argument("--user-data-dir=./news_user_data")
        driver_path = "/home/hsq/DeepLearning/code/MyInfoFlow/spider/chromedriver-linux64/chromedriver"
        browser_path = "/usr/bin/google-chrome"
        # 创建驱动实例
        driver = uc.Chrome(options=options,
                           driver_executable_path=driver_path,
                           browser_executable_path=browser_path)
        driver.implicitly_wait(10)

        for url_index, url in  enumerate(urls):
            # 访问网页
            driver.get(url)
            main_window = driver.current_window_handle
            print(f"\n\n正在爬取网页:{url}")

            # 获取所有目标元素
            elements = driver.find_elements(By.XPATH, "//li[contains(@class, 'regular-item')]")
            print(f"找到 {len(elements)} 条新闻需要处理")
            # 遍历处理每个元素
            for index, element in enumerate(elements):
                # 清理window
                if len(driver.window_handles) > 1:
                    all_windows = driver.window_handles
                    new_windows = [window for window in all_windows if window != main_window]
                    for new_window in new_windows:
                        driver.switch_to.window(new_window)
                        # 关闭新标签页并切换回主窗口
                        driver.close()
                    driver.switch_to.window(main_window)

                print(f"\n--- 处理 {url_index}/{len(urls)-1} 网页, 第 {index}/{len(elements)-1} 新闻 ---")

                thumb_jpg_result = ""
                thumb_short_title_result = ""
                thumb_long_title_result = ""
                url_result = ""
                short_title_result = ""
                long_title_result = ""
                publish_time_result = ""
                crawl_time_result = ""
                content_result = ""
                lead_jpg_result = ""
                lead_jpg_desc_result = ""
                category_result = ["", ""]
                category_processed_result = ["", ""]

                # 缩略短标题
                try:
                    # 获取文本内容
                    text_element = element.find_element(By.XPATH, ".//h2/span")
                    text_content = text_element.text
                    thumb_short_title_result = text_content
                    print(f"缩略短标题: {thumb_short_title_result}")
                except Exception as e:
                    print(f"\033[31m获取缩略短标题失败: {e}\033[0m")
                    continue
                # 检查重复
                if mysql_manager.get_exist("thumb_short_title", thumb_short_title_result):
                    print(f"跳过抓取, 数据库中已经有")
                    continue

                # 缩略长标题
                try:
                    # 获取文本内容
                    text_element = element.find_element(By.XPATH, ".//p")
                    text_content = text_element.text
                    thumb_long_title_result = text_content
                    print(f"缩略长标题: {thumb_long_title_result}")
                except Exception as e:
                    print(f"\033[31m获取缩略长标题失败: {e}\033[0m")
                    continue

                # 缩略图地址
                try:
                    # 获取图片网址
                    img_element = element.find_element(By.XPATH, ".//img")
                    img_src = img_element.get_attribute("src")
                    thumb_jpg_result = img_src
                    print(f"缩略图: {thumb_jpg_result}")
                except Exception as e:
                    print(f"\033[31m获取缩略图失败: {e}\033[0m")
                    continue

                # 点击新标签
                click_ok = False
                for _ in range(2):
                    try:
                        before_windows_count = len(driver.window_handles)

                        # 点击元素打开新标签页
                        actions = ActionChains(driver)  # 实例化一个action对象
                        actions.key_down(Keys.CONTROL).click(element).key_up(Keys.CONTROL).perform()
                        timeout = 10
                        try:
                            WebDriverWait(driver, timeout).until(
                                        lambda d: len(driver.window_handles) > before_windows_count
                                    )
                        except Exception as e:
                            raise TimeoutError(f"{timeout}秒内未打开新标签页")

                        # 获取所有窗口句柄并切换到新标签页
                        all_windows = driver.window_handles
                        new_window = [window for window in all_windows if window != main_window][0]
                        driver.switch_to.window(new_window)
                        # 等待新页面加载
                        time.sleep(3)
                        print("已切换到新标签页")

                        click_ok = True
                        break
                    except Exception as e:
                        print(f"\033[31m点击新闻失败: {e}\033[0m")
                        continue
                if not click_ok:
                    continue

                # url地址
                try:
                    url_result = WebDriverWait(driver, 10).until(
                        lambda d: d.current_url
                    )
                    print(f"url: {url_result}")
                except Exception as e:
                    print(f"\033[31m获取url地址失败: {e}\033[0m")
                    continue

                # short_title地址
                try:
                    text_element = driver.find_element(By.XPATH, "//header/h1[not(@class)]")
                    text_content = text_element.text
                    short_title_result = text_content
                    print(f"短标题: {short_title_result}")
                except Exception as e:
                    print(f"\033[31m获取短标题失败: {e}\033[0m")
                    continue

                # long_title地址
                # None

                # 新闻类别
                try:
                    # 获取文本内容
                    text_elements = driver.find_elements(By.XPATH, "//div[contains(@class, 'section-title')]/h3")
                    for i, text_element in enumerate(text_elements):
                        text_content = text_element.text
                        category_result[i] = text_content
                    print(f"新闻类别: {category_result}")

                    category_processed_result = get_category(category_result)
                    print(f"新闻类别处理: {category_processed_result}")
                except Exception as e:
                    print(f"\033[31m获取新闻类别失败: {e}\033[0m")
                    continue

                # 时间
                try:
                    # 获取文本内容
                    text_element = driver.find_element(By.XPATH, "//time")
                    text_content = text_element.text
                    publish_time_result = get_publish_time(text_content)
                    print(f"发布时间文本: {publish_time_result}")
                except Exception as e:
                    print(f"\033[31m获取发布时间文本失败: {e}\033[0m")
                    continue
                crawl_time_result = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

                # 主要内容
                try:
                    # 组合XPath
                    # 正文, lead图, lead图描述, 图片, 图片描述
                    content_xpath = """
                    //div[contains(@class, 'article-paragraph')]
                    | //figure[contains(@class, 'article-span-photo')]/img
                    | //figure[contains(@class, 'article-span-photo')]/figcaption/span
                    | //figure[contains(@class, 'article-inline-photo')]/div/img
                    | //figure[contains(@class, 'article-inline-photo')]/figcaption/span
                    """
                    content_elements = driver.find_elements(By.XPATH, content_xpath)
                    for content_element in content_elements:
                        tag_name = content_element.tag_name
                        if tag_name == "div":
                            tag_name = "p"
                            content_content = content_element.text
                        # elif tag_name == "h3":
                        #     content_content = content_element.text
                        elif tag_name == "img":
                            content_content = content_element.get_attribute("src")
                        elif tag_name == "span":
                            tag_name = "desc"
                            content_content = content_element.text
                        content_result += (tag_name+content_content+'\n')
                except Exception as e:
                    print(f"\033[31m获取主要内容失败: {e}\033[0m")
                    continue

                # lead图地址和描述
                try:
                    # lead图地址
                    candidate_jpg = content_result.split("\n", 1)[0]
                    if candidate_jpg.startswith("img"):
                        lead_jpg_result = candidate_jpg[3:]
                        content_result = content_result.split("\n", 1)[1]
                    print(f"lead图: {lead_jpg_result}")

                    # 7. lead图描述
                    candidate_jpg_desc = content_result.split("\n", 1)[0]
                    if lead_jpg_result and candidate_jpg_desc.startswith("desc"):
                        lead_jpg_desc_result = candidate_jpg_desc[4:]
                        content_result = content_result.split("\n", 1)[1]
                    print(f"lead图描述: {lead_jpg_desc_result}")
                except Exception as e:
                    print(f"\033[31m获取lead图和描述失败: {e}\033[0m")
                    continue

                # 写入mysql
                try:
                    if url_result == "" or \
                    thumb_short_title_result == "" or \
                    short_title_result == "" or \
                    category_processed_result[0] == "" or \
                    publish_time_result == "" or \
                    content_result == "":
                        print(f"\033[31m待写入数据检查失败\033[0m")
                        continue

                    mysql_data = [{"url": url_result,
                                    "thumb_jpg": thumb_jpg_result,
                                    "thumb_short_title": thumb_short_title_result,
                                    "thumb_long_title": thumb_long_title_result,
                                    "short_title": short_title_result,
                                    "long_title": long_title_result,
                                    "category_0": category_result[0],
                                    "category_1": category_result[1],
                                    "category_0_processed": category_processed_result[0],
                                    "category_1_processed": category_processed_result[1],
                                    "publish_time": publish_time_result,
                                    "crawl_time": crawl_time_result,
                                    "content": content_result,
                                    "lead_jpg": lead_jpg_result,
                                    "lead_jpg_desc": lead_jpg_desc_result,
                                    "source": "纽约时报中文"}]
                    mysql_manager.write_mysql(mysql_data)
                except Exception as e:
                    print(f"\033[31m写入mysql失败: {e}\033[0m")
                    continue
    except Exception as e:
        print(f"发生未知失败: {e}\033[0m")
    finally:
        # 关闭浏览器
        driver.quit()

if __name__ == "__main__":
    urls = ["https://m.cn.nytimes.com/world?changeLang=zh-hans",
            "https://m.cn.nytimes.com/business?changeLang=zh-hans",
            "https://m.cn.nytimes.com/technology?changeLang=zh-hans",
            "https://m.cn.nytimes.com/science?changeLang=zh-hans",
            "https://m.cn.nytimes.com/china?changeLang=zh-hans",
            "https://m.cn.nytimes.com/opinion?changeLang=zh-hans"]
    spider_news(urls)
