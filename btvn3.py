# Các dữ liệu đầu vào: tên bệnh nhân, mã bệnh nhân, tên khoa hoặc phòng khám
# định dạng đầu ra : hiển thị tên bệnh nhân, hiển thị mã bệnh nhân, hiển thị tên khoa cuối phiếu

# Các bước thực hiện tuần từ
# B1: Đặt tên biến và gán tên biến vào các input
# B2: In ra thông tin vừa nhập



name = input("Nhập Họ tên bệnh nhân: ")
id = input("Nhập Mã bệnh án: ")
department = input("Nhập Khoa/Phòng khám: ")

print("\n--- PHIẾU KHÁM BỆNH ĐIỆN TỬ ---")
print(f"Bệnh nhân: {name} - Mã BA: {id} - Chuyển tới: {department}")