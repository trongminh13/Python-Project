from math import pow,sqrt,log,log2,log10, exp, degrees, radians
from math import e,pi, tau, inf, nan
from random import randint, random, choice, shuffle
#hàm thư viện
if __name__ == '__main__':
    result = pow(4,3)
    print(result)

#hàm người dùng định nghĩa
def calculate_power(a,n):
    return a ** n

if __name__ == '__main__':
    result = calculate_power(4,3)
    print(result)

#---------------
def calculate_sum_of_squares(n):
    result = 0
    for i in range(n + 1):
        result += i**2
    return result


if __name__ == "__main__":
    result = calculate_sum_of_squares(3)
    print(result)
    result = calculate_sum_of_squares(8)
    print(result)

# def function_name([parameters])
#     statements
#     [return value]

def hello():
    print("hello");

def sum_function(a,b):
    return a + b

# 3 kiểu đối số
# đối số vị trí ( Positional Arguments )

def func(name, job):
    print(name, "is a", job)
func("Bob", "developer")


# đối số từ khóa ( Keyword Arguments )
def func(name, job):
    print(name, "is a ", job)
func(name="Bob", job="developer")

func(job="developer", name ="Bob")

# đối số vị trí và đối số từ khóa (đối số vị trí rồi đến đối số từ khóa)

def func(name, job, location):
    print( name, "is a", job, "in" , location)

func("Bob", location="London", job = "developer")

# đối số mặc định ( Default Arguments )

def func(name, job="deveploper"):
    print(name, "is a", job)

func("Bob", "manager")

func("Bob")

def get_sum(a,b):
    a=4
    b=5
    """
    sum up 2 number and return the result

    """
    return a + b

def builtin_funtions(today,a,b):
    print("today")
    print("len('today'):", len("today"))
    print("len([1,3,5,6]):", len([1,3,5,6]))
    print("range(5):", range(5))
    print("str('5,5'):", str("5,5"))
    print('int(float("5.5")):', int(float("5.5"))) 
    print('type("Python"):', type("Python"))


def builtin_funtions_2():
    print("min:", min([1,2,3,6,4]))
    print("max:", max([4,2,6,6]))
    print("sorted:", sorted([3,4,6]))
    print("sorted reverse:", sorted([5,3,4],reverse=True))
    name = input("Enter your name:")
    print("Bạn vừa nhập tên là:", name)
    print("sum:", sum([1,6,3,7]))
    print("abs:", abs(-4))
    print("round:", round(3.14159,2))

def Hang_so_math():
    print("trả về căn bậc 2: ",sqrt(16))
    print("trả về lũy thừa của 1 số: ",pow(4,3))
    print("trả về loga cơ số tự nhiên ( loga nepe ) của 1 số: ",log(3))
    print("trả về loga cơ số 2 của 1 số: ",log2(8))
    print("trả về loga cơ số 10 của 1 số: ",log10(1000))
    print("trả về giá trị mũ với cơ số tự nhiên của 1 số: ",exp(2))

def test_random():
    print("trả về 1 số tự nhiên ngẫu nhiên nằm ở giữa 2 số(bao gồm cả đầu",randint(3,9))
    print("trả về số thực ngẫu nhiên nằm giữa 0.0 và 1.0",random())
    letters = ["a","b","c"]
    print("trả về 1 phần tử ngẫu nhiên từ danh sách", letters, choice(letters))
    shuffle(letters)
    print("trộn ngẫu nhiên 1 danh sách",letters)
# ==========================================
# GỌI CÁC HÀM CHƯA ĐƯỢC CHẠY (Thêm vào để test)
# ==========================================
def into_pass():
    pass # chưa biết code gì thì để pass

print("\n--- Gọi hàm hello() ---")
hello()

print("\n--- Gọi hàm sum_function(5, 10) ---")
print(sum_function(5, 10))

print("\n--- Gọi hàm get_sum(10, 20) ---")
# Lưu ý: Kết quả luôn ra 9 vì trong hàm get_sum bạn đã fix cứng a=4, b=5
print(get_sum(10, 20))

print("\n--- Gọi hàm builtin_funtions() ---")
# Gọi thử hàm builtin_funtions
# Chú ý: Hàm này đang có một lỗi ở dòng int("5.5"), cần sửa thành int(float("5.5")) 
# tạm thời mình dùng khối try-except để chương trình không dừng đột ngột.
try:
    builtin_funtions("thứ 2", 1, 2)
    builtin_funtions_2()
    Hang_so_math()
    test_random()
except ValueError as e:
    print("Lỗi khi chạy builtin_funtions:", e)


"""
----------------------------------------
4 kiểu cấu trúc dữ liệu cơ bản trong python

List []
Dictionary
Tuple
Set

"""
data = []
data = [2,0,3,1,-4,2]
data = [-2,5.0,"Monday",[1,-2,3]]
data = [5]*6 #(=[5,5,5,5,5,5])
data = list("abc") #(=["a","b","c"])
data = [[1,-2,3],[2,-1],["a",-1.5,2,"b"]]

data2 = ['red','blue','gray']

