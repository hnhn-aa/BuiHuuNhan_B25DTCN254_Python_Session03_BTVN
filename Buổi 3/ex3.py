n = int(input("Nhập số lượng phần tử n: "))

if n < 0:
    print("Số lượng phần tử không hợp lệ")
elif n == 0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        value = float(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(value)
        
    count = 0
    for num in arr:
        if num < 0 and num.is_integer():
            count += 1
            
    print(count)