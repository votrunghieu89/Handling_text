# B1: Đọc text từ pdf -> Làm sạch và chuẩn hóa( loại bỏ kí tự đặc biệt, khoảng trắng, chuyên về chữ thường, loại bỏ những từ ko mang ý nghĩa


# pdfplumber → Đọc và trích xuất text từ PDF.
#
# python-docx → Đọc file Word .docx.
#
# pytesseract + Pillow → OCR (nếu file chứa ảnh có chữ).

# pip install pdfplumber python-docx pytesseract pillow


# BERT, RoBERTa, DistilBERT	- Vector thay đổi theo ngữ cảnh của từ.
# - Hiểu đa nghĩa, cú pháp, ngữ nghĩa sâu hơn.
# - Nặng hơn, cần GPU nếu train/fine-tune.

import pdfplumber

from docx import Document

import pytesseract
from PIL import Image

import re # Dùng để tìm kiếm, thay thế, hoặc xử lý chuỗi theo mẫu.
import nltk
from nltk.corpus import stopwords # những từ thường gặp nhưng ít mang ý nghĩa phân loại, ví dụ:
nltk.download("stopwords")
nltk.download("punkt")
nltk.download("punkt_tab")  # <--- thêm dòng này để fix lỗi
nltk.download("wordnet")
from nltk.tokenize import word_tokenize # chia một câu thành danh sách từ (tokens).
from nltk.stem import WordNetLemmatizer # Lemmatization = đưa từ về dạng gốc dựa trên ngữ pháp và từ điển.Khác với stemming (cắt bỏ hậu tố), lemmatization cho ra từ chuẩn xác hơn. ( running -> run)



def extractPDF(path):
  text = ''
  with pdfplumber.open(path) as pdf: # sau khi đọc xong sẽ đóng \\ pdf ở đây là một đối tượng chứa thông tin toàn bộ tài liệu PDF.
      for page in pdf.pages:
          text += page.extract_text() + "\n"
  return  text

def processingText(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text) # loại bỏ kí tự đặc biệt
    tokens = word_tokenize(text)  # tách từ
    # loai bỏ từ vô nghĩa
    filtered_tokens   = []
    for w in tokens:
        if(w.lower() not in stopwords.words("english")):
            filtered_tokens.append(w)
    # chuyển sang v nguyên maaux
    lemmatizer = WordNetLemmatizer()
    lemmatizered_tokens = []
    for l in filtered_tokens:
        lemmatizered_tokens.append(lemmatizer.lemmatize(l))
    return " ".join(lemmatizered_tokens)  # Ghép lại thành 1 chuỗi


path = "VoTrungHieu_CV.pdf"
text = extractPDF(path)
processText = processingText(text)

print(processText)