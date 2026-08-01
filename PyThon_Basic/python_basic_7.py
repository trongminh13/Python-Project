# ==========================================
# KHAI BÁO DICTIONARY
# ==========================================

def dictionary_obj():
    # 1. Khai báo 1 dictionary rỗng
    data1 = {}
    print("1. Rỗng:", data1)

    # 2. Khai báo 1 dictionary với các cặp key-value
    data2 = {"name": "Viet", "age": 32, "job": "AI engineer"}
    print("2. Cặp key-value:", data2)

    # 3. Khai báo 1 dictionary với 1 list của các tuples
    data3 = dict([("name", "Viet"), ("age", 32), ("job", "AI engineer")])
    print("3. List của tuples:", data3)

    # 4. Khai báo 1 dictionary với 1 tuple của các lists
    data4 = dict((["name", "Viet"], ["age", 32], ["job", "AI engineer"]))
    print("4. Tuple của lists:", data4)

    # 5. Khai báo 1 dictionary với các đối số là key
    data5 = dict(name="Viet", age=32, job="AI engineer")
    print("5. Đối số là key:", data5)

# Gọi hàm để in ra kết quả
if __name__ == '__main__':
    dictionary_obj()

'''
Key phải là duy nhất(không khai báo key nhiều lần)
Key phải là bất biến(immutable)

khả biến (Mutable): List, dictionary, set 
bất biến (immutable): number, bool,string,tuple (1 khi khởi tạo rồi không thể thay đổi chúng được)

Value không có giới hạn gì
'''


a = 5
print(id(a))
a = 10
print(id(a))

#----------------

b = {"day": "saturday"}
print(id(b),b)
b["year"] = 2024
print(id(b),b)


# truy cập phần tử trong dictionary : dictionary_name[key_name]
data = {"name": "Viet", "age": 32, "job": "AI Engineer"}
print(data["age"])
# print(data["location"])


# truy cập phần tử trong dictionary(2) : dictionary_name.get(key_name)
datab = {"name": "Viet", "age": 32, "job": "AI Engineer"}
print(datab.get("age"))
print(datab.get("location"))



# thêm hoặc cập nhật phần tử trong dictionary : dictionary_name.[key_name] = value
datab = {"name": "Viet", "age": 32, "job": "AI Engineer"}
datab["gender"] = "male"
datab["age"] = 33
print(datab)

#xóa phần tử khỏi dictionary(1) : dictionary_name.pop(key_name)

datab = {"name": "Viet", "age": 32, "job": "AI Engineer"}
removed_value = datab.pop("age")
print(datab)
print(removed_value)

#xóa phần tử khỏi dictionary(3) :dictionary_name.clear()

datar = {"name": "Viet", "age": 32, "job": "AI Engineer"}
datar.clear()
print(datar)

# ==========================================
# TRẢ VỀ TẤT CẢ CÁC KEY, VALUE VÀ ITEM TRONG DICTIONARY
# ==========================================

data_kvi = {"name": "Viet", "age": 32, "job": "AI engineer"}

# 1. Trả về tất cả các keys: keys()
print("\n--- data.keys() ---")
print(data_kvi.keys())

# 2. Trả về tất cả các values: values()
print("\n--- data.values() ---")
print(data_kvi.values())

# 3. Trả về tất cả các items (cặp key-value): items()
print("\n--- data.items() ---")
print(data_kvi.items())

# 4. Ví dụ: Dùng vòng lặp for để duyệt qua từng cặp key-value
print("\n--- Duyệt Dictionary bằng vòng lặp for ---")
for key, value in data_kvi.items():
    print(f"Key: {key} -> Value: {value}")


# ==========================================
# ĐỐI TƯỢNG KHẢ BIẾN (MUTABLE) VÀ BẤT BIẾN (IMMUTABLE)
# ==========================================

print("\n--- ĐỐI TƯỢNG KHẢ BIẾN (MUTABLE) ---")
# Khả biến (Mutable): CÓ THỂ thay đổi nội dung (thêm, sửa, xóa) sau khi tạo.
# Các kiểu dữ liệu đại diện: List, Dictionary, Set.

