# ==========================================
# KHÁI NIỆM NÂNG CAO: TÍNH KẾ THỪA VÀ GHI ĐÈ
# ==========================================

# (Copy lại Class Car từ bài 9 sang đây để làm Lớp Cha)
class Car:
    num_wheels = 4
    
    def __init__(self, color, style):
        self.color = color
        self.style = style
        self.speed = 0

    def change_speed(self, speed):
        self.speed = speed
        print(f"-> Tốc độ xe đã thay đổi thành: {self.speed} km/h")

    def change_color(self, color):
        self.color = color
        print(f"-> Xe đã được sơn lại thành màu: {self.color}")

print("\n--- 8. TÍNH KẾ THỪA (INHERITANCE) ---")
"""
Kế thừa là "bảo bối" giúp tái sử dụng code. Một Lớp Con (Child Class) có thể "hưởng xái" 
toàn bộ tài sản (thuộc tính và phương thức) từ một Lớp Cha (Parent Class).

Ví dụ: Bạn có bản vẽ chung là Car. Giờ bạn muốn tạo bản vẽ Xe Xăng (FuelCar) và Xe Điện (ElectricCar).
Thay vì phải hì hục code lại hàm đổi màu, đổi tốc độ từ con số 0, bạn chỉ cần cho chúng "kế thừa" từ Car.
Cú pháp: class ChildClass(ParentClass):
"""

class ElectricCar(Car):
    # Lệnh `pass` có nghĩa là "Bỏ qua, chưa code gì thêm". 
    # Lúc này ElectricCar copy y nguyên 100% bản vẽ của Car.
    pass

# Tạo thử xe điện và xài thử hàm của lớp Cha (Car)
my_ev = ElectricCar(color="White", style="SUV")
print(f"Xe điện vừa tạo   : Màu {my_ev.color}, Dáng {my_ev.style}")
# Dù ElectricCar chưa hề định nghĩa hàm change_speed, nó vẫn xài ké được của Car!
my_ev.change_speed(80) 


print("\n--- 9. GHI ĐÈ PHƯƠNG THỨC (OVERRIDE) VÀ HÀM SUPER() ---")
"""
Vấn đề: Xe xăng (FuelCar) cũng là xe, nhưng nó cần phải có thêm thuộc tính loại xăng (`fuel_type`).
Nhưng hàm __init__ cũ của lớp Cha (Car) lại KHÔNG có tham số này.
Giải pháp: Ta phải "Viết đè" (Override) lại hàm __init__ ở Lớp Con.

Hàm super(): Khi viết đè, thay vì phải cặm cụi gõ lại `self.color = color`, `self.style = style`...
Ta dùng hàm `super()` để gọi Lớp Cha thức dậy và bảo: "Bố làm hộ con mấy cái cơ bản đi, con chỉ lo phần mới thôi!".
"""

class FuelCar(Car):
    # Viết đè hàm __init__, bổ sung thêm tham số `fuel_type`
    def __init__(self, color, style, fuel_type):
        # 1. Gọi hàm __init__ của Lớp Cha (Car) bằng super()
        # Đưa `color` và `style` cho Lớp Cha tự khởi tạo giùm.
        super().__init__(color, style) 
        
        # 2. Khởi tạo thêm thuộc tính Độc Quyền của Lớp Con
        self.fuel_type = fuel_type

    # Ta cũng có thể viết đè (Override) các hàm bình thường
    def change_speed(self, speed):
        self.speed = speed
        print(f"[Tiếng bô kêu phành phành] Xe xăng vọt lên tốc độ: {self.speed} km/h")

# Chạy thử
my_gas_car = FuelCar(color="Red", style="Sedan", fuel_type="Xăng A95")
print(f"Xe xăng vừa tạo   : Màu {my_gas_car.color}, Dùng nhiên liệu: {my_gas_car.fuel_type}")

# Gọi hàm change_speed (Lúc này nó sẽ ưu tiên chạy hàm của Lớp Con trước, ghi đè hoàn toàn hàm của Lớp Cha)
my_gas_car.change_speed(150)


