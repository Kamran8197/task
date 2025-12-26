# Nümunə siyahı
list = [3, 7, 2, 7, 9, 4, 2, "alma", "armud", 10]

# 1
print("1) Uzunluq:", len(list))

# 2.
list2 = list.copy()
list2.pop()
print("2) Son element silindikdən sonra:", list2)

# 3
numbers = [x for x in list if isinstance(x, int)]
print("3) Ən böyük ədəd:", max(numbers))

# 4
odd_numbers = [x for x in numbers if x % 2 == 1]
print("4) Tək ədədlər:", odd_numbers)

# 5.
a = int(input("5) Ədəd daxil et: "))
if a in numbers:
    print("var")
else:
    print("yoxdur")

# 6
total = sum(numbers)
average = total / len(numbers)
print("6) Cəm:", total, "Orta:", average)

# 7
unique_list = list(set(list))
print("7) Təkrarsız siyahı:", unique_list)

# 8
sorted_desc = sorted(numbers, reverse=True)
print("8) Böyükdən kiçiyə:", sorted_desc)