# 1. Ví dụ với List
my_list = [1, 2, 3]
my_list[0] = 5         # Sửa phần tử đầu tiên
my_list.append(4)      # Thêm số 4 vào cuối list
my_list.pop(1)         # Xóa phần tử ở vị trí index = 1 (số 2)
print("List sau khi thay đổi:", my_list)      # Kết quả: [5, 3, 4]

# 2. Ví dụ với Dictionary
my_dict = {"name": "John", "age": 30}
my_dict["age"] = 31    # Cập nhật giá trị của key "age"
print("Dict sau khi thay đổi:", my_dict)      # Kết quả: {'name': 'John', 'age': 31}

# 3. Ví dụ với Set
my_set = {1, 2, 3}
my_set.add(4)          # Thêm phần tử số 4 vào set
print("Set sau khi thay đổi:", my_set)        # Kết quả: {1, 2, 3, 4}


print("\n--- ĐỐI TƯỢNG BẤT BIẾN (IMMUTABLE) ---")
# Bất biến (Immutable): KHÔNG THỂ thay đổi nội dung một khi đã khởi tạo.
# Các kiểu dữ liệu đại diện: Number, Bool, String, Tuple.

# 1. Ví dụ với Tuple
my_tuple = (2, 3, 5)
print("Tuple ban đầu:", my_tuple)
try:
    my_tuple[0] = 4    # Cố tình sửa đổi Tuple sẽ gây ra lỗi TypeError
except TypeError as e:
    print("Lỗi khi sửa Tuple:", e) 

# 2. Ví dụ với String
my_string = "Today is a beautiful day!"
print("String ban đầu:", my_string)
try:
    my_string[0] = "S" # Cố tình sửa đổi chữ cái đầu tiên của String sẽ gây ra lỗi TypeError
except TypeError as e:
    print("Lỗi khi sửa String:", e)


# ==========================================
# ĐỐI TƯỢNG BẤT BIẾN (IMMUTABLE) PHẦN 2: CHỨNG MINH BẰNG HÀM id()
# ==========================================
print("\n--- CHỨNG MINH TÍNH BẤT BIẾN BẰNG id() ---")
# Hàm id() trả về địa chỉ bộ nhớ (memory address) của một object.
# Đối với đối tượng bất biến, khi ta cố tình "thay đổi" giá trị của nó (VD: a = a + 1), 
# Python thực chất KHÔNG sửa object cũ, mà nó tạo ra một object mới tinh ở địa chỉ bộ nhớ khác, 
# sau đó trỏ biến của ta sang địa chỉ mới đó.

my_string_2 = "Today is a beautiful day!"
print("String:", my_string_2)
print("id(my_string_2) ban đầu:", id(my_string_2))
my_string_2 += " Let's go swimming"
print("id(my_string_2) sau khi nối chuỗi:", id(my_string_2)) 
# Bạn sẽ thấy ID thay đổi -> Nó là một chuỗi mới hoàn toàn!

my_number = 5
print("\nNumber:", my_number)
print("id(my_number) ban đầu:", id(my_number))
my_number = 6
print("id(my_number) sau khi gán = 6:", id(my_number)) 
# ID thay đổi

my_bool = True
print("\nBool:", my_bool)
print("id(my_bool) ban đầu:", id(my_bool))
my_bool = False
print("id(my_bool) sau khi gán = False:", id(my_bool)) 
# ID thay đổi

# ==========================================
# KHAI BÁO TUPLE
# ==========================================
print("\n--- CÁC CÁCH KHAI BÁO TUPLE ---")

# 1. Khai báo 1 tuple rỗng
tuple_1 = ()
print("1. Tuple rỗng:", tuple_1)

# 2. Khai báo 1 tuple có các giá trị nguyên
tuple_2 = (2, 0, 3, 1, -5, 2)
print("2. Giá trị nguyên:", tuple_2)

# 3. Khai báo 1 tuple có các giá trị chuỗi
tuple_3 = ("red", "green", "blue")
print("3. Giá trị chuỗi:", tuple_3)

