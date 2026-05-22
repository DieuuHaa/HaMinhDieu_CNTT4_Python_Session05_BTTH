employees_number = int(input("Nhập số lượng nhân viên: "))

for i in range(employees_number):
    full_name = input("Nhập tên nhân viên: ")
    work_day = int(input("Nhập số ngày làm: "))

    if work_day < 0 or work_day > 22:
        print("Dữ liệu không hợp lệ")
        continue

    if work_day == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print(full_name + ": ", end="") 
    for j in range(work_day):
        print("*", end="")
    print()

    if work_day >= 18:
        print("Làm việc chăm chỉ")

    elif work_day < 10:
        print("Làm việc ít")

    else:
        print("Làm việc bình thường")