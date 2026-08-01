#Chuỗi kí tự

# ==========================================
# CẤU TRÚC DỮ LIỆU: STRING (CHUỖI KÝ TỰ)
# ==========================================

print("--- 1. CÁCH KHAI BÁO STRING ---")
# String là một tập hợp các ký tự nằm trong 1 nháy đơn, 1 nháy đôi, 3 nháy đơn hoặc 3 nháy đôi.

# Khai báo trên 1 dòng
str1 = 'This is a string.'
str2 = "This is also a string."
print("Dùng 1 nháy đơn :", str1)
print("Dùng 1 nháy đôi :", str2)

# Khai báo trên nhiều dòng (dùng 3 nháy)
str3 = '''
Sometimes you want to write
a string in multiple lines.
Here is one example.
'''

str4 = """
If you read until the end
of this string, you will realize
that you waste 5 seconds of your life.
This is again another string
written in multiple lines.
"""
print("\nDùng 3 nháy đơn:\n", str3)
print("Dùng 3 nháy đôi:\n", str4)


print("\n--- 2. BIẾN ĐỔI KIỂU DỮ LIỆU KHÁC SANG STRING (ÉP KIỂU) ---")
# Dùng hàm str(any_object) để biến mọi thứ thành chuỗi ký tự.

# 2.1 Ép kiểu Số nguyên (int)
int_value = 1991
string_value1 = str(int_value)
print("Biến int thành chuỗi   :", string_value1)
print("Kiểu dữ liệu lúc này   :", type(string_value1)) # Sẽ ra <class 'str'>

# 2.2 Ép kiểu Số thực (float)
float_value = 10.2
string_value2 = str(float_value)
print("\nBiến float thành chuỗi :", string_value2)
print("Kiểu dữ liệu lúc này   :", type(string_value2)) # Sẽ ra <class 'str'>

# 2.3 Ép kiểu List khổng lồ chứa đủ thứ dữ liệu
list_data = [1991, 10.2, "Monday", (2, 3), {"flower": "rose"}]
string_value3 = str(list_data)
print("\nBiến List thành chuỗi  :", string_value3)
print("Kiểu dữ liệu lúc này   :", type(string_value3)) 
# LƯU Ý QUAN TRỌNG: 
# Khi ép List thành String, toàn bộ dấu ngoặc vuông [], ngoặc tròn (), ngoặc nhọn {}... 
# đều bị coi là những "ký tự văn bản" bình thường chứ không còn tính năng cấu trúc dữ liệu nữa.


# ==========================================
# TRUY CẬP VÀ CẮT CHUỖI (INDEXING & SLICING)
# ==========================================

print("\n--- 3. TRUY CẬP KÝ TỰ BẰNG CHỈ SỐ (INDEX) ---")
# String được tổ chức y hệt như một List chứa các ký tự.
# Index dương (trái qua phải): Bắt đầu từ 0
# Index âm (phải qua trái) : Bắt đầu từ -1
text_index = "ABCDEFGHI"
print(f'Chuỗi gốc: "{text_index}"')

# Truy cập chữ 'B' (Vị trí dương là 1, vị trí âm là -8)
print("Truy cập text_index[1] :", text_index[1])   # B
print("Truy cập text_index[-8]:", text_index[-8])  # B

# Truy cập chữ 'D' (Vị trí dương là 3, vị trí âm là -6)
print("Truy cập text_index[3] :", text_index[3])   # D
print("Truy cập text_index[-6]:", text_index[-6])  # D


print("\n--- 4. CẮT CHUỖI (SLICE STRING) ---")
# Cú pháp: string_name[begin : end : step]
# Nhắc lại: Lấy từ begin và dừng lại TRƯỚC end (không lấy end).
text_slice = "ABCDEFGHI"
print(f'Chuỗi gốc: "{text_slice}"')

# Cắt từ vị trí số 2 (chữ C) đến TRƯỚC vị trí số 7 (chữ H)
print("Cắt text_slice[2:7] :", text_slice[2:7]) # CDEFG


print("\n--- 5. ĐẢO NGƯỢC CHUỖI (REVERSE) ---")
# Đây là "tuyệt chiêu" kinh điển trong Python: Dùng Slice với step = -1
text_reverse = "ABCDEFGHI"
print("Chuỗi gốc            :", text_reverse)
print("Đảo ngược [::-1]     :", text_reverse[::-1]) # IHGFEDCBA