# 4. Khai báo 1 tuple có các giá trị hỗn hợp
tuple_4 = (-2, 5.0, "Monday", [1, -2, 3])
print("4. Giá trị hỗn hợp:", tuple_4)

# 5. Khai báo 1 tuple có các giá trị giống nhau
# Lưu ý: Trong Python, để tạo tuple có 1 phần tử, bạn PHẢI thêm dấu phẩy (,)
# Nếu viết (5)*6 máy sẽ hiểu là phép toán 5*6=30. Phải viết là (5,)*6
tuple_5 = (5,) * 6
print("5. Giá trị giống nhau:", tuple_5)

# 6. Biến đổi 1 list thành tuple
tuple_6 = tuple([1, 2, 3])
print("6. Biến đổi List -> Tuple:", tuple_6)

# 7. Biến đổi 1 chuỗi thành tuple
tuple_7 = tuple("abc")
print("7. Biến đổi String -> Tuple:", tuple_7)

# 8. Tuple lồng nhau (Nested tuple)
tuple_8 = ((1, -2, 3), (2, -1), ("a", -1.5, 2, "b"))
print("8. Tuple lồng nhau:", tuple_8)


# ==========================================
# PACKING VÀ UNPACKING TRONG TUPLE
# ==========================================
print("\n--- PACKING VÀ UNPACKING ---")

# 1. Packing (Đóng gói)
# Bạn có thể gom nhiều giá trị vào một tuple mà KHÔNG CẦN dấu ngoặc tròn ()
packed_tuple = "Viet", 32, "AI Engineer"
print("Packing tuple:", packed_tuple)
print("Kiểu dữ liệu:", type(packed_tuple))

# 2. Unpacking (Giải nén)
# Phân tách các phần tử trong tuple ra thành các biến độc lập
# Lưu ý: Số lượng biến phải BẰNG ĐÚNG số lượng phần tử của tuple
name, age, job = packed_tuple
print(f"Unpacking: Tên: {name} | Tuổi: {age} | Nghề: {job}")

# 3. Unpacking nâng cao với dấu sao (*) (Gom phần thừa)
# Dấu * dùng để gom tất cả các phần tử còn dư lại vào một List
numbers = (10, 20, 30, 40, 50)
first, *middle, last = numbers
print(f"Unpacking với dấu *: Đầu={first} | Giữa={middle} | Cuối={last}")

# 4. Ứng dụng đỉnh cao của Packing/Unpacking: Hoán đổi 2 biến (Swap)
# Ở các ngôn ngữ khác, bạn phải dùng biến tạm (temp) để hoán đổi. 
# Nhưng ở Python, nhờ sức mạnh của Tuple Packing/Unpacking, bạn làm được chỉ với 1 dòng:
print("\n--- ỨNG DỤNG TUPLE: HOÁN ĐỔI BIẾN ---")
a = 5
b = 6
print(f"Trước khi hoán đổi: a = {a}, b = {b}")

a, b = b, a  # Vế phải tạo ra 1 tuple (b, a), sau đó giải nén ngược lại cho vế trái (a, b)

print(f"Sau khi hoán đổi: a = {a}, b = {b}")

# 5. Ứng dụng: Khai báo nhiều biến trên cùng 1 dòng (Multiple Assignment)
print("\n--- ỨNG DỤNG TUPLE: KHAI BÁO NHIỀU BIẾN ---")
# Thay vì phải viết 3 dòng: x = 100, y = 200, z = 300
# Bạn có thể gán giá trị cho nhiều biến cùng lúc trên 1 dòng nhờ Tuple Unpacking:
x, y, z = 100, 200, 300
print(f"Giá trị vừa khởi tạo: x = {x}, y = {y}, z = {z}")


# ==========================================
# TRUY CẬP PHẦN TỬ TRONG TUPLE BẰNG INDEX
# ==========================================
print("\n--- TRUY CẬP PHẦN TỬ TRONG TUPLE ---")
data_colors = ("red", "green", "blue", "yellow", "black")

print("data_colors[3]:", data_colors[3])      # Truy cập vị trí số 3 (tính từ 0) -> "yellow"
print("data_colors[-2]:", data_colors[-2])    # Truy cập ngược vị trí -2 (từ phải qua) -> "yellow"

