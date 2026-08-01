a = 4
if a > 3:
    b = True

a = 4
if a > 3:
    print("start 0f block")
    b = True
    c = 5
    print("End of block")

print("Next Step")

# Cau lenh pass
a = 4
if a > 3:
    pass
    "Dung khi de day khi nao dung thi dung , tap thoi pass"
print("next")

# match-case

# toán tử 3 ngôi
x = 5
if x % 2 == 0:
    number = "Even"
else:
    number = "Odd"

x = 5
number = "Even" if x % 2 == 0 else "Odd"


# có bài tập cần làm

# ==========================================
# MATCH-CASE (Python 3.10+)
# ==========================================
"""
match-case là tính năng mới từ Python 3.10, tương đương switch-case trong C/Java.
Thay vì viết một đống if-elif-elif dài lê thê, dùng match-case cho gọn gàng và dễ đọc hơn.
Công thức:
    match <biến_cần_kiểm_tra>:
        case <giá_trị_1>:
            # code nếu khớp giá trị 1
        case <giá_trị_2>:
            # code nếu khớp giá trị 2
        case _:
            # Trường hợp mặc định (giống else), _ nghĩa là "bất kỳ thứ gì khác"
"""

# Ví dụ 1: Kiểm tra ngày trong tuần
print("\n--- MATCH-CASE: Ví dụ 1 - Ngày trong tuần ---")
ngay = "Monday"

match ngay:
    case "Monday":
        print(f"{ngay}: Đầu tuần, cày code thôi!")
    case "Friday":
        print(f"{ngay}: Cuối tuần rồi, hú hí!")
    case "Saturday" | "Sunday":  # Dùng | để gộp nhiều case lại
        print(f"{ngay}: Cuối tuần! Nghỉ ngơi nào.")
    case _:
        print(f"{ngay}: Một ngày bình thường trong tuần.")


# Ví dụ 2: Kiểm tra điểm số (dùng if trong case để lọc tinh hơn)
print("\n--- MATCH-CASE: Ví dụ 2 - Xếp loại điểm ---")
diem = 8.5

match diem:
    case diem if diem >= 9.0:
        print(f"Điểm {diem}: Xuất sắc (Excellent)!")
    case diem if diem >= 8.0:
        print(f"Điểm {diem}: Giỏi (Good)!")
    case diem if diem >= 6.5:
        print(f"Điểm {diem}: Khá (Average).")
    case _:
        print(f"Điểm {diem}: Cần cố gắng hơn!")


# Ví dụ 3: Giả lập nhận lệnh HTTP (rất thực tế khi làm Web/API)
print("\n--- MATCH-CASE: Ví dụ 3 - HTTP Method ---")
method = "POST"

match method:
    case "GET":
        print("-> Lấy dữ liệu từ server (Read)")
    case "POST":
        print("-> Gửi dữ liệu mới lên server (Create)")
    case "PUT" | "PATCH":
        print("-> Cập nhật dữ liệu trên server (Update)")
    case "DELETE":
        print("-> Xóa dữ liệu trên server (Delete)")
    case _:
        print("-> Phương thức HTTP không hợp lệ!")
