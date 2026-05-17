arr = []

for i in range(10):
    value = int(input(f"Nhập phần tử thứ {i + 1}: "))
    arr.append(value)

if len(arr) == 0:
    print("Không có số lớn nhất")
else:
    max_value = arr[0]
    max_index = 0
    
    for i in range(1, len(arr)):
        if arr[i] > max_value:
            max_value = arr[i]
            max_index = i
            
    print(f"Số lớn nhất: {max_value}")
    print(f"Vị trí: {max_index}")