try:
    print(data_colors[5]) # Cố tình truy cập index 5 (quá giới hạn, do tuple chỉ đến index 4)
except IndexError as e:
    print("Lỗi IndexError:", e) # Báo lỗi: tuple index out of range


# ==========================================
# CẮT TUPLE (SLICING)
# ==========================================
print("\n--- CẮT TUPLE (SLICING) ---")
data_slice = ("red", "green", "blue", "yellow", "black")
print("Cắt từ index 1 đến 3 (data_slice[1:4]):", data_slice[1:4]) 
# Bỏ qua index 0, lấy index 1, 2, 3 -> ('green', 'blue', 'yellow')


# ==========================================
# THAY ĐỔI GIÁ TRỊ TRONG TUPLE (TRƯỜNG HỢP ĐẶC BIỆT)
# ==========================================
print("\n--- THAY ĐỔI GIÁ TRỊ TRONG TUPLE (SHALLOW IMMUTABILITY) ---")
# LƯU Ý CỰC QUAN TRỌNG: 
# Tính bất biến (Immutable) chỉ áp dụng lên "bộ khung" của Tuple (nghĩa là không thể bớt hay thêm phần tử vào Tuple).
# Nhưng nếu bên trong Tuple lại có chứa một đối tượng KHẢ BIẾN (như một List), 
# thì ta hoàn toàn CÓ THỂ sửa đổi phần tử nằm bên trong cái List đó!

data_mixed = ("red", "green", ["light", "blue"], "yellow", "black")
print("Tuple ban đầu:", data_mixed)

data_mixed[2][0] = "dark"  # Chui vào List ở index 2, rồi sửa phần tử index 0 của nó thành "dark"
print("Tuple sau khi sửa List bên trong:", data_mixed) 
# Kết quả: ('red', 'green', ['dark', 'blue'], 'yellow', 'black')


# ==========================================
# XÓA TUPLE (HỦY DIỆT BIẾN)
# ==========================================
print("\n--- XÓA TUPLE ---")
data_to_del = ("red", "green", "blue", "yellow", "black")
print("Tuple chuẩn bị bị xóa:", data_to_del)

del data_to_del  # Lệnh del sẽ xóa sổ hoàn toàn biến này khỏi bộ nhớ

# Nếu cố tình in ra một biến đã bị xóa, máy sẽ báo lỗi NameError
try:
    print(data_to_del)
except NameError as e:
    print("Lỗi NameError (do biến đã bị xóa):", e)


# ==========================================
# CÁC THAO TÁC CƠ BẢN KHÁC TRÊN TUPLE
# ==========================================
print("\n--- CÁC THAO TÁC KHÁC TRÊN TUPLE ---")

# 1. Nối 2 Tuple lại với nhau (Sử dụng toán tử +)
# Vì Tuple bất biến nên thao tác này tạo ra 1 Tuple mới hoàn toàn
tuple_a = (2, 4, 6)
tuple_b = (1, 2, 3)
tuple_c = tuple_a + tuple_b
print("Nối 2 tuple:", tuple_c)

# 2. Tính số lượng phần tử (len)
data_len = (2, 4, 6, 8, 10)
print("Số lượng phần tử:", len(data_len))

# 3. Kiểm tra sự tồn tại (Toán tử in)
data_check = (2, 4, 6, 8, 10)
print("\nKiểm tra 6 có trong Tuple không?")
if 6 in data_check:
    print("-> 1A (Có)")
else:
    print("-> 1B (Không)")

print("Kiểm tra 5 có trong Tuple không?")
if 5 in data_check:
    print("-> 2A (Có)")
else:
    print("-> 2B (Không)")

# 4. Duyệt qua các phần tử bằng vòng lặp for
print("\nDuyệt Tuple bằng vòng lặp for:")
data_loop = ("red", "green", "blue")
for color in data_loop:
    print("-", color)

