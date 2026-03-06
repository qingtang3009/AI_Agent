import urllib.request
from urllib import request

url = 'http://www.baidu.com'
headers = {'User-Agent': 'Mozilla/5.0 (windows NT 10.0; win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/55.0.2883.87 Safari/537.36'}
page = request.Request(url, headers=headers)
page_info = urllib.request.urlopen(page).read().decode('utf-8')

print(page_info)