# ==========================================
# 10. TÍNH ĐÓNG GÓI (ENCAPSULATION)
# ==========================================
print("\n--- 10. TÍNH ĐÓNG GÓI (ENCAPSULATION) ---")
"""
Tính đóng gói là cách chúng ta "giấu" và "bảo vệ" dữ liệu nhạy cảm bên trong Class, 
không cho người ngoài (đoạn code bên ngoài) tùy tiện chọc ngoáy, sửa đổi lung tung.

Như bạn đã phát hiện ra: Trong Python KHÔNG CÓ từ khóa public, protected hay private như Java/C++.
Mặc định ở Python, mọi biến khai báo đều là PUBLIC (Ai cũng thấy, ai cũng sửa được).
Tuy nhiên, Python dùng "Quy ước đặt tên" bằng Dấu Gạch Dưới để giả lập tính năng này:

1. Public (Không có gạch dưới, vd: self.speed):
   - Mở cửa tự do, ai truy cập từ bên ngoài cũng được.

2. Protected (CÓ 1 DẤU GẠCH DƯỚI, vd: self._color):
   - Ý nghĩa: "Đây là biến nội bộ, làm ơn đừng gọi hoặc sửa trực tiếp từ bên ngoài!".
   - Thực tế: Nó chỉ là "LUẬT MIỆNG". Nếu cố tình gọi `xe._color` thì code vẫn chạy ngon ơ. 
     Nhưng nó vi phạm quy tắc lịch sự trong cộng đồng lập trình và IDE sẽ gạch vàng cảnh báo.

3. Private (CÓ 2 DẤU GẠCH DƯỚI, vd: self.__style):
   - Ý nghĩa: Tuyệt mật! Cấm tiệt chọc vào từ bên ngoài!
   - Thực tế (Name Mangling): Python sẽ chủ động giấu cái biến này đi bằng cách làm méo tên của nó. 
     Nếu bạn cố tình gọi `xe.__style`, nó sẽ báo lỗi "Không tìm thấy". 
"""

class SecureCar:
    def __init__(self, color, style):
        self.speed = 0        # Public
        self._color = color   # Protected
        self.__style = style  # Private
        
    def print_info(self):
        # Hàm nằm BÊN TRONG Class thì gọi biến nào cũng được, là người nhà mà!
        print(f"Trong Class truy cập an toàn -> Màu: {self._color}, Dáng: {self.__style}")

my_secure_car = SecureCar("Black", "Sedan")
my_secure_car.print_info()

# THỬ THÁCH TRUY CẬP TỪ BÊN NGOÀI CLASS:
print("\n>>> Thử truy cập Public (speed):")
print("Kết quả:", my_secure_car.speed) # Ngon lành

print("\n>>> Thử truy cập Protected (_color):")
# Vẫn chạy được, nhưng "Không nên" làm vậy!
print("Kết quả:", my_secure_car._color) 

print("\n>>> Thử truy cập Private (__style):")
try:
    print(my_secure_car.__style)
except AttributeError as e:
    print("Báo lỗi:", e)
    print("=> GIẢI THÍCH: Python đã giấu biến này đi rồi, người ngoài không gọi trực tiếp được đâu!")

# BÍ KÍP "HẮC ÁM": Cách lách luật Private của Python.
# Dù là Private, Python thực chất chỉ lén đổi tên nó thành `_TênClass__TênBiến`. Ta vẫn có thể ép nó lòi ra:
print("\n>>> Dùng Bí kíp Hắc Ám gọi Private (__style):")
print("Kết quả lách luật:", my_secure_car._SecureCar__style)


# ==========================================
# 11. TÍNH ĐA HÌNH (POLYMORPHISM)
# ==========================================
print("\n--- 11. TÍNH ĐA HÌNH (POLYMORPHISM) ---")
"""
"Đa" là nhiều, "Hình" là hình thái. 
Tính đa hình nghĩa là: CÙNG 1 LỜI GỌI HÀM (một hành động), nhưng khi áp dụng lên 
các ĐỐI TƯỢNG KHÁC NHAU thì sẽ sinh ra các KẾT QUẢ KHÁC NHAU.

Ví dụ 1: Hàm built-in len() chính là minh chứng rõ nhất của tính đa hình có sẵn.
Cùng là gọi len(), nhưng đưa chuỗi vào thì đếm ký tự, đưa list vào thì đếm phần tử!
"""
print(">>> Ví dụ 1: Đa hình với hàm len()")
print("- Đưa vào Chuỗi 'Vietnam'      -> len = ", len("Vietnam"))
print("- Đưa vào List [1, 2, 3, 4]    -> len = ", len([1, 2, 3, 4]))
print("- Đưa vào Dict {'Name': 'Viet'}-> len = ", len({"Name": "Viet", "Job": "engineer"}))