# 5. Sắp xếp Tuple (Dùng hàm sorted)
# LƯU Ý ĐẶC BIỆT: Hàm sorted() không sắp xếp trực tiếp Tuple cũ (vì nó bất biến).
# Mà hàm này sẽ trả về kết quả là một CÁI LIST MỚI (ngoặc vuông) chứa các phần tử đã sắp xếp.
data_sort = (3, 1, 4, 8)
print("\nTuple ban đầu:", data_sort)
sorted_data = sorted(data_sort)
print("Kết quả sau khi dùng sorted():", sorted_data)
print("Lưu ý! Kiểu dữ liệu lúc này đã bị biến thành:", type(sorted_data))

# 6. Đếm số lần xuất hiện của một phần tử (count)
print("\n--- HÀM COUNT() TRONG TUPLE ---")
data_count = ("red", "green", "blue", "red")
print("Tuple ban đầu:", data_count)

# Đếm số lần chữ "red" xuất hiện
print("Số lần 'red' xuất hiện:", data_count.count("red")) # Kết quả: 2

# Đếm số lần chữ "black" xuất hiện (không có trong tuple)
print("Số lần 'black' xuất hiện:", data_count.count("black")) # Kết quả: 0

# ==========================================
# CÁC HÀM TÍCH HỢP SẴN KHÁC CỦA TUPLE (TỪ BẢNG TỔNG KẾT)
# ==========================================
print("\n--- CÁC HÀM TÍCH HỢP KHÁC VỚI TUPLE ---")
data_math = (10, 50, 20, 40, 30)
print("Tuple số học (data_math):", data_math)

# 1. Hàm index(): Tìm vị trí của một phần tử
# Trả về index của phần tử đầu tiên tìm thấy. Sẽ báo lỗi ValueError nếu không tồn tại.
print("Vị trí (index) của số 20 là:", data_math.index(20)) # Kết quả: 2

# 2. Hàm min(): Trả về giá trị nhỏ nhất trong Tuple
print("Giá trị nhỏ nhất (min):", min(data_math)) # Kết quả: 10

# 3. Hàm max(): Trả về giá trị lớn nhất trong Tuple
print("Giá trị lớn nhất (max):", max(data_math)) # Kết quả: 50

# 4. Hàm sum(): Trả về tổng các phần tử trong Tuple
# Lưu ý: Hàm này chỉ dùng được nếu Tuple chứa TOÀN LÀ SỐ
print("Tổng tất cả các phần tử (sum):", sum(data_math)) # Kết quả: 150



# ==========================================
# CẤU TRÚC DỮ LIỆU: SET (TẬP HỢP)
# ==========================================

"""
TỔNG QUAN VỀ SET:
Set là một tập hợp các phần tử KHÔNG trùng nhau và KHÔNG có thứ tự.

Đặc điểm nhận dạng:
1. Không có thứ tự: Các phần tử trong Set không được lưu trữ theo một thứ tự cụ thể nào. 
   Mỗi lần in ra màn hình bạn có thể sẽ thấy thứ tự bị xáo trộn.
2. Không trùng lặp: Không bao giờ tồn tại 2 giá trị giống hệt nhau trong một Set. 
   Nếu bạn cố tình đưa vào các giá trị trùng lặp, Set sẽ tự động loại bỏ những phần dư thừa.
3. Không có chỉ số (index): Bạn KHÔNG THỂ truy cập phần tử bằng index (như data[0] hay data[1]) vì nó không có thứ tự.
4. Khả biến (Mutable): Bản thân cái Set là một "cái túi" có thể mở ra để thêm hoặc bớt phần tử.
5. Ràng buộc phần tử: Dù "cái túi" Set là Khả biến, nhưng NHỮNG MÓN ĐỒ chứa bên trong nó BẮT BUỘC PHẢI LÀ BẤT BIẾN (Immutable) - ví dụ: Number, String, Tuple.
"""

print("--- 1. KHỞI TẠO SET CƠ BẢN ---")
# Lưu ý: Set dùng ngoặc nhọn {} giống hệt Dictionary, nhưng nó chỉ chứa Giá trị chứ không chứa Cặp Key:Value.

# Khởi tạo Set với các kiểu dữ liệu khác nhau
set_string = {"red", "green", "blue"}
set_number = {1, 4, 2, 5, 7}
set_mixed = {"red", 1, True, 5.6}

