# Phân tích: input -> cho người dùng nhập số chi nhánh rồi xử lý điều kiện trong mỗi chi nhánh có 2 lớp
# sau đó cho nhập số học viên có trong từng lớp đó theo chi nhánh
# output: nếu số lượng < 0 thì cho nhập lại đến khi nào đúng, và nếu >= 20 thì hiển thị thông báo lớp ổn định
#  < 20 lớp cần nhắc nhở và nếu == 0 thì bỏ qua kiểm tra trạng thái
# Đề xuất là dùng vòng lặp lông nhau



branch = int(input("Nhập số lượng chi nhánh: "))

for i in range(1, branch + 1):
    print(f"Chi nhánh {i}")
    for j in range(1,3):
        students = int(input(f"Nhập số học viên đi học của lớp {j}: "))

        while students < 0:
            students = int(input("Số học viên nhập không hợp lệ. Vui lòng nhập lại."))

        if students == 0:
            print("Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái.")
        elif students >= 20:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp học ổn định")
        else:
            print(f"Chi nhánh {i} - Lớp {j}: Lớp cần được nhắc nhở theo dõi")