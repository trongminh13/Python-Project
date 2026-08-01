# Vòng lặp

number = 1
while number < 100:
    print(number)
    number = number * 2
    print("số tiếp theo cần check:", number)

print("out rồi", number)


# range(begin, end, step)
range(1, 10, 2)  # 1 3 5 7 9
range(1, 10)  # 1 2 3 4 5 6 7 8 9
range(10)  # 0 1 2 3 4 5 6 7 8 9
range(10, 1, -2)  # 10 8 6 4 2

for i in range(10):
    print(i)

fruits = ["apple", "banana", "orange"]
for a in fruits:
    print(a)
print(len(fruits))

for g in [12, 16, 17, 25, 29]:
    if g % 2 == 1:
        break
    print(g)
print("out của for", g)

for char in "dit con me nha may":
    if char == "a":
        continue
    print(char)
else:
    print("end of loop")

print("vòng lặp lồng nhau")
for i in range(2):
    print(i)
    for j in range(10, 13):
        print(j)