print("Set chuỗi:", set_string)
print("Set số:", set_number)
print("Set hỗn hợp:", set_mixed)


print("\n--- 2. ĐẶC TÍNH: TỰ ĐỘNG LOẠI BỎ TRÙNG LẶP ---")
# Khởi tạo một Set cố tình chứa nhiều chữ "red" và "blue" bị lặp lại
data_dup = {"red", "green", "blue", "red", "blue", "white"}

print("Dữ liệu truyền vào : {'red', 'green', 'blue', 'red', 'blue', 'white'}")
print("Kết quả của Set    :", data_dup) 
# Kết quả sẽ tự động bị xóa các chữ bị trùng, chỉ còn: {'green', 'white', 'blue', 'red'} (thứ tự ngẫu nhiên)


print("\n--- 3. QUY TẮC: PHẦN TỬ TRONG SET PHẢI LÀ BẤT BIẾN ---")

# Hợp lệ: Tuple là kiểu Bất biến (Immutable), nên nó ĐƯỢC PHÉP nằm trong Set
data_valid = {"red", ("light", "blue"), "white"}
print("Nhét Tuple vào Set -> THÀNH CÔNG!")
print("Dữ liệu:", data_valid)

# KHÔNG Hợp lệ: List là kiểu Khả biến (Mutable), nên nó KHÔNG ĐƯỢC PHÉP nằm trong Set
print("\nNhét List vào Set -> SẼ BỊ VĂNG LỖI TYPEERROR!")
try:
    # Cố tình nhét một cái List ["light", "blue"] vào trong Set
    data_invalid = {"red", ["light", "blue"], "white"}
except TypeError as e:
    # Máy sẽ báo lỗi: unhashable type: 'list' (Kiểu dữ liệu list không được phép đưa vào Set)
    print("Lỗi hệ thống báo:", e) 


# ==========================================
# KHỞI TẠO SET BẰNG HÀM SET() (ÉP KIỂU)
# ==========================================
print("\n--- 4. DÙNG HÀM SET() ĐỂ TẠO SET TỪ STRING HOẶC LIST ---")

# Biến đổi String thành Set
# Mỗi ký tự trong chuỗi sẽ tách ra thành 1 phần tử. Các ký tự trùng nhau sẽ tự động bị loại bỏ.
data_str = set("Wednesday")
print('Từ String set("Wednesday"):', data_str) 
# Kết quả: {'e', 'y', 'n', 'W', 'a', 's', 'd'} (chữ 'e' và 'd' lặp lại đã bị lọc bớt)

# Biến đổi List thành Set
# Rất hữu ích khi bạn có 1 List chứa dữ liệu rác/lặp lại và muốn lọc lấy các giá trị duy nhất (unique)
data_list = set([1, 2, 3, 4, 5])
print("Từ List set([1, 2, 3, 4, 5]):", data_list) 
# Kết quả: {1, 2, 3, 4, 5}


# ==========================================
# THÊM PHẦN TỬ VÀO SET
# ==========================================
print("\n--- 5. THÊM 1 PHẦN TỬ (HÀM ADD) ---")
# Hàm add() dùng để thêm đúng 1 phần tử vào Set. 
# Chú ý: Hàm add() thay đổi trực tiếp Set gốc và nó trả về kết quả là None.

data_add = {2, 4, 6}
print("Set ban đầu:", data_add)

data_add.add(10)
print("Sau khi dùng add(10):", data_add) 

data_add.add(4) # Cố tình add một số 4 (đã có sẵn trong Set)
print("Sau khi cố tình add(4) lần nữa:", data_add) 
# Kết quả: Không có gì thay đổi vì số 4 đã tồn tại rồi


print("\n--- 6. THÊM NHIỀU TẬP HỢP CÙNG LÚC (HÀM UPDATE) ---")
# Hàm update() dùng để hợp nhất nhiều Set (hoặc List, Tuple) vào Set hiện tại.
# Chú ý: Tương tự add(), hàm update() thay đổi trực tiếp Set gốc và trả về None.

