n = int(input("Nhập số lượng phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được âm")
elif n == 0:
    print("Mảng không có phần tử")
else:
    arr = []
    for i in range(n):
        char = input(f"Nhập phần tử thứ {i + 1}: ")
        arr.append(char)
        
    total_sum = 0
    has_digit = False
    
    for item in arr:
        try:
            total_sum += int(item)
            has_digit = True
        except ValueError:
            continue
            
    if has_digit:
        print(total_sum)
    else:
        print("Không có phần tử nào là số")