import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
import urllib.parse
import time
import re


def main(url):
    # 指定したURLからデータを取得します
    res = requests.get(url)

    # 取得したデータをBeautifulSoupオブジェクトに変換します
    soup = BeautifulSoup(res.text, 'html.parser')

    # 必要な要素とclass名
    elements = soup.find_all("a" ,class_="page-link")
    if elements[len(elements)-1].next == '>':
        # 相対URLを絶対URLに変換
        absoluteUrl = urllib.parse.urljoin(url, elements[len(elements)-1].get('href'))
        if elements[len(elements)-1].get('href') =='#':       
            dic = urllib.parse.parse_qs(absoluteUrl)
            page = dic['page']
            page[0] = str(int(page[0]) + 1)
            absoluteUrl = urllib.parse.urljoin(url,urllib.parse.urlencode(dic))
        time.sleep(3)
        main(absoluteUrl)
    else:
        print()
        
    #urllib.parse.urlparse(elements[len(elements) - 1].get('href'))

    # BeautifulSoupオブジェクトから<a>タグを全て検索します
    aTags = soup.find_all('a')

    # URL一覧を保存するためのリストを作成します
    urlList = []

    # 各<a>タグからhref属性（URL）を取得します
    for aTag in aTags:
        href = aTag.get('href')
        if re.search(r"/view/", href):     
            # 相対URLを絶対URLに変換します
            absoluteUrl = urllib.parse.urljoin(url, href)
            # URLをリストに追加します
            urlList.append(absoluteUrl)


# 次ページのURLを取得する関数
def get_next_page(soup):
    next_link = soup.find("p", class_="next")
    if next_link.find('a') is None:
        return
    else:
        next_url = next_link.find("a").get("href")
        return 'https://gihyo.jp/' + next_url
    

    
url = "https://www.nopaystation.com/search?query=&platform=psv&category=game&region=jp&limit=10&orderBy=completionDate&sort=DESC&missing=Show"
main(url)

print()