data_update = {2, 4, 6}
print("Set ban đầu:", data_update)

data_update.update({-1, -3, 5})
print("Sau khi update thêm 1 Set mới {-1, -3, 5}:", data_update) 

# Hợp nhất cùng lúc nhiều Set
data_update.update({1, 3}, {4, 8}) # Chú ý số 4 bị lặp lại
print("Sau khi update nhiều Set cùng lúc ({1, 3} và {4, 8}):", data_update)
# Số 4 bị trùng lặp sẽ tự động bị Set "tiêu diệt"


# ==========================================
# CÁC CÁCH XÓA PHẦN TỬ KHỎI SET
# ==========================================

print("\n--- 7. XÓA BẰNG HÀM REMOVE() ---")
# Hàm remove() sẽ tìm và xóa phần tử. 
# LƯU Ý/NHƯỢC ĐIỂM: Nếu phần tử bạn muốn xóa KHÔNG TỒN TẠI, máy sẽ văng lỗi KeyError.
data_remove = {2, 4, 6}
print("Set ban đầu:", data_remove)

data_remove.remove(4)
print("Sau khi remove(4):", data_remove) # Còn lại {2, 6}

try:
    data_remove.remove(1) # Cố tình xóa số 1 không tồn tại trong Set
except KeyError as e:
    print("Lỗi khi dùng remove(1): KeyError - Không tìm thấy số", e)


print("\n--- 8. XÓA BẰNG HÀM DISCARD() ---")
# Hàm discard() có chức năng giống hệt remove(), nhưng ƯU ĐIỂM LỚN NHẤT là nó AN TOÀN hơn:
# Nếu phần tử không tồn tại, nó sẽ lờ đi (bỏ qua) chứ KHÔNG BÁO LỖI.
data_discard = {2, 4, 6}
print("Set ban đầu:", data_discard)

data_discard.discard(4)
print("Sau khi discard(4):", data_discard) # Còn lại {2, 6}

data_discard.discard(1) # Cố tình xóa số 1 không tồn tại
print("Sau khi discard(1) không tồn tại:", data_discard) 
# Vẫn giữ nguyên {2, 6}, chương trình chạy êm ru, KHÔNG CÓ LỖI XẢY RA!


print("\n--- 9. XÓA NGẪU NHIÊN BẰNG HÀM POP() ---")
# Hàm pop() sẽ "bốc" ngẫu nhiên 1 phần tử ra khỏi Set và xóa nó đi, đồng thời TRẢ VỀ phần tử vừa bốc đó.
# Vì Set là cấu trúc "Không có thứ tự", nên bạn không thể đoán trước nó sẽ bốc trúng phần tử nào.
data_pop = {2, 4, 6}
print("Set ban đầu:", data_pop)

item = data_pop.pop()
print("Phần tử ngẫu nhiên vừa bị lấy ra:", item)
print("Set sau khi bị pop():", data_pop)


print("\n--- 10. XÓA SẠCH SÀNH SANH BẰNG HÀM CLEAR() ---")
# Hàm clear() xóa toàn bộ dữ liệu, biến nó thành một Set rỗng.
data_clear = {2, 4, 6}
data_clear.clear()
print("Set sau khi dùng clear():", data_clear) 
# Máy sẽ in ra chữ set() để biểu diễn đây là một Set trống không.


# ==========================================
# TÍNH SỐ PHẦN TỬ (LEN)
# ==========================================
print("\n--- 11. ĐẾM SỐ PHẦN TỬ BẰNG HÀM LEN() ---")
# Hàm len() đếm số lượng phần tử. 
# Hãy ghi nhớ: Set luôn tự động xóa trùng lặp TRƯỚC KHI len() kịp đếm!
data_len_1 = {2, 4, 6, 8, 10}
print("Đếm số lượng {2, 4, 6, 8, 10} =", len(data_len_1)) # 5

data_len_2 = {2, 4, 6, 8, 10, 6, 8} # Số 6 và 8 bị cố tình lặp lại
print("Đếm số lượng {2, 4, 6, 8, 10, 6, 8} =", len(data_len_2)) 
# Kết quả vẫn là 5! Vì mấy số 6 và 8 thừa thãi đã bị tiêu diệt từ trong trứng nước rồi.


