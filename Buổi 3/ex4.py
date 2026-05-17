n = int(input("Nhập số lượng phần tử n: "))

if n <= 0:
    print("Không có ký tự số")
else:
    arr = []
    for i in range(n):
        char = input(f"Nhập ký tự thứ {i + 1}: ")
        arr.append(char)
        
    digits = []
    for char in arr:
        if char.isdigit():
            digits.append(char)
            
    if len(digits) == 0:
        print("Không có ký tự số")
    else:
        print(" ".join(digits))