"""
Ví dụ 2: Đa hình trong Class (Các loài động vật)
Hãy tưởng tượng bạn ra lệnh: "Kêu đi!" (gọi hàm speak).
- Đưa ra lệnh cho con Vịt -> Kêu "Quack"
- Đưa ra lệnh cho con Chó -> Kêu "Woof"
- Đưa ra lệnh cho con Mèo -> Kêu "Meow"
Mặc dù đều thực hiện hành động `speak()`, nhưng mỗi con vật tự biết cách kêu theo đúng bản năng của mình.
"""
print("\n>>> Ví dụ 2: Đa hình với Object (Động vật kêu)")

class Duck:
    def speak(self):
        print("Vịt đáp lời : Quack Quack!")

class Dog:
    def speak(self):
        print("Chó đáp lời : Woof Woof!")

class Cat:
    def speak(self):
        print("Mèo đáp lời : Meow Meow!")

# Đây là một hàm chung, chỉ việc nhận vào 1 con vật và ép nó kêu
def animal_speak(animal):
    animal.speak()

# Khởi tạo các con vật
duck = Duck()
dog = Dog()
cat = Cat()

# Sự vi diệu của đa hình: 
# Chỉ gọi chung 1 hàm animal_speak(), nhưng nhét con gì vào thì nó tự biết kêu tiếng con đó!
animal_speak(duck)
animal_speak(dog)
animal_speak(cat)


# ==========================================
# CHUYÊN ĐỀ: XỬ LÝ FILE TRONG PYTHON (FILE I/O)
# ==========================================

print("--- 1. MỞ FILE .TXT (Hàm open) ---")
"""
Công thức chuẩn: f = open(file, mode)
Trong đó:
- f: là "File object" (Biến đại diện cho file để ta tương tác)
- file: Đường dẫn tới file (tương đối hoặc tuyệt đối)
- mode: Chế độ mở file (Mở để làm gì?)

BẢNG CÁC CHẾ ĐỘ MỞ FILE (MODE):
+------+-------------------------------------------------------------------------+
| Mode | Ý nghĩa                                                                 |
+------+-------------------------------------------------------------------------+
| "r"  | Read: Mở chỉ để ĐỌC. (Đây là chế độ MẶC ĐỊNH nếu bạn không ghi mode).   |
| "w"  | Write: Mở chỉ để GHI. (Lưu ý: Sẽ GHI ĐÈ mất sạch nội dung cũ nếu có).   |
| "a"  | Append: Mở để GHI NỐI. (Gắn thêm nội dung mới vào cuối file hiện tại).  |
| "r+" | Read/Write: Mở vừa để ĐỌC vừa để GHI (Cũng ghi đè nội dung cũ).         |
| "x"  | Khởi tạo: Tạo ra một file mới tinh (Sẽ báo lỗi nếu file đã tồn tại).    |
+------+-------------------------------------------------------------------------+
"""

# ==========================================
# KHÁI NIỆM: ĐƯỜNG DẪN FILE (PATH)
# ==========================================
print("\n--- 2. HIỂU VỀ ĐƯỜNG DẪN (PATH) ---")
"""
Tham số `file` trong hàm open() chính là "địa chỉ nhà" của cái file đó.
Có 2 cách để chỉ đường trong lập trình:

1. ĐƯỜNG DẪN TƯƠNG ĐỐI (Relative Path):
   - Là cách chỉ đường BẮT ĐẦU TỪ vị trí hiện tại (nơi bạn đang đứng/nơi chứa file code).
   - Ưu điểm: Mang code sang máy khác vẫn chạy ngon lành, vì nó chỉ tìm xung quanh nó.
   - Ví dụ:
     + "nhat_ky.txt"             -> Tìm ngay tại thư mục hiện tại.
     + "thumuc_con/nhat_ky.txt"  -> Chui vào thư mục con rồi mới tìm.
     + "../nhat_ky.txt"          -> Lùi ra ngoài 1 thư mục (thư mục cha) rồi mới tìm.

2. ĐƯỜNG DẪN TUYỆT ĐỐI (Absolute Path):
   - Là cách chỉ đường đi từ GỐC CỦA Ổ ĐĨA, chính xác đến từng centimet.
   - Nhược điểm: Mang sang máy người khác dễ sập code vì đường dẫn máy họ không giống máy bạn.
   - Ví dụ:
     + Trên Windows  : "C:\\Users\\Administrator\\Desktop\\nhat_ky.txt" (Phải dùng 2 dấu gạch chéo)
     + Trên Linux/Mac: "/home/dotrongminh/Documents/nhat_ky.txt"
"""