print(data2[1])

data2[2] = 'dit me'
print(data2)

data3= ['a','b', ['cc','dd',['eee','fff']],'g','h']
print(data3[2][2])
print(data3[2][2][0])

#7 Duyệt qua các phần tử
data20 = ["red","green","blue"]
for color in data20:
    print(color)

# Cập nhật trực tiếp phần tử trong list thông qua chỉ số (index)
data21 = ["red", "green", "blue"]
for i in range(len(data21)):
    data21[i] += " color"
print("Sau khi cập nhật bằng index:", data21)

# ==========================================
# CÁC THAO TÁC CƠ BẢN KHÁC VỚI LIST (Theo yêu cầu)
# ==========================================

# 8. del list_name[start:stop] - Xóa một khoảng các phần tử trong list (Slicing delete)
data17 = [10, 20, 30, 40, 50, 60]
del data17[1:4] # Xóa từ vị trí 1 đến trước vị trí 4 (tức là xóa 20, 30, 40)
print("\nSau khi xóa bằng del data17[1:4]:", data17)

# 9. len(list_name) - Lấy số lượng phần tử (độ dài) của list
data18 = ["Táo", "Cam", "Chuối", "Nho", "Dưa hấu"]
print("Tổng số lượng trái cây trong list data18 là:", len(data18))

# 10. Kiểm tra một phần tử có nằm trong list hay không (toán tử in)
data19 = ["admin", "user", "guest"]
if "admin" in data19:
    print("Tài khoản 'admin' CÓ TỒN TẠI trong hệ thống!")
else:
    print("Không tìm thấy tài khoản admin.")

# cắt list
data4 = ["red","green","blue","yellow","black"]
print(data4[1:4])

# Thêm đoạn code cắt list (Slicing) từ trong ảnh:
data_img = [2, 4, 8, 16, 32, 64, 128, 256, 512]

print(data_img)               # [2, 4, 8, 16, 32, 64, 128, 256, 512]
print(data_img[0:3])          # [2, 4, 8]
print(data_img[4:7])          # [32, 64, 128]
print(data_img[-6:-2])        # [16, 32, 64, 128]
print(data_img[:3])           # [2, 4, 8]
print(data_img[4:])           # [32, 64, 128, 256, 512]
print(data_img[:])            # [2, 4, 8, 16, 32, 64, 128, 256, 512]
print(data_img[-50:4])        # [2, 4, 8, 16] (Python sẽ tự động cắt phần dư thừa mà không báo lỗi)
print(data_img[3:100])        # [16, 32, 64, 128, 256, 512]
print(data_img[2:-2:2])       # [8, 32, 128] (Cắt từ vị trí 2 đến áp chót, bước nhảy là 2)
print(data_img[::2])          # [2, 8, 32, 128, 512] (Lấy các phần tử ở vị trí chẵn)
print(data_img[::-1])         # [512, 256, 128, 64, 32, 16, 8, 4, 2] (Đảo ngược list)

#hàm này ít dùng
data6= [1,4,8]
data6.insert(2,10) #inplate function
print(data6)
#hàm này với dùng nhiều
dataa = [2,4,6]
dataa.append(10)
print(dataa)

data7= [4,3,6]
data7.extend([10,20])
print(data7)

data8= [2,4,5]
data8 = data8 + [20,50]
print(data8)
data8 += [100,300]
print(data8)

data9 = [3,6,7]
removed_item = data9.pop(1)
print(data9)
print(removed_item)

data95 = [2,4,5]
del data95[2]
print(data95)

# ==========================================
# CÁC HÀM CÒN THIẾU THEO ẢNH
# ==========================================

# 1. remove() - Xóa phần tử theo giá trị (chỉ xóa phần tử đầu tiên tìm thấy)
data10 = [10, 20, 30, 20, 40]
data10.remove(20)
print("\nSau khi remove(20):", data10)

# 2. clear() - Xóa sạch tất cả phần tử trong list
data11 = [1, 2, 3]
data11.clear()
print("Sau khi clear():", data11)

# 3. index() - Tìm vị trí (index) của phần tử có giá trị cụ thể
data12 = [10, 20, 30, 40]
print("Vị trí của số 30 là:", data12.index(30))

# 4. reverse() - Đảo ngược danh sách (thay đổi trực tiếp list gốc)
data13 = [1, 2, 3, 4]
data13.reverse()
print("Sau khi reverse():", data13)

# 5. sort() / sorted() - Sắp xếp danh sách
data14 = [4, 1, 9, 3]
data14.sort() # sort() sắp xếp và thay đổi trực tiếp list gốc
print("Sau khi sort():", data14)

data15 = [4, 1, 9, 3]
new_data = sorted(data15) # sorted() tạo ra list mới đã sắp xếp, không đổi list gốc
print("Dùng sorted() tạo list mới:", new_data)
print("List data15 cũ không bị đổi:", data15)

# 6. count() - Đếm số lần xuất hiện của một phần tử
data16 = [2, 4, 2, 6, 2, 8]
print("Số lần số 2 xuất hiện:", data16.count(2))
