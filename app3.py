from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
import pyautogui
import time

url = "https://www.e-typing.ne.jp/"

driver = webdriver.Chrome()

driver.get(url)
time.sleep(2)

# ボタン1
driver.find_element(By.ID, "level_check_btn").click()
time.sleep(2)
# ボタン2
driver.find_element(By.ID, "level_check_btn").click()

time.sleep(2)

# 要素がiframe内にあるためswitch_to.frameで切り替える
driver.switch_to.frame("typing_content")

# ボタン3
driver.find_element(By.ID, "start_btn").click()
time.sleep(2)

# スペースキー
pyautogui.press("space")
time.sleep(4)

while True:
    try:
        # タイピングする要素を取得
        type_text_element = driver.find_element(By.ID, "sentenceText")
        # 実際に入力する部分を抽出
        type_text = type_text_element.text
        # pyautogui.write()を使ってタイピング
        pyautogui.write(type_text, interval=0.5)
        time.sleep(0.1)
    except NoSuchElementException:
        print("終了です")
        break

time.sleep(1)
print("==タイピング結果==")
title_elements = driver.find_elements(By.CLASS_NAME, "title")
data_elements = driver.find_elements(By.CLASS_NAME, "data")
titles_and_datas = []


for title, data in zip(title_elements, data_elements):
    titles_and_datas.append((title.text, data.text))

for title_text, data_text in titles_and_datas:
    print(f"{title_text}: {data_text}")
    print("-" * 20)

time.sleep(3)
driver.quit()
