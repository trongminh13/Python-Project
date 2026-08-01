# ==========================================
# LẬP TRÌNH HƯỚNG ĐỐI TƯỢNG (OOP)
# ==========================================

print("--- 1. ĐỊNH NGHĨA LỚP (CLASS) ---")
"""
Lớp (Class) giống như một "Bản vẽ thiết kế". 
Từ bản vẽ này, bạn có thể tạo ra vô số các "Đối tượng" (Object) thực tế.

Quy tắc đặt tên Class:
- Bắt buộc dùng từ khóa `class`.
- Tên class phải viết liền nhau.
- Chữ cái đầu tiên của MỖI TỪ phải Viết Hoa (Chuẩn PascalCase).
  Ví dụ: MyClass, FootballDataset, CarModel.
"""

class Car:
    # 1. Thuộc tính của Lớp (Class Attribute): 
    # Mọi chiếc xe được chế tạo ra từ bản vẽ này đều MẶC ĐỊNH dùng chung thuộc tính này.
    num_wheels = 4

    # 2. Hàm Khởi Tạo (Constructor - __init__):
    # Hàm này TỰ ĐỘNG CHẠY NGAY LẬP TỨC mỗi khi bạn "chế tạo" ra một chiếc xe mới.
    # Chữ `self` bắt buộc phải có, nó đại diện cho CHÍNH chiếc xe đang được tạo ra.
    def __init__(self, color, style):
        # Thuộc tính của Đối tượng (Instance Attribute)
        self.color = color  # Màu sắc (Truyền vào khi tạo xe)
        self.style = style  # Kiểu dáng (Truyền vào khi tạo xe)
        self.speed = 0      # Tốc độ ban đầu mặc định luôn là 0

    # 3. Phương thức (Method) - Các Hành Động mà chiếc xe có thể làm
    # Mọi hàm bên trong class đều bắt buộc phải có chữ `self` ở đầu.
    def change_speed(self, speed):
        self.speed = speed
        print(f"-> Tốc độ xe đã thay đổi thành: {self.speed} km/h")

    def change_color(self, color):
        self.color = color
        print(f"-> Xe đã được sơn lại thành màu: {self.color}")


# ==========================================
# GIẢI THÍCH CHUYÊN SÂU: HÀM KHỞI TẠO, SELF VÀ METHOD
# ==========================================

print("\n--- 2. TÌM HIỂU VỀ HÀM KHỞI TẠO VÀ THAM SỐ 'SELF' ---")
"""
1. Hàm khởi tạo __init__():
- Là hàm TỰ ĐỘNG CHẠY ngay khoảnh khắc một đối tượng mới được sinh ra.
- Dùng để làm các công việc "chuẩn bị hành trang" (khởi tạo giá trị ban đầu).
- Tham số trong __init__ (như color, style) chính là những nguyên liệu đầu vào mà bạn 
  phải cung cấp khi muốn xây dựng đối tượng đó.

2. Tham số 'self':
- `self` BẮT BUỘC phải là tham số ĐẦU TIÊN của mọi phương thức bên trong Class.
- Vai trò: Nó chính là "cái chỉ tay" chỉ vào đúng cái xe đang được thao tác.
  Giả sử bạn có Xe A và Xe B. Khi bạn gọi lệnh sơn màu, làm sao máy tính biết phải sơn xe nào?
  -> Chữ `self` sẽ đóng vai trò đại diện cho chính đối tượng đang gọi hàm đó.
- Cực kỳ tiện lợi: Khi bạn gọi hàm từ bên ngoài (VD: xe_A.change_speed(100)), bạn KHÔNG CẦN 
  truyền giá trị cho `self`. Python sẽ "hiểu ý" và tự động nhét `xe_A` vào vị trí của `self`.
"""


print("\n--- 3. PHÂN BIỆT HÀM (FUNCTION) VÀ PHƯƠNG THỨC (METHOD) ---")
"""
Nhìn qua thì cả 2 đều được tạo bằng chữ `def`, nhưng "hộ khẩu" của chúng khác nhau hoàn toàn:

1. Hàm (Function) - "Kẻ tự do":
   - Nằm bên ngoài, không dính líu gì tới Class.
   - Có thể được gọi một cách độc lập ở bất cứ đâu.
   - Ví dụ: print(), len(), type(), hoặc hàm tự định nghĩa: def tinh_tong(a, b):

2. Phương thức (Method) - "Kẻ có tổ chức":
   - Bắt buộc phải nằm BÊN TRONG Lớp (Class).
   - Là một "chức năng riêng biệt" của Lớp hoặc Đối tượng đó.
   - Luôn luôn phải có `self` đứng đầu hàng.
   - Chỉ có thể gọi được thông qua dấu chấm (.) gắn với Đối tượng.
   - Ví dụ: string.replace(), list.append(), hay xe_A.change_color()
"""


