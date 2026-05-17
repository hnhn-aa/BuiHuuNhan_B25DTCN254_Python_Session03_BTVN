n = int(input("Nhập số lượng phần tử n: "))

if n < 0:
    print("Số lượng phần tử không được nhỏ hơn 0")
elif n == 0:
    print("Không phải dãy số fibonacci")
else:
    arr = []
    for i in range(n):
        value = int(input(f"Nhập phần tử thứ {i + 1}: "))
        arr.append(value)
        
    is_fibonacci = True
    
    if len(arr) == 1:
        if arr[0] != 0 and arr[0] != 1:
            is_fibonacci = False
    elif len(arr) == 2:
        if not ((arr[0] == 0 and arr[1] == 1) or (arr[0] == 1 and arr[1] == 1)):
            is_fibonacci = False
    else:
        if not ((arr[0] == 0 and arr[1] == 1) or (arr[0] == 1 and arr[1] == 1)):
            is_fibonacci = False
        else:
            for i in range(2, len(arr)):
                if arr[i] != arr[i-1] + arr[i-2]:
                    is_fibonacci = False
                    break
                    
    if is_fibonacci:
        print("Là dãy số fibonacci")
    else:
        print("Không phải dãy số fibonacci")