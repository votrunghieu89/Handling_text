import pandas as pd
import os
from newspaper import Article
from concurrent.futures import ThreadPoolExecutor, as_completed

def read_text(link):
    try:
        article = Article(link)
        article.config.browser_user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36"
        article.download()
        article.parse()
        return article.text
    except Exception as e:
        print(f"Error downloading {link}: {e}")
        return ""

def save(path_save, text):
    with open(path_save, "a", encoding="utf-8") as f:
        f.write(text + "\n\n")

def process_row(row, topic_files):
    topic = row["topic"].upper()
    if topic in topic_files:
        text = read_text(row["link"])
        if text:
            save(topic_files[topic], text)
            return 1  # thành công
    return 0  # thất bại hoặc topic không hợp lệ

if __name__ == "__main__":
    dataset = pd.read_csv(r"D:\labeled_newscatcher_dataset.csv", sep=';')

    topic_files = {
        "SCIENCE": r"D:\BERT\SCIENCE.txt",
        "TECHNOLOGY": r"D:\BERT\TECHNOLOGY.txt",
        "HEALTH": r"D:\BERT\HEALTH.txt",
        "WORLD": r"D:\BERT\WORLD.txt",
        "ENTERTAINMENT": r"D:\BERT\ENTERTAINMENT.txt",
        "SPORTS": r"D:\BERT\SPORTS.txt",
        "BUSINESS": r"D:\BERT\BUSINESS.txt",
        "NATION": r"D:\BERT\NATION.txt"
    }

    num_threads = 10
    total_added = 0

    with ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures = [executor.submit(process_row, row, topic_files) for _, row in dataset.iterrows()]
        for future in as_completed(futures):
            total_added += future.result()

    print(f"Tổng số bài báo đã thêm vào: {total_added}")
