n = int(input("Nhập số lượng phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Mảng không có phần tử nào")
else:
    arr = []
    for i in range(n):
        value = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(value)
        
    unique_arr = list(set(arr))
    
    if len(unique_arr) < 2:
        print("Không có số lớn thứ 2")
    else:
        unique_arr.sort(reverse=True)
        print(unique_arr[1])