# ==========================================
# ĐẶC TÍNH BẤT BIẾN CỦA STRING (IMMUTABLE)
# ==========================================

print("\n--- 6. CHỨNG MINH STRING LÀ BẤT BIẾN ---")
# String "cứng đầu" giống hệt Tuple. Khi đã tạo ra thì KHÔNG ĐƯỢC PHÉP sửa từng phần bên trong nó.
text_immutable = "ABCDEFGHI"
print(f'Chuỗi ban đầu: "{text_immutable}"')
print('Hành động: Cố tình đổi chữ "A" ở đầu thành "P" (text_immutable[0] = "P")')

try:
    # Nếu là List thì thao tác này rất bình thường, nhưng String thì SẼ VĂNG LỖI!
    text_immutable[0] = "P"
except TypeError as e:
    # Lỗi: 'str' object does not support item assignment
    print("-> Hệ thống báo lỗi TypeError:", e)
    print("-> BÀI HỌC: String là dữ liệu Bất biến (Immutable). Đã tạo ra là chốt, cấm sửa!")


print("\n--- 7. CÁCH 'LÁCH LUẬT' ĐỂ THAY ĐỔI STRING ---")
# Vì String là Bất biến nên cấm sửa trực tiếp. 
# CÁCH GIẢI QUYẾT: Dùng phép Cắt chuỗi (Slice) để lấy khúc sau, rồi Gép (Cộng) với ký tự mới để tạo ra hẳn 1 CHUỖI MỚI.
string_old = "ABCDEFGHI"
print('Chuỗi cũ  :', string_old)

# Ghép chữ "P" với phần còn lại của chuỗi cũ (từ vị trí số 1 đến hết chuỗi)
new_string = "P" + string_old[1:]
print('Chuỗi mới :', new_string) # Kết quả: PBCDEFGHI


# ==========================================
# NỐI CHUỖI (KẾT HỢP CÁC STRING)
# ==========================================

print("\n--- 8. NỐI CHUỖI BẰNG TOÁN TỬ CỘNG (+) ---")
# Bạn có thể cộng các chuỗi y như cộng các con số.
string_plus = "Hello," + " " + "World!"
print("Sau khi dùng dấu + :", string_plus)

# Dùng += để nối thêm chuỗi mới vào đuôi chuỗi hiện tại (cách này dân code dùng cực nhiều)
string_plus += " I start learning Python today"
print("Sau khi dùng dấu +=:", string_plus)


print("\n--- 9. NỐI CHUỖI BẰNG CÁCH... VIẾT LIỀN NHAU ---")
# Một "tính năng ẩn" siêu thú vị của Python: 
# Cứ đặt các chuỗi (nằm trong ngoặc) sát cạnh nhau, Python sẽ tự động "hút" và nối chúng lại!
# Bạn thậm chí có thể dùng lẫn lộn cả nháy đơn và nháy đôi.
string_auto = "Hello, ""World! "'Python'
print("Viết liền nhau (tự động hút):", string_auto)
# Kết quả: Hello, World! Python


# ==========================================
# CÁC THAO TÁC CƠ BẢN VÀ HÀM TÍCH HỢP TRÊN STRING
# ==========================================

print("\n--- 10. NHÂN BẢN STRING (TOÁN TỬ *) ---")
# Bạn có thể copy paste (nhân bản) một chuỗi lên nhiều lần bằng dấu *
string_mul = "Hello "
string_mul = string_mul * 5
print("Nhân bản 5 lần bằng dấu * :", string_mul)
# Kết quả: Hello Hello Hello Hello Hello 


print("\n--- 11. TÍNH ĐỘ DÀI CỦA STRING (HÀM LEN) ---")
# Hàm len() đếm xem chuỗi có bao nhiêu ký tự (Lưu ý: Nó đếm CẢ DẤU CÁCH và các dấu câu).
string_len = "hello!"
print(f'Độ dài của chuỗi "{string_len}" là:', len(string_len)) # Kết quả: 6 (gồm 5 chữ và 1 dấu !)


