import os
import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import WordNetLemmatizer
from nltk.corpus import wordnet

# Tải dữ liệu cần thiết
nltk.download("stopwords")
nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("wordnet")

def read_text(path):
    texts = {}
    for name_file in os.listdir(path):
        file_path = os.path.join(path, name_file)
        if os.path.isfile(file_path):  # chỉ xử lý nếu là file
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
                texts[name_file] = text
    return texts


def pre_processing(texts):
    save_path = r"D:\WIKI_PROCESS"
    os.makedirs(save_path, exist_ok=True)  # tạo folder nếu chưa có

    stop_words = set(stopwords.words("english"))  # <-- load 1 lần
    lemmatizer = WordNetLemmatizer()

    for filename, text in texts.items():
        print(f"\n===========================")
        print(f"📂 Bắt đầu xử lý file: {filename}")
        file_path = os.path.join(save_path, filename)

        # ---- xử lý văn bản ----
        print("🔹 Lowercase + remove URL + ký tự đặc biệt")
        text = text.lower()
        text = re.sub(r'(http[s]?://\S+|www\.\S+)', ' URL ', text)
        text = re.sub(r'[^a-z0-9\s]', '', text)  # loại bỏ kí tự đặc biệt

        print("🔹 Tokenize...")
        tokens = word_tokenize(text)
        print("👉 Sau tokenize:", tokens[:20], "..." if len(tokens) > 20 else "")

        # loại bỏ stopwords
        print("🔹 Loại bỏ stopwords...")
        filtered_tokens = [w for w in tokens if w not in stop_words]
        print("👉 Sau bỏ stopwords:", filtered_tokens[:20], "..." if len(filtered_tokens) > 20 else "")

        # lemmatize (ưu tiên verb và noun)
        print("🔹 Lemmatization (v + n)...")
        lemmatized_tokens = []
        for w in filtered_tokens:
            lemma_n = lemmatizer.lemmatize(w, pos=wordnet.NOUN)   # dạng noun
            lemma_v = lemmatizer.lemmatize(lemma_n, pos=wordnet.VERB)  # sau đó thử verb
            lemmatized_tokens.append(lemma_v)

        print("👉 Sau lemma:", lemmatized_tokens[:20], "..." if len(lemmatized_tokens) > 20 else "")

        # ghép lại
        print("🔹 Ghép tokens lại")
        tokenization = " ".join(lemmatized_tokens)

        # lưu file
        print("💾 Lưu file kết quả:", file_path)
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(tokenization)


if __name__ == "__main__":
    path = r"D:\WIKI"
    texts = read_text(path)
    pre_processing(texts)
