#### 批量下载孢粉数据库
import requests
from bs4 import BeautifulSoup
import time
import pandas as pd
import os

out_path = r"J:\castanopsis\Castanopsis ferox\Castanopsis ferox.xlsx"
out_dir = os.path.dirname(out_path)  # 获取目录路径
os.makedirs(out_dir, exist_ok=True)  # 创建目录（如果不存在）

# 目标URL
url = r"https://paleobotany.ru/palynodata/species/83787"

# 将User-Agent以字典键值对形式赋值给headers
headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_14_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.89 Safari/537.36"}

# 使用get()函数请求链接，并且带上headers
response = requests.get(url, headers=headers)

# 获取状态码
statusCode = response.status_code

# 输出状态码
print(f"Status Code: {statusCode}")

# 初始化一个列表用于存储数据
data_list = []

# 定义前缀
base_url = "https://paleobotany.ru"

# 确保响应成功
if response.status_code == 200:
    time.sleep(5)
    content = response.text
    soup = BeautifulSoup(content, "lxml")

    # 找到所有的表格内容
    content_all = soup.find_all(name="tbody")

    # 遍历所有的内容
    for tbody in content_all:
        tr_elements = tbody.find_all(name="tr")
        
        for tr in tr_elements:
            td_elements = tr.find_all(name="td")
            
            # 提取每个<td>中的内容并存储
            if len(td_elements) >= 6:  # 确保每行有6个<td>
                link = td_elements[0].find("a")["href"] if td_elements[0].find("a") else None
                link = base_url + link
                from_text = td_elements[1].get_text(strip=True)
                to_text = td_elements[2].get_text(strip=True)
                geolocation = td_elements[3].get_text(strip=True)
                author_title = td_elements[4].get_text(strip=True)
                year = td_elements[5].get_text(strip=True)

                # 将提取的数据存储到列表
                data_list.append([link, from_text, to_text, geolocation, author_title, year])

# 创建DataFrame
df = pd.DataFrame(data_list, columns=['link', 'From', 'To', 'Geolocation', 'Author - title', 'Year'])

# 保存为Excel文件
df.to_excel(out_path, index=False)

print(f"Data saved to 'extracted_data.xlsx'. Total records: {len(df)}")