print("\n--- 4. TỔNG KẾT VỀ THUỘC TÍNH (ATTRIBUTE) ---")
"""
Thuộc tính (Attribute) hiểu nôm na chính là CÁC BIẾN (Variable) được giam lỏng bên trong Class.
Chúng dùng để lưu trữ dữ liệu, mô tả "đặc điểm nhận dạng" của một đối tượng.

Tại sao phải có Thuộc tính?
-> Nhờ có nó, ta mới có thể PHÂN BIỆT được các đối tượng với nhau.
(Ví dụ: Xe A và Xe B đều là xe, nhưng Xe A màu Đỏ, Xe B màu Xanh. 
Chính thuộc tính `color` đã giúp ta phân biệt được 2 chiếc xe này).

Tổng kết lại, bạn sẽ thấy có 2 loại Thuộc tính xuất hiện trong code:
1. Thuộc tính của Lớp (Class Attribute):
   - Viết ngay dưới dòng `class`, không nằm trong hàm nào (VD: `num_wheels = 4`).
   - Là tài sản CHUNG. Mọi chiếc xe sinh ra đều mặc định có 4 bánh.

2. Thuộc tính của Đối tượng (Instance Attribute):
   - Bắt buộc phải khai báo bên trong hàm `__init__`, đi kèm chữ `self.` (VD: `self.color`, `self.speed`).
   - Là tài sản RIÊNG của từng chiếc xe. Mỗi chiếc xe sẽ sở hữu một bộ màu sắc và tốc độ độc lập với nhau.
"""


print("\n--- 5. THỰC HÀNH: KHỞI TẠO ĐỐI TƯỢNG (OBJECT INSTANTIATION) ---")
# Để tạo ra một chiếc xe thực tế từ Bản Vẽ (Class), ta chỉ cần gọi tên Class giống như gọi hàm.
# NGUYÊN TẮC THÉP: KHÔNG ĐƯỢC truyền giá trị cho tham số `self`. Python sẽ tự lo việc đó.

# Cách 1: Truyền bằng cách chỉ định rõ tên biến (Rất dễ đọc code)
my_car = Car(color="Black", style="Sedan")

# Cách 2: Truyền theo đúng thứ tự vị trí (Ngắn gọn)
your_car = Car("White", "Hatchback")

# Cách 3: Mix cả hai (Lưu ý: Truyền theo vị trí phải đứng trước)
her_car = Car("Red", style="SUV")

print("Đã sản xuất xong 3 chiếc xe!")
print(f"- Xe của tôi   : Màu {my_car.color}, Dáng {my_car.style}, Có {my_car.num_wheels} bánh")
print(f"- Xe của bạn   : Màu {your_car.color}, Dáng {your_car.style}, Có {your_car.num_wheels} bánh")
print(f"- Xe của cô ấy : Màu {her_car.color}, Dáng {her_car.style}, Có {her_car.num_wheels} bánh")


print("\n--- 6. THỰC HÀNH: SỬ DỤNG PHƯƠNG THỨC CỦA ĐỐI TƯỢNG ---")
# Công thức: ten_doi_tuong.ten_phuong_thuc(cac_tham_so)
# Nhắc lại lần nữa: Bỏ qua chữ `self`, chỉ truyền các tham số phía sau.

print("Màu xe hiện tại của tôi là:", my_car.color)

print(">>> Đem xe đi sơn lại...")
# Gọi hàm change_color() thuộc về đối tượng my_car
my_car.change_color("Orange")

print("Màu xe sau khi sơn là     :", my_car.color)

print("\n>>> Lên cao tốc đạp ga...")
# Gọi hàm change_speed() thuộc về đối tượng my_car
my_car.change_speed(120)
print(f"Tốc độ ghi nhận được là   : {my_car.speed} km/h")


print("\n--- 7. THỰC HÀNH: XÓA THUỘC TÍNH VÀ XÓA ĐỐI TƯỢNG (LỆNH DEL) ---")
# Từ khóa `del` (viết tắt của delete) là "lưỡi hái tử thần" trong Python, chuyên dùng để xóa sổ.

# 7.1 Xóa 1 thuộc tính của đối tượng (del instance_name.attribute)
print(">>> Đang cạo sạch lớp sơn của xe (Xóa thuộc tính color)...")
del my_car.color

# Nếu bạn cố tình in ra màu xe lúc này, chương trình sẽ sập và báo lỗi AttributeError!
# (Mình dùng try...except để bắt lỗi cho chương trình vẫn tiếp tục chạy được)
try:
    print(my_car.color)
except AttributeError as e:
    print(f"LỖI: {e}") 
    # Báo lỗi: 'Car' object has no attribute 'color'
    print("=> GIẢI THÍCH: Lớp sơn đã bị cạo sạch. Chiếc xe giờ trơ khung sắt nên không thể hỏi 'Xe màu gì?' được nữa.")


# 7.2 Xóa hoàn toàn đối tượng (del instance_name)
print("\n>>> Đang đưa chiếc xe vào máy nghiền phế liệu (Xóa hoàn toàn my_car)...")
del my_car

# Nếu bạn cố tình gọi lại chiếc xe này, chương trình sẽ sập và báo lỗi NameError!
try:
    print(my_car)
except NameError as e:
    print(f"LỖI: {e}")
    # Báo lỗi: name 'my_car' is not defined
    print("=> GIẢI THÍCH: Chiếc xe đã bị nghiền nát và bị xóa sổ vĩnh viễn khỏi bộ nhớ máy tính. Nó không còn tồn tại!")


