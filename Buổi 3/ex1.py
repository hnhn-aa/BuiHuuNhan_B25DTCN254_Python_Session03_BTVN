arr = []
count = 0

for i in range(10):
    value = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(value)

found = False
for num in arr:
    if num >= 10:
        print(num, end=" ")
        count += 1
        found = True

if not found:
    print("Không có số nào lớn hơn 10")
else:
    print(f"\nCó {count} số nguyên lớn hơn hoặc bằng 10")