# ==========================================
# THỰC HÀNH CÁC CHẾ ĐỘ MỞ FILE
# ==========================================

# Ví dụ 1: Tạo và Ghi file (Dùng chế độ 'w')
print("\n>>> Ví dụ 1: Tạo và Ghi file (Mode 'w')")
# Lưu ý: Tham số encoding="utf-8" giúp file ghi được tiếng Việt có dấu.
f_write = open("nhat_ky.txt", "w", encoding="utf-8")
f_write.write("Ngày 1: Hôm nay tôi học xử lý File trong Python.\n")
f_write.write("Chế độ 'w' sẽ tạo file mới hoặc xóa sạch file cũ nếu đã tồn tại.\n")
f_write.close()  # LUÔN NHỚ: Dùng xong phải ĐÓNG file lại để giải phóng bộ nhớ!
print("-> Đã tạo và ghi nội dung vào file 'nhat_ky.txt' thành công!")


# Ví dụ 2: Đọc file (Dùng chế độ 'r')
print("\n>>> Ví dụ 2: Đọc file (Mode 'r')")
f_read = open("nhat_ky.txt", "r", encoding="utf-8")
noi_dung = f_read.read()  # Đọc toàn bộ nội dung file
print("--- Nội dung đang có trong file ---")
print(noi_dung)
print("-----------------------------------")
f_read.close()


# Ví dụ 3: Ghi nối tiếp vào file (Dùng chế độ 'a')
print(">>> Ví dụ 3: Ghi nối thêm nội dung (Mode 'a')")
f_append = open("nhat_ky.txt", "a", encoding="utf-8")
f_append.write("Ngày 2: Chế độ 'a' giúp tôi viết tiếp mà không làm mất bài của Ngày 1.\n")
f_append.close()
print("-> Đã nối thêm 1 dòng vào cuối file 'nhat_ky.txt'. Chạy lại Ví dụ 2 để xem kết quả nhé!")


# ==========================================
# BÍ KÍP PRO: DÙNG TỪ KHÓA `with` (Context Manager)
# ==========================================
print("\n--- BÍ KÍP: TỰ ĐỘNG ĐÓNG FILE VỚI `with` ---")
"""
Lập trình viên thường mắc bệnh "Não cá vàng" - Mở file (open) xong quên Đóng (close).
Điều này gây treo máy hoặc rò rỉ bộ nhớ.
Để trị dứt điểm, Python sinh ra từ khóa `with`. Nó sẽ tự động đóng file ngay khi làm xong.
"""
# Cú pháp chuẩn chỉnh mà 99% Coder xịn đều dùng:
with open("nhat_ky.txt", "r", encoding="utf-8") as f:
    print("Nội dung file đọc bằng lệnh 'with':")
    print(f.read())
# Ra khỏi khối thụt lề này, file `f` đã tự động được ĐÓNG AN TOÀN! Không cần gõ f.close() nữa.


# ==========================================
# CÁC PHƯƠNG PHÁP ĐỌC FILE CHI TIẾT
# ==========================================
print("\n--- 3. CÁC CÁCH ĐỌC FILE (.read, .readline, .readlines) ---")

# (Tạo nhanh một file có 3 dòng để thực hành đọc)
with open("data.txt", "w", encoding="utf-8") as f_data:
    f_data.write("First line of the file.\n")
    f_data.write("Second line of the file.\n")
    f_data.write("Third line of the file.")


# 1. Đọc TOÀN BỘ nội dung: f.read()
print("\n>>> Cách 1: f.read() - Đọc một phát hết luôn")
with open("data.txt", "r", encoding="utf-8") as f:
    print(f.read())
    # Kết quả in ra y xì đúc nội dung file, giữ nguyên các dấu xuống dòng.


# 2. Đọc TỪNG DÒNG: f.readline()
print("\n>>> Cách 2: f.readline() - Đọc từng dòng một")
with open("data.txt", "r", encoding="utf-8") as f:
    print("Lần gọi 1:", f.readline(), end="") # Đọc dòng 1
    print("Lần gọi 2:", f.readline(), end="") # Đọc dòng 2
    # Ứng dụng: Rất hữu ích khi đọc file khổng lồ (vài GB), đọc dòng nào xử lý dòng đó để không tràn RAM.