print("\n--- 12. THAY THẾ KÝ TỰ (HÀM REPLACE) ---")
# Cú pháp: string_name.replace(old_text, new_text)
# Sức mạnh: Nó tìm TẤT CẢ những chỗ nào giống 'old_text' và thay thế hết bằng 'new_text'.
# LƯU Ý KỸ: Hàm này trả về một CHUỖI MỚI đã được sửa, chứ không hề làm thay đổi chuỗi gốc (vì String là Immutable).
string_replace = "long, longer, longest"
print("Chuỗi ban đầu:", string_replace)

# Đổi toàn bộ chữ "long" thành chữ "high"
string_replaced = string_replace.replace("long", "high")
print("Sau khi replace('long', 'high'):", string_replaced)
# Kết quả: high, higher, highest


print("\n--- 13. CHUYỂN ĐỔI IN HOA / IN THƯỜNG ---")
# Rất hữu ích khi bạn muốn chuẩn hóa dữ liệu người dùng nhập vào (ví dụ: gõ tên, email).
string_case = "Ho Chi Minh city"
print(f'Chuỗi gốc: "{string_case}"\n')

# 1. lower(): Ép tất cả thành chữ thường
print("1. Dùng lower()      :", string_case.lower())      # ho chi minh city

# 2. upper(): Ép tất cả thành CHỮ IN HOA
print("2. Dùng upper()      :", string_case.upper())      # HO CHI MINH CITY

# 3. capitalize(): Chỉ in hoa đúng 1 chữ cái đầu tiên của cả câu, phần còn lại viết thường hết
print("3. Dùng capitalize() :", string_case.capitalize()) # Ho chi minh city

# 4. title(): In hoa chữ cái đầu tiên của MỖI TỪ (Chuẩn format viết Tên riêng / Tiêu đề sách)
print("4. Dùng title()      :", string_case.title())      # Ho Chi Minh City


print("\n--- 14. KIỂM TRA CHUỖI CON (TOÁN TỬ 'IN') ---")
# Cú pháp: substring in string
# Trả về True nếu chuỗi con (substring) có mặt bên trong chuỗi lớn (string), ngược lại trả về False.
# ĐẶC BIỆT LƯU Ý: Phân biệt chữ hoa và chữ thường (Case-sensitive)!
string_check = "Today is a beautiful day"
substring1 = "beautiful"
substring2 = "monday"

print(f'Chuỗi gốc: "{string_check}"')
print(f'Hỏi: Chữ "{substring1}" có nằm trong chuỗi gốc không? -> Kết quả:', substring1 in string_check) # True
print(f'Hỏi: Chữ "{substring2}" có nằm trong chuỗi gốc không? -> Kết quả:', substring2 in string_check) # False


# ==========================================
# CÁC KÝ TỰ ĐẶC BIỆT (ESCAPE SEQUENCE)
# ==========================================
print("\n--- 15. KÝ TỰ ĐẶC BIỆT (DÙNG DẤU GẠCH CHÉO NGƯỢC \\) ---")
"""
Ý Nghĩa: Đôi khi chúng ta muốn in ra một ký tự "cấm" (như dấu nháy) hoặc muốn định dạng đoạn văn bản.
Lúc này, ta dùng dấu \ (Backslash) đặt trước ký tự đó để báo cho Python biết: "Hãy coi nó là văn bản bình thường".

Các Ký tự đặc biệt hay dùng nhất:
\\' : In ra dấu Nháy đơn
\\" : In ra dấu Nháy kép
\\\\ : In ra dấu Gạch chéo ngược
\\n : Xuống dòng (New line)
\\t : Thụt lề (Tab)
"""

# VÍ DỤ 1: Sửa lỗi cú pháp khi dùng nháy đơn
# Nếu viết 'Viet's home', Python sẽ tưởng dấu nháy ở chữ s là kết thúc chuỗi và báo lỗi SyntaxError!
# Cách khắc phục: Thêm dấu \ vào trước dấu nháy cần in.
text_escape1 = 'Viet\'s home in Hanoi'
print("Ví dụ dùng \\' :", text_escape1)

# VÍ DỤ 2: Xuống dòng và Thụt lề
text_escape2 = "Let\'s learn Python together!\nThis is\n\ta Python class"
print("\nVí dụ dùng \\n (xuống dòng) và \\t (thụt lề):")
print(text_escape2)


