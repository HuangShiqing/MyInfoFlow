import tldextract
import sys

# 域名到中文名的映射（只保存主域名即可）
website_dict = {
    "nytimes.com": "纽约时报",
    "bbc.com": "英国广播公司"
    # 可以继续补充
}

def get_main_domain(url):
    """
    提取主域名，例如 https://pan.baidu.com -> baidu.com
    """
    ext = tldextract.extract(url)
    if ext.domain and ext.suffix:
        return f"{ext.domain}.{ext.suffix}"
    else:
        return None

def get_chinese_name(url):
    domain = get_main_domain(url)
    if domain:
        return website_dict.get(domain, "未知网站")
    else:
        return "无法识别的网址"

if __name__ == "__main__":
    #url = input("请输入网址: ").strip()
    #print("网站的中文名是：", get_chinese_name(url))
    url = sys.argv[1]
    print(get_chinese_name(url), end="")
