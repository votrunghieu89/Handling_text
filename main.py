from datasets import load_dataset

# tải dataset wikipedia tiếng Anh (snapshot mới)
print("🔄 Đang tải dataset Wikipedia EN ...")
dataset = load_dataset("wikimedia/wikipedia", "20231101.en", split="train", streaming=True)
print("✅ Đã tải thành công dataset Wikipedia EN")

# số lượng bài viết cần lấy
limit = 2_500_000
print(f"📌 Sẽ lấy {limit} bài viết đầu tiên ...")

subset = dataset.take(limit)

# cấu hình chia file
output_dir = "D:/WIKI"
chunk_size = 10_000   # số bài viết mỗi file
file_index = 1
count = 0

output_file = f"{output_dir}/wiki_subset_{file_index}.txt"
f = open(output_file, "w", encoding="utf-8")
print(f"💾 Bắt đầu ghi dữ liệu vào: {output_file}")

for item in subset:
    text = item["text"].replace("\n", " ")
    f.write(text + "\n")
    count += 1

    if count % chunk_size == 0:  # đủ 10k bài thì đóng file, mở file mới
        f.close()
        print(f"👉 Đã ghi {count} bài viết (xong file {file_index})")

        file_index += 1
        output_file = f"{output_dir}/wiki_subset_{file_index}.txt"
        f = open(output_file, "w", encoding="utf-8")
        print(f"💾 Đang ghi tiếp vào: {output_file}")

f.close()
print("🎉 Hoàn tất!")
print(f"Tổng số bài viết đã lưu: {count}")
print(f"Số file được tạo: {file_index}")
