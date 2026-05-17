import math

arr = []

while True:
    print("\n================== MENU ===================")
    print("1. Nhập số phần tử cần nhập và giá trị các phần tử")
    print("2. In ra giá trị các phần tử đang quản lý")
    print("3. In ra giá trị các phần tử chẵn và tính tổng")
    print("4. In ra giá trị lớn nhất và nhỏ nhất trong mảng")
    print("5. In ra các phần tử là số nguyên tố trong mảng và tính tổng")
    print("6. Nhập vào một số và thống kê trong mảng có bao nhiêu phần tử đó")
    print("7. Thêm một phần từ vào vị trí chỉ định")
    print("8. Thoát")
    print("============================================")
    
    choice = input("Lựa chọn của bạn: ")
    
    if choice == "1":
        n = int(input("Nhập số lượng phần tử: "))
        if n <= 0:
            print("Số lượng không hợp lệ!")
        else:
            arr = []
            for i in range(n):
                value = int(input(f"Nhập phần tử thứ {i + 1}: "))
                arr.append(value)
            print("Nhập mảng thành công!")
            
    elif choice == "2":
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            print(f"Các phần tử trong mảng: {arr}")
            
    elif choice == "3":
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            evens = [num for num in arr if num % 2 == 0]
            print(f"Các phần tử chẵn: {evens}")
            print(f"Tổng các phần tử chẵn: {sum(evens)}")
            
    elif choice == "4":
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            print(f"Giá trị lớn nhất: {max(arr)}")
            print(f"Giá trị nhỏ nhất: {min(arr)}")
            
    elif choice == "5":
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            primes = []
            for num in arr:
                if num >= 2:
                    is_prime = True
                    for i in range(2, int(math.sqrt(num)) + 1):
                        if num % i == 0:
                            is_prime = False
                            break
                    if is_prime:
                        primes.append(num)
            print(f"Các số nguyên tố trong mảng: {primes}")
            print(f"Tổng các số nguyên tố: {sum(primes)}")
            
    elif choice == "6":
        if len(arr) == 0:
            print("Mảng rỗng!")
        else:
            target = int(input("Nhập số cần thống kê: "))
            count = arr.count(target)
            print(f"Số {target} xuất hiện {count} lần trong mảng.")
            
    elif choice == "7":
        new_value = int(input("Nhập giá trị phần tử muốn thêm: "))
        index = int(input(f"Nhập vị trí muốn thêm (từ 0 đến {len(arr)}): "))
        if 0 <= index <= len(arr):
            arr.insert(index, new_value)
            print("Thêm phần tử thành công!")
        else:
            print("Vị trí không hợp lệ!")
            
    elif choice == "8":
        print("Tạm biệt!")
        break
        
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")