# ==========================================
# CÁC THAO TÁC CƠ BẢN KHÁC TRÊN SET
# ==========================================

print("\n--- 12. KIỂM TRA SỰ TỒN TẠI (TOÁN TỬ 'IN') ---")
# BÍ MẬT CỦA SET: Tốc độ kiểm tra "in" của Set nhanh hơn List/Tuple hàng ngàn lần (nhờ thuật toán Hash Table)!
# Nếu bạn cần kiểm tra xem 1 user có nằm trong danh sách đen không, hãy dùng Set!
data_check = {2, 4, 6, 8, 10}

print("Kiểm tra số 6 có trong Set không?")
if 6 in data_check:
    print("-> 1A (Có)")
else:
    print("-> 1B (Không)")

print("\nKiểm tra số 5 có trong Set không?")
if 5 in data_check:
    print("-> 2A (Có)")
else:
    print("-> 2B (Không)")


print("\n--- 13. DUYỆT QUA CÁC PHẦN TỬ (VÒNG LẶP 'FOR') ---")
# Dùng vòng lặp for y hệt như List hay Tuple.
# LƯU Ý: Vì Set không có thứ tự, nên kết quả in ra sẽ bị xáo trộn lung tung, không theo thứ tự lúc khai báo.
data_loop = {"red", "green", "blue"}
print("Duyệt Set {'red', 'green', 'blue'}:")
for color in data_loop:
    print("-", color)


# ==========================================
# CÁC PHÉP TOÁN TẬP HỢP TOÁN HỌC (VENN DIAGRAM)
# ==========================================
# Đây là phần tạo nên "linh hồn" và sức mạnh thực sự của Set!

print("\n" + "="*50)
print("CÁC PHÉP TOÁN TẬP HỢP TOÁN HỌC (VENN DIAGRAM)")
print("="*50)

set1 = {'red', 'green', 'blue'}
set2 = {'yellow', 'red', 'orange'}
print(f"Set 1 (A): {set1}")
print(f"Set 2 (B): {set2}")

print("\n--- 14. PHÉP HỢP (UNION) ---")
# Ý nghĩa: Lấy TẤT CẢ các phần tử của cả 2 tập hợp (tự động gom nhóm phần trùng lặp lại thành 1).
# Cú pháp: A | B hoặc A.union(B)
print("Dùng toán tử | :", set1 | set2)
print("Dùng hàm union():", set1.union(set2))
# Kết quả: Tập hợp tất cả các màu

print("\n--- 15. PHÉP GIAO (INTERSECTION) ---")
# Ý nghĩa: Chỉ lấy phần CHUNG (những phần tử xuất hiện ở CẢ 2 tập hợp).
# Cú pháp: A & B hoặc A.intersection(B)
print("Dùng toán tử &       :", set1 & set2)
print("Dùng hàm intersection():", set1.intersection(set2))
# Kết quả: {'red'} (Vì 'red' nằm trong cả 2 Set)

print("\n--- 16. PHÉP HIỆU (DIFFERENCE) ---")
# Ý nghĩa: Lấy những phần tử "Chỉ có ở A mà KHÔNG CÓ ở B".
# Cú pháp: A - B hoặc A.difference(B)
print("Dùng toán tử -     :", set1 - set2)
print("Dùng hàm difference():", set1.difference(set2))
# Kết quả: {'green', 'blue'} (Màu 'red' bị loại vì nó cũng nằm trong B)

print("\n--- 17. PHÉP HIỆU ĐỐI XỨNG (SYMMETRIC DIFFERENCE) ---")
# Ý nghĩa: Lấy tất cả mọi thứ NGOẠI TRỪ phần chung. (Chỉ lấy phần riêng của từng bên).
# Cú pháp: A ^ B hoặc A.symmetric_difference(B)
print("Dùng toán tử ^                 :", set1 ^ set2)
print("Dùng hàm symmetric_difference():", set1.symmetric_difference(set2))
# Kết quả: Bỏ 'red', lấy tất cả các màu còn lại của cả 2 bên.
