# ==========================================
# CHUYÊN ĐỀ 11: PYTHON NÂNG CAO (ADVANCED PYTHON)
# ==========================================
print("--- CHÀO MỪNG ĐẾN VỚI THẾ GIỚI PYTHON NÂNG CAO ---")
"""
Nếu 10 bài trước là móng nhà, thì bài này là vũ khí để bạn trang trí 
và tối ưu ngôi nhà đó cho xịn sò giống như một Senior Developer!
"""

# ==========================================
# 1. LIST COMPREHENSION (Viết tắt vòng lặp)
# ==========================================
print("\n--- 1. LIST COMPREHENSION ---")
"""
List Comprehension là phong cách cực kỳ "Pythonic" (chuẩn dân Python).
Nó giúp tạo ra một List mới chỉ với 1 DÒNG CODE duy nhất thay vì 3-4 dòng for.
Công thức: [ <giá_trị_thêm_vào> for <biến> in <tập_hợp> if <điều_kiện> ]
"""
# Cách truyền thống (Dài dòng):
truyen_thong = []
for i in range(1, 6):
    truyen_thong.append(i**2)
print("- Cách truyền thống:", truyen_thong)

# Cách hiện đại (Chỉ 1 dòng):
hien_dai = [i**2 for i in range(1, 6)]
print("- Cách hiện đại    :", hien_dai)

# Ứng dụng: Lọc số chẵn cực nhanh
so_chan = [x for x in range(1, 11) if x % 2 == 0]
print("- Lọc số chẵn      :", so_chan)


# ==========================================
# 2. HÀM ẨN DANH (LAMBDA) & MAP, FILTER
# ==========================================
print("\n--- 2. LAMBDA, MAP, FILTER ---")
"""
- Lambda: Hàm không có tên, viết trên 1 dòng. Dùng khi cần 1 hàm nhỏ xài đúng 1 lần rồi vứt.
- Map   : Áp dụng 1 quy tắc (hàm) lên TOÀN BỘ phần tử của danh sách.
- Filter: Lọc giữ lại các phần tử thỏa mãn điều kiện.
"""
# Hàm cộng bình thường: def cong(a, b): return a + b
# Dùng Lambda:
cong_lambda = lambda a, b: a + b
print("- Lambda (5 + 10)  :", cong_lambda(5, 10))

# Kết hợp Map và Lambda (Nhân đôi tất cả các số)
danh_sach = [1, 2, 3, 4, 5]
nhan_doi = list(map(lambda x: x * 2, danh_sach))
print("- Dùng map()       :", nhan_doi)

# Kết hợp Filter và Lambda (Giữ lại số > 3)
so_lon = list(filter(lambda x: x > 3, danh_sach))
print("- Dùng filter()    :", so_lon)

# Ứng dụng thực chiến: Sắp xếp danh sách phức tạp bằng key=lambda
# (Cực hay gặp khi làm AI/Data Science)
sinh_vien = [
    {"ten": "An",   "diem": 8.5},
    {"ten": "Minh", "diem": 9.0},
    {"ten": "Lan",  "diem": 7.5},
]
# Sắp xếp theo điểm từ cao xuống thấp mà KHÔNG cần viết hàm riêng
xep_hang = sorted(sinh_vien, key=lambda sv: sv["diem"], reverse=True)
for thu_hang, sv in enumerate(xep_hang, 1):
    print(f"  #{thu_hang}: {sv['ten']} - Điểm {sv['diem']}")


# ==========================================
# 3. MODULES VÀ PACKAGES (THƯ VIỆN & PIP)
# ==========================================
print("\n--- 3. MODULES VÀ PACKAGES ---")
"""
Khi dự án lớn lên, ta không thể viết nghìn dòng code chung 1 file. Ta phải TÁCH FILE.
Mỗi file .py gọi là 1 Module.
Từ khóa `import` giúp bạn "kéo" code từ file khác sang file hiện tại để xài.

Cấp độ 1: Dùng thư viện có sẵn của Python
"""
import math                  # Import nguyên kho vũ khí Toán học có sẵn
import random as rd          # Import và đặt tên thân mật là 'rd' cho lẹ

print("- Lắc xúc xắc ngẫu nhiên:", rd.randint(1, 6))

"""
Cấp độ 2: Tự tách code ra file khác và import vào (Rất hay dùng khi làm Project)
Mình vừa tạo một file tên là 'my_math_module.py' để làm ví dụ.
Bây giờ mình sẽ "mượn" hàm của nó sang bên này xài!
"""
try:
    import my_math_module
    print("- Dùng hàm cộng từ file khác:", my_math_module.cong_hai_so(10, 20))
    print("- Lấy biến PI từ file khác  :", my_math_module.PI_CUA_TUI)
except ImportError:
    print("- Lỗi: Không tìm thấy file my_math_module.py!")

"""
Cấp độ 3: Dùng PIP để tải thư viện xịn xò của cộng đồng (AI, Web, Data)
- Python cài sẵn một kho ứng dụng tên là PIP (giống như App Store).
- Muốn dùng AI, bạn mở Terminal gõ: pip install numpy pandas tensorflow
- Muốn làm Web: pip install flask fastapi
- Lấy Data web : pip install requests beautifulsoup4

Sau khi tải xong, bạn lại dùng lệnh 'import' như bình thường!
(Ví dụ: import numpy as np)
"""