# 3. Đọc NHIỀU DÒNG ra thẳng thành một LIST: f.readlines()
print("\n>>> Cách 3: f.readlines() - Đọc hết và tống vào một List (Danh sách)")
with open("data.txt", "r", encoding="utf-8") as f:
    lines_list = f.readlines()
    print("Danh sách các dòng:", lines_list)
    # Kết quả: ['First line...\n', 'Second line...\n', 'Third line...']


# 4. Ép kiểu trực tiếp thành LIST: list(f)
print("\n>>> Cách 4: list(f) - Cách viết ngắn gọn thay cho readlines()")
with open("data.txt", "r", encoding="utf-8") as f:
    print("Ép kiểu list :", list(f))
    # Kết quả y hệt f.readlines() nhưng code ngắn hơn 1 xíu.


# ==========================================
# CÁC PHƯƠNG PHÁP GHI FILE CHI TIẾT
# ==========================================
print("\n--- 4. CÁC CÁCH GHI FILE (write, writelines) VÀ CHẾ ĐỘ (w, a) ---")

# (Phục hồi lại file gốc 3 dòng để dễ quan sát sự thay đổi)
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("First line of the file.\nSecond line of the file.\nThird line of the file.")


# 1. Ghi đè toàn bộ nội dung: Mode "w" + f.write(text)
print("\n>>> Ghi đè 1: Dùng mode 'w' và f.write() - Cơn bão càn quét")
with open("data.txt", "w", encoding="utf-8") as f:
    f.write("Overwrite existing data.")
    print("- Đã ghi đè thành công! Toàn bộ 3 dòng cũ đã bị xóa sạch, thay bằng câu mới.")


# 2. Ghi đè nhiều dòng cùng lúc: Mode "w" + f.writelines(list)
print("\n>>> Ghi đè 2: Dùng f.writelines() - Ghi nguyên 1 danh sách")
# Chuẩn bị 1 cái list chứa các dòng. Lưu ý: Phải tự tay viết \n để nó xuống dòng!
lines = ['New line 1\n', 'New line 2\n', 'New line 3']
with open("data.txt", "w", encoding="utf-8") as f:
    f.writelines(lines)
    print("- Đã ghi đè bằng 1 danh sách 3 dòng mới.")


# 3. Ghi nối tiếp vào cuối file: Mode "a" (Append) + f.write(text)
print("\n>>> Ghi thêm: Dùng mode 'a' - Chắp vá hòa bình")
# Mode "a" cực kỳ an toàn vì nó KHÔNG động chạm đến nội dung cũ, chỉ dán thêm vào đuôi.
with open("data.txt", "a", encoding="utf-8") as f:
    f.write(" Append this text.")
    print("- Đã gắn thêm cụm từ ' Append this text.' vào đằng sau 'New line 3' lúc nãy.")


# ==========================================
# 5. ĐÓNG FILE THỦ CÔNG (f.close)
# ==========================================
print("\n--- 5. NGUYÊN TẮC THÉP: ĐÓNG FILE VỚI f.close() ---")
"""
Lúc nãy chúng ta dùng từ khóa `with` (VD: with open(...) as f:), Python đã TỰ ĐỘNG đóng file 
giúp chúng ta khi xong việc. Nó cực kỳ an toàn và được 99% lập trình viên ưa dùng.

NHƯNG, nếu bạn mở file theo cách CỔ ĐIỂN (thủ công) là gán thẳng vào biến:
`f = open("data.txt")`
thì Hệ điều hành sẽ cấp phát một lượng RAM để duy trì việc "giữ file đang mở".
Nếu xong việc mà bạn KHÔNG tự tay đóng nó lại, sẽ dẫn đến thảm họa:
1. Rò rỉ bộ nhớ (Memory Leak), máy tính chạy chậm dần.
2. File bị "Khóa" (Lock), các chương trình khác không thể sửa hay xóa file đó được.
3. Chữ bạn vừa `f.write()` có thể bị kẹt trong RAM (Buffer) mà chưa thực sự ghi xuống ổ cứng.

=> CHÚT LOGIC: Có MỞ thì phải có ĐÓNG!
"""