print("\n--- 16. TÌM VỊ TRÍ CHUỖI CON (HÀM FIND) ---")
# Hàm find() dùng để dò xem chuỗi con bắt đầu từ vị trí (index) số mấy trong chuỗi mẹ.
# LƯU Ý 1: Nếu chuỗi con xuất hiện nhiều lần, nó chỉ trả về vị trí của chữ cái ĐẦU TIÊN mà nó bắt gặp.
# LƯU Ý 2: Nếu tìm đỏ mắt mà KHÔNG THẤY, nó sẽ tự động trả về số -1.
string_find = "Today is a beautiful day"
substring_find1 = "beautiful"
substring_find2 = "monday"

print(f'Chuỗi gốc: "{string_find}"')
print("Vị trí chữ 'beautiful' là :", string_find.find(substring_find1)) # 11 (Bắt đầu từ chữ 'b' ở index số 11)
print("Vị trí chữ 'monday' là    :", string_find.find(substring_find2)) # -1 (Tìm không ra nên báo -1)


print("\n--- 17. DUYỆT TỪNG KÝ TỰ BẰNG VÒNG LẶP FOR ---")
# Vì String bản chất được tổ chức y hệt như một List chứa các ký tự, 
# nên bạn hoàn toàn có thể dùng vòng lặp for để "bốc" từng chữ cái ra.
string_loop = "Today is Sunday"
print(f'Duyệt chuỗi "{string_loop}" bằng for:')
for char in string_loop:
    # Do hàm print() mặc định tự động xuống dòng, nên các ký tự sẽ được in thành 1 cột dọc thẳng đứng.
    print(char)


print("\n--- 18. GỌT RỬA KHOẢNG TRẮNG DƯ THỪA (HÀM STRIP) ---")
# Đây là hàm CỰC KỲ QUAN TRỌNG trong thực tế (Ví dụ: Người dùng lỡ tay bấm phím Space mấy cái lúc gõ Email đăng nhập).
# Tác dụng: Gọt bỏ TOÀN BỘ khoảng trắng (space, dấu tab, dấu enter...) dư thừa ở HAI ĐẦU (trái và phải) của chuỗi.
# Chú ý: Khoảng trắng nằm ở GIỮA chuỗi sẽ không bị ảnh hưởng.
string_strip = "       Today is Sunday        "

print("Trước khi dùng strip():")
print(f'Chuỗi: "{string_strip}" | Độ dài (len): {len(string_strip)}') # Chiều dài lên tới 28 vì kẹp đống space dư

# Dùng hàm strip() để "tỉa" gọt 2 đầu
string_stripped = string_strip.strip()
print("\nSau khi dùng strip():")
print(f'Chuỗi: "{string_stripped}" | Độ dài (len): {len(string_stripped)}') # Chiều dài rút lại chỉ còn 15


print("\n--- 19. GỌT KHOẢNG TRẮNG MỘT BÊN (HÀM LSTRIP VÀ RSTRIP) ---")
# Đôi khi bạn chỉ muốn gọt khoảng trắng ở 1 bên (trái hoặc phải).
# lstrip() (Left strip): Cắt khoảng trắng bên TRÁI.
# rstrip() (Right strip): Cắt khoảng trắng bên PHẢI.
text_strip_half = "       Viet's house in Hanoi       "
print("Chuỗi gốc               :", f'"{text_strip_half}" | Dài: {len(text_strip_half)}')

# Dùng rstrip() cắt đuôi bên phải
text_rstrip = text_strip_half.rstrip()
print("Sau khi dùng rstrip()   :", f'"{text_rstrip}" | Dài: {len(text_rstrip)}')

# Dùng lstrip() cắt đầu bên trái
text_lstrip = text_strip_half.lstrip()
print("Sau khi dùng lstrip()   :", f'"{text_lstrip}" | Dài: {len(text_lstrip)}')


print("\n--- 20. ĐỊNH DẠNG CHUỖI (HÀM FORMAT) ---")
# Hàm format() là "công cụ thần thánh" để nhét các giá trị biến vào giữa 1 câu chữ.
# Cú pháp: Đặt cặp ngoặc nhọn {} làm chỗ trống, sau đó dùng .format(giá_trị) để lấp vào.
day_value = "Monday"
string_format = "Today is {}".format(day_value)

print("Dùng 1 biến với .format()  :", string_format) # Kết quả: Today is Monday

# Mẹo cực hay: Bạn có thể chèn rất nhiều chỗ trống {} cùng lúc!
name_user = "Viet"
age_user = 25
string_multi_format = "Hi, my name is {} and I am {} years old.".format(name_user, age_user)
print("Dùng nhiều biến cùng lúc   :", string_multi_format)