# ==========================================
# 4. REGULAR EXPRESSIONS (REGEX - BIỂU THỨC CHÍNH QUY)
# ==========================================
print("\n--- 4. REGEX (BIỂU THỨC CHÍNH QUY) ---")
"""
Regex là cỗ máy dò mìn siêu hạng. 
Dùng để TÌM KIẾM và KIỂM TRA ĐỊNH DẠNG chuỗi (vd: check xem có đúng định dạng Email/SĐT không).
Phải import thư viện 're'.
"""
import re

van_ban = "Lịch họp ngày 25/12/2026. LH sdt 0987654321 hoặc gửi email sếp ceo_vip@gmail.com nhé!"

# Tìm tất cả con số
tim_so = re.findall(r'\d+', van_ban)
print("- Các cụm số tìm được:", tim_so)

# Tìm Email bằng mẫu Regex cơ bản
tim_email = re.findall(r'[a-zA-Z0-9._]+@[a-zA-Z0-9]+\.[a-zA-Z]+', van_ban)
print("- Trích xuất Email   :", tim_email)

# re.search(): Kiểm tra xem chuỗi có CHỨA pattern không (trả về Match object hoặc None)
ket_qua = re.search(r'\d{10}', van_ban)  # Tìm đúng 10 chữ số liên tiếp (SĐT)
if ket_qua:
    print("- SĐT tìm được (search):", ket_qua.group())

# re.match(): Kiểm tra xem chuỗi có BẮT ĐẦU bằng pattern không
email_can_check = "user@example.com"
if re.match(r'[a-zA-Z0-9._]+@[a-zA-Z]+\.[a-zA-Z]+', email_can_check):
    print("- Email hợp lệ (match)  : Đúng định dạng!")

# re.sub(): Thay thế (substitute) chuỗi khớp pattern bằng chuỗi khác (giống Find & Replace)
van_ban_an = re.sub(r'\d{10}', '***HIDDEN***', van_ban)
print("- Ẩn SĐT bằng sub()    :", van_ban_an)


# ==========================================
# 5. DECORATORS (HÀM TRANG TRÍ)
# ==========================================
print("\n--- 5. DECORATORS (@) ---")
"""
Decorator (ký hiệu bằng chữ @) là ma thuật của Python.
Nó giúp "Bọc" thêm tính năng mới cho 1 hàm cũ, 
mà KHÔNG CẦN CHẠM VÀO code gốc của hàm đó!
"""

# Định nghĩa một Decorator: Dịch vụ bọc quà
def boc_qua_decorator(func_loi):
    def ham_thay_the():
        print(">> [Bắt đầu] Đang lấy giấy gói quà màu đỏ thắt nơ...")
        func_loi()  # <--- HÀM GỐC SẼ ĐƯỢC CHẠY Ở ĐÂY
        print(">> [Kết thúc] Đã giao quà đến tận tay!")
    return ham_thay_the

# Gắn Decorator @boc_qua_decorator lên đầu các hàm để "độ" lại chúng
@boc_qua_decorator
def tang_iphone():
    print("   Lõi bên trong: Tặng 1 chiếc iPhone 16 Pro Max!")

@boc_qua_decorator
def tang_sach():
    print("   Lõi bên trong: Tặng 1 cuốn sách AI!")

# Chạy thử
print("[Thử gọi hàm tang_iphone]")
tang_iphone()

print("\n[Thử gọi hàm tang_sach]")
tang_sach()

# Ứng dụng thực tế: Giả lập cách Flask/FastAPI dùng Decorator để định nghĩa Route API
print("\n>>> Decorator kiểu Flask (Web API):")

# Giả lập một app Flask mini
routes = {}  # Đây là "bảng tra cứu" các đường dẫn URL

def route(url):  # Decorator nhận tham số (url)
    def decorator(func):
        routes[url] = func   # Đăng ký hàm vào bảng tra cứu
        return func
    return decorator

# Dùng y hệt Flask: Khi user truy cập "/home" thì chạy hàm trang_chu
@route("/home")
def trang_chu():
    return "Xin chào! Đây là trang chủ."

@route("/about")
def gioi_thieu():
    return "Đây là trang Giới thiệu."

# Giả lập: User gõ URL vào browser
print("  GET /home  ->", routes["/home"]())
print("  GET /about ->", routes["/about"]())

# @classmethod và @staticmethod (hay gặp trong OOP nâng cao)
print("\n>>> @classmethod và @staticmethod:")

class NhietDo:
    # Phương thức thông thường: cần 'self' (gắn với từng đối tượng)
    def __init__(self, celsius):
        self.celsius = celsius

    # @classmethod: Gắn với Class, nhận 'cls' thay vì 'self'
    # Dùng để tạo đối tượng từ định dạng khác (Factory Method)
    @classmethod
    def tu_fahrenheit(cls, f):
        return cls((f - 32) * 5/9)

    # @staticmethod: Hàm tiện ích thuần túy, không cần 'self' hay 'cls'
    # Giống hàm thường nhưng đặt trong Class để code gọn gàng
    @staticmethod
    def cong_thuc_doi():
        return "Công thức: °C = (°F - 32) × 5/9"

    def hien_thi(self):
        print(f"  Nhiệt độ: {self.celsius:.2f} °C")

nhiet_do_1 = NhietDo(100)
nhiet_do_1.hien_thi()

nhiet_do_2 = NhietDo.tu_fahrenheit(212)  # Gọi classmethod để tạo từ °F
nhiet_do_2.hien_thi()

print(" ", NhietDo.cong_thuc_doi())  # Gọi staticmethod trực tiếp từ Class