print("\n>>> Ví dụ mở và đóng file thủ công:")
# 1. Khai báo MỞ file
f_thu_cong = open("data.txt", "r", encoding="utf-8")
print("- Đã mở file thủ công để đọc.")

# 2. Làm mọi thao tác cần thiết
dong_dau = f_thu_cong.readline()
print(f"- Đọc thử 1 dòng xem sao: {dong_dau.strip()}")

# 3. Xong việc LẬP TỨC ĐÓNG FILE
f_thu_cong.close()
print("- Đã gọi lệnh f.close() để đóng file an toàn, trả lại bộ nhớ cho máy tính!")


# ==========================================
# CHUYÊN ĐỀ: XỬ LÝ LỖI VÀ NGOẠI LỆ (EXCEPTIONS)
# ==========================================
print("\n--- 6. TỔNG QUAN VỀ LỖI (ERROR) TRONG PYTHON ---")
"""
Khi code, máy tính báo lỗi là chuyện thường ngày ở huyện. Trong Python, lỗi được chia làm 2 phái:

1. LỖI CÚ PHÁP (Syntax Error):
- Lý do: Bạn viết sai ngữ pháp của Python (thiếu ngoặc, quên dấu hai chấm, sai thụt lề...).
- Hậu quả: Trình biên dịch từ chối hiểu. Chương trình KHÔNG THỂ CHẠY được dù chỉ 1 dòng code.
- Ví dụ: 
    if 6 > 5           <-- (Thiếu dấu hai chấm `:` ở đây)
        print("True")  
    => Báo lỗi: SyntaxError: expected ':'

2. LỖI LOGIC / NGOẠI LỆ (Logical Error / Exception):
- Lý do: Cú pháp của bạn hoàn hảo, nhưng lúc code chạy thực tế lại gặp phải một tình huống vô lý.
- Hậu quả: Chương trình vẫn chạy, nhưng khi chạm đến đúng dòng code chứa tình huống vô lý đó thì văng "Ngoại lệ" và sập nhánh đó.
- Ví dụ kinh điển:
    + Cố tình lấy 10 chia cho 0 (ZeroDivisionError)
    + Lấy số cộng với chữ (TypeError)
    + Mở một file không hề tồn tại (FileNotFoundError)
    + Gọi một biến chưa khai báo (NameError)


--- SƠ ĐỒ PHÂN CẤP CÁC NGOẠI LỆ (EXCEPTION HIERARCHY) ---
Tất cả các Ngoại lệ (Exception) thực chất đều là các LỚP (Class) được cấu trúc theo Tính Kế Thừa.
Tất cả đều là con cháu của Lớp Cha Tối Thượng tên là `BaseException`.

BaseException
 ├── KeyboardInterrupt (Khi bạn bấm Ctrl+C ở Terminal để ép dừng chương trình)
 └── Exception (Ông tổ của tất cả các Lỗi Logic thông thường)
      │
      ├── AttributeError  (Lỗi truy cập thuộc tính không có trong Class)
      ├── NameError       (Lỗi gọi tên một biến chưa từng được sinh ra)
      ├── EOFError        (Lỗi kết thúc file đột ngột)
      ├── TypeError       (Lỗi kiểu dữ liệu, vd: đem số cộng với chữ)
      ├── ValueError      (Lỗi giá trị, vd: ép chữ 'Vịt' thành số nguyên int)
      │
      ├── ArithmeticError (Nhánh lỗi Toán học)
      │    ├── ZeroDivisionError (Tội lỗi tày trời: Chia cho 0)
      │    ├── OverflowError     (Lỗi tính toán số quá lớn làm tràn bộ nhớ)
      │    └── FloatingPointError
      │
      ├── LookupError     (Nhánh lỗi Tìm kiếm dữ liệu)
      │    ├── IndexError (Lỗi truy cập List ngoài vùng phủ sóng, vd: list có 3 phần tử nhưng đòi lấy phần tử thứ 10)
      │    └── KeyError   (Lỗi tìm một Key không tồn tại trong Dictionary)
      │
      └── OSError         (Nhánh lỗi tương tác Hệ Điều Hành)
           ├── FileExistsError   (Lỗi tạo file nhưng file đã có sẵn)
           └── PermissionError   (Lỗi không đủ quyền Admin để đụng vào file)

-> Viết tính năng Try-Except chính là đi "Bắt" các Ngoại lệ này trong sơ đồ!
"""


