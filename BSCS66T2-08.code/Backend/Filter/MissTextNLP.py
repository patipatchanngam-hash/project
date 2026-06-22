import os
import csv
from pythainlp.tokenize import word_tokenize
from pythainlp.corpus import thai_words


folder_path = 'C:/xampp/htdocs/project/Project Backend/Excel'


thai_vocab = set(thai_words())


def is_thai(word):
    return all('ก' <= char <= 'ฮ' or char == 'ๆ' or char == 'ฯ' for char in word)


for filename in os.listdir(folder_path):
    if filename.endswith(".csv"):
        print("ตรวจสอบไฟล์:", filename)
        with open(os.path.join(folder_path, filename), 'r', encoding='utf-8') as file:
            reader = csv.reader(file)

            incorrect_lines = []
            for row_num, row in enumerate(reader, start=1):
                for col_num, cell in enumerate(row, start=1):
                    tokens = word_tokenize(cell, engine='newmm')

                    incorrect_words = [word for word in tokens if is_thai(word) and word not in thai_vocab]

                    if incorrect_words:
                        incorrect_lines.append((row_num, col_num, cell.strip(), incorrect_words))

            if incorrect_lines:
                print("พบคำผิดในไฟล์:", filename)
                for line_info in incorrect_lines:
                    row_num, col_num, text, errors = line_info
                    print(f"แถวที่ {row_num}, คอลัมน์ที่ {col_num} -> '{text}'")
                    print("คำผิด:", errors)
            else:
                print("ไม่พบคำผิดในไฟล์:", filename)