# Tối thượng: Bạn có thể CHỈ ĐỊNH VỊ TRÍ bằng cách ném con số index vào trong ngoặc {}.
# .format("Vietnam", "Viet", 25) tương ứng với vị trí số 0, 1 và 2.
string_index_format = "{1} is {2} years old. He is from {0}".format("Vietnam", "Viet", 25)
print("Chỉ định vị trí đảo lộn    :", string_index_format)
# Nhìn nhé: Số {1} ăn với chữ "Viet", số {2} ăn với số 25, số {0} ăn với chữ "Vietnam".


print("\n--- 21. TÁCH CHUỖI THÀNH LIST (HÀM SPLIT) ---")
# Hàm split(delimiter) có khả năng băm nhỏ 1 chuỗi thành nhiều khúc.
# Nó dựa vào "kẻ chia cắt" (delimiter) do bạn cung cấp.
# KẾT QUẢ ĐẦU RA LUÔN LÀ MỘT LIST (Danh sách).

# VÍ DỤ 1: Tách chuỗi mỗi khi gặp dấu phẩy ","
string_split_comma = "blue,green,red,yellow"
result_comma = string_split_comma.split(",")
print("Tách dựa vào dấu phẩy  :", result_comma)
# Kết quả: ['blue', 'green', 'red', 'yellow']

# VÍ DỤ 2: Tách tự động
# Nếu bạn để trống không viết gì vào ngoặc split(), Python sẽ tự động dùng "khoảng trắng" để tách chữ.
string_split_space = "Today is a beautiful day"
result_space = string_split_space.split()
print("Tách dựa vào khoảng trắng:", result_space)
# Kết quả: ['Today', 'is', 'a', 'beautiful', 'day']


print("\n--- 22. GỘP LIST THÀNH STRING (HÀM JOIN) ---")
# Hàm join() chính là BẢN CHẤT NGƯỢC LẠI của hàm split().
# split() lấy 1 String băm ra thành 1 List. Còn join() gom 1 List lại thành 1 String.
# Cú pháp hơi ngược một chút: "Kẻ kết nối".join(Danh_sách_cần_gộp)

# VÍ DỤ 1: Gộp các từ bằng dấu phẩy và dấu cách ", "
list_colors = ['blue', 'green', 'red', 'yellow']
string_joined_comma = ", ".join(list_colors)
print('Gộp bằng phẩy ", "    :', string_joined_comma)
# Kết quả: blue, green, red, yellow

# VÍ DỤ 2: Gộp các từ bằng 1 dấu cách " "
list_words = ['Today', 'is', 'a', 'beautiful', 'day']
string_joined_space = " ".join(list_words)
print('Gộp bằng dấu cách " " :', string_joined_space)
# Kết quả: Today is a beautiful day

# VÍ DỤ 3: Gộp dính chặt vào nhau "" (Chuỗi rỗng, không có dấu cách)
list_words2 = ["today", "is", "a", "beautiful", "day"]
string_joined_none = "".join(list_words2)
print('Gộp dính liền rỗng "" :', string_joined_none)
# Kết quả: todayisabeautifulday


# ==========================================
# TỔNG KẾT: CÁC HÀM TÍCH HỢP SẴN VỚI STRING (BUILT-IN FUNCTIONS)
# ==========================================
"""
1. replace(old, new) : Thay thế old_text bằng new_text.
2. lower()           : Viết thường toàn bộ.
3. upper()           : Viết HOA toàn bộ.
4. capitalize()      : Viết Hoa duy nhất ký tự đầu của cả chuỗi.
5. title()           : Viết Hoa ký tự đầu của MỖI TỪ.
6. find(substring)   : Trả về vị trí (index) đầu tiên của chuỗi con, nếu ko thấy thì trả về -1.
7. strip()           : Gọt bỏ khoảng trắng dư thừa ở 2 đầu (trái và phải).
8. split(delimiter)  : Băm String thành 1 List các chuỗi nhỏ dựa vào delimiter.
9. join(iterable)    : Nối các phần tử của 1 List lại thành 1 String.
"""
print("\n--- HOÀN THÀNH TOÀN BỘ KIẾN THỨC VỀ STRING! ---")