# ==========================================
# 7. VÍ DỤ THỰC TẾ VỀ CÁC NGOẠI LỆ PHỔ BIẾN
# ==========================================
print("\n--- 7. CÁC NGOẠI LỆ (EXCEPTION) KINH ĐIỂN THƯỜNG GẶP ---")

# Chúng ta sẽ dùng khối lệnh Try-Except để "bắt" các lỗi này cho chương trình khỏi sập nhé!

# 1. IndexError: Truy cập List quá giới hạn
print("\n[1] Lỗi IndexError:")
try:
    danh_sach = ["Cam", "Quýt", "Mít"]
    # List có 3 phần tử (index từ 0 đến 2). Đòi lấy index 10 sẽ bị lỗi!
    print(danh_sach[10])
except IndexError as e:
    print("-> BẮT ĐƯỢC LỖI: Vượt quá giới hạn của List! (Chi tiết:", e, ")")

# 2. AttributeError: Truy cập thuộc tính không tồn tại của Lớp (Class)
print("\n[2] Lỗi AttributeError:")
try:
    # Mượn lại class Car ở đầu bài
    xe_xang = Car("Red", "Sedan")
    # Lớp Car không hề có thuộc tính 'canh_cua'
    print(xe_xang.canh_cua)
except AttributeError as e:
    print("-> BẮT ĐƯỢC LỖI: Thuộc tính không tồn tại trong Class! (Chi tiết:", e, ")")

# 3. ImportError: Nhập thư viện/module ma
print("\n[3] Lỗi ImportError:")
try:
    import thu_vien_khong_ton_tai
except ImportError as e:
    print("-> BẮT ĐƯỢC LỖI: Thư viện này không có trên đời! (Chi tiết:", e, ")")

# 4. KeyError: Tìm Key không tồn tại trong Dictionary
print("\n[4] Lỗi KeyError:")
try:
    tu_dien = {"Name": "Minh", "Age": 25}
    # Tìm cái key 'Job' không hề tồn tại trong tu_dien
    print(tu_dien["Job"])
except KeyError as e:
    print("-> BẮT ĐƯỢC LỖI: Không tìm thấy Key trong Dictionary! (Chi tiết:", e, ")")

# 5. NameError: Gọi biến từ cõi hư vô (Chưa khai báo)
print("\n[5] Lỗi NameError:")
try:
    # Biến 'nguoi_yeu_cu' chưa từng được tạo ra
    print(nguoi_yeu_cu)
except NameError as e:
    print("-> BẮT ĐƯỢC LỖI: Biến chưa được khai báo! (Chi tiết:", e, ")")

# 6. TypeError: Sai kiểu dữ liệu trầm trọng
print("\n[6] Lỗi TypeError:")
try:
    # Toán học không chấp nhận lấy Chữ cộng với Số
    ket_qua = "Hôm nay là mùng " + 1
except TypeError as e:
    print("-> BẮT ĐƯỢC LỖI: Sai kiểu dữ liệu, không thể cộng Số với Chữ! (Chi tiết:", e, ")")


# ==========================================
# 8. CẤU TRÚC CƠ BẢN CỦA KHỐI LỆNH TRY - EXCEPT
# ==========================================
print("\n--- 8. KHỐI LỆNH TRY...EXCEPT CƠ BẢN ---")
"""
Vừa nãy chúng ta đã xem các lỗi kinh điển. Vậy cú pháp gốc của nó hoạt động ra sao?

Cú pháp chuẩn:
try:
    # (Đưa đoạn code nghi ngờ có khả năng gây lỗi vào đây)
    # Python sẽ chạy bình thường. 
    # Nhưng nếu gặp lỗi ở dòng nào, nó lập tức DỪNG LẠI tại dòng đó và văng xuống khối 'except'.
except:
    # (Khối này sẽ hứng lỗi)
    # Sẽ chỉ chạy khi có lỗi xảy ra ở khối 'try'. Nếu không có lỗi, nó bị bỏ qua.
"""

print("\n>>> Ví dụ thực hành Try-Except:")

try:
    print("Bắt đầu khối try...")
    
    a = 5
    print("- Đã gán a = 5")
    
    # Cố tình tạo ra một phép tính vô lý (Chia cho số 0)
    print("- Chuẩn bị thực hiện a = a / 0")
    a = a / 0  
    
    # LƯU Ý: Vì dòng phía trên sinh ra lỗi, Python sẽ BỎ QUA toàn bộ các dòng phía sau 
    # trong khối try này và lập tức nhảy dù xuống khối except.
    print("- Dòng này SẼ KHÔNG BAO GIỜ được in ra!")
    a = a + 4
    
except:
    print("-> CÓ BIẾN! Đã xảy ra lỗi ở khối try! (Something is wrong here)")
    
print("Chương trình vẫn tiếp tục chạy ngon lành xuống dưới đây mà không bị sập (Crash).")


# ==========================================
# 9. MỆNH ĐỀ ELSE TRONG TRY-EXCEPT
# ==========================================
print("\n--- 9. KHỐI LỆNH TRY...EXCEPT...ELSE ---")
"""
Mệnh đề `else` sinh ra giống như một "Phần thưởng" cho việc chạy code không lỗi.
Khối `else` chỉ được thực thi DUY NHẤT khi toàn bộ code trong khối `try` chạy trót lọt 100% 
(nghĩa là không văng ra bất kỳ Exception nào).
Nếu khối `except` nhảy ra đỡ đạn, khối `else` sẽ bị bỏ qua.
"""

print("\n>>> Ví dụ Try-Except-Else (Trường hợp Code MƯỢT MÀ):")
try:
    print("- Bắt đầu khối try...")
    a = 5
    
    # Lần này ta chia cho 1 (Phép tính hợp lệ hoàn toàn, KHÔNG LỖI)
    a = a / 1  
    a = a + 4
    
except:
    # Vì try không có lỗi, Except thất nghiệp, ngồi chơi xơi nước.
    print("-> Khối Except: Có biến rồi! (Something is wrong here)")
    
else:
    # Vì try chạy mượt 100%, Else được phép lên tiếng.
    print("-> Khối Else: Mọi thứ đều ổn áp (Everything is fine)!")

print("=> Kết quả cuối cùng của a =", a)


# ==========================================
# 10. MỆNH ĐỀ FINALLY TRONG TRY-EXCEPT
# ==========================================
print("\n--- 10. KHỐI LỆNH TỐI THƯỢNG: FINALLY ---")
"""
Mệnh đề `finally` là "Trùm cuối" của hệ thống xử lý ngoại lệ.
Khối lệnh bên trong `finally` LUÔN LUÔN được thực thi ở bước cuối cùng, BẤT CHẤP mọi thứ:
- Dù khối `try` chạy trót lọt (không lỗi).
- Dù khối `try` bị lỗi bung bét và văng vào `except`.
- Thậm chí dù chương trình có sập (crash) vì một lỗi không lường trước được.

Tác dụng chính: Dùng để "dọn dẹp hiện trường" sau khi xong việc! 
Ví dụ kinh điển: Dùng để ép gọi hàm `f.close()` đóng file (như bài học trước), ngắt kết nối database, giải phóng RAM...
"""

print("\n>>> Ví dụ Try-Except-Else-Finally (Trọn bộ Combo Cấu Trúc Khủng Nhất):")
try:
    print("- Bước 1: Khối try bắt đầu chạy...")
    a = 5
    a = a / 0  # BÙM! Cố tình chia cho 0 để sinh ra lỗi
    a = a + 4
    
except:
    print("-> Bước 2 (Except): Đã đỡ đạn thành công! Có lỗi chia cho 0. (Something is wrong here)")
    
else:
    print("-> Bước 2 (Else): Mọi thứ suôn sẻ! (Sẽ KHÔNG ĐƯỢC CHẠY vì ở trên đã có lỗi)")
    
finally:
    print("-> Bước 3 (Finally): Dù thế giới có sụp đổ hay không, tao VẪN LUÔN CHẠY! (This message will always be printed)")

print("\n================= BÍ KÍP TỔNG KẾT ==================")
print("Quy trình chuẩn của bộ tứ quyền lực bắt lỗi trong Python:")
print("1. try     : Chỗ để thử chạy code (nguy cơ tiềm ẩn lỗi).")
print("2. except  : Bệnh viện cấp cứu (chỉ hoạt động khi try có lỗi).")
print("3. else    : Bữa tiệc ăn mừng (chỉ hoạt động khi try sạch sẽ, không lỗi).")
print("4. finally : Cô lao công dọn dẹp (LUÔN LUÔN CHẠY cuối cùng, không quan tâm gì hết).")
print("====================================================")
