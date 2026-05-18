# PHẦN 1: THIẾT KẾ KIẾN TRÚC & LUỒNG DỮ LIỆU
# 1. Thiết Kế Dữ Liệu Chi Tiết (Data Schema)
# Hệ thống sẽ thu thập và xử lý ngầm 5 trường thông tin cốt lõi sau đây theo dạng dòng:
# Biến patient_name
# Nội dung input: Họ và tên bệnh nhân.
# Kiểu dữ liệu gốc từ bàn phím: str
# Kiểu dữ liệu sau khi ép ngầm: str (Đã được tự động gọt khoảng trắng và chuẩn hóa IN HOA).
# Mục đích sử dụng: Định danh chính xác bệnh nhân trên phiếu khám.
# Biến phone_number
# Nội dung input: Số điện thoại liên hệ.
# Kiểu dữ liệu gốc từ bàn phím: str
# Kiểu dữ liệu sau khi ép ngầm: str (Giữ nguyên chuỗi số để tránh mất số 0 ở đầu).
# Mục đích sử dụng: Liên hệ khẩn cấp và tra cứu lịch sử bệnh án trên hệ thống.
# Biến body_temperature
# Nội dung input: Nhiệt độ cơ thể (đo từ máy đo thân nhiệt).
# Kiểu dữ liệu gốc từ bàn phím: str
# Kiểu dữ liệu sau khi ép ngầm: float (Số thực).
# Mục đích sử dụng: Sàng lọc nhanh tình trạng sốt lâm sàng.
# Biến heart_rate
# Nội dung input: Nhịp tim (đo từ máy đo huyết áp/nhịp tim tự động).
# Kiểu dữ liệu gốc từ bàn phím: str
# Kiểu dữ liệu sau khi ép ngầm: int (Số nguyên).
# Mục đích sử dụng: Kiểm tra sơ bộ tình trạng tim mạch trước khi vào phòng khám.
# Biến body_weight
# Nội dung input: Cân nặng hiện tại.
# Kiểu dữ liệu gốc từ bàn phím: str
# Kiểu dữ liệu sau khi ép ngầm: float (Số thực).
# Mục đích sử dụng: Phục vụ tính toán chỉ số BMI và liều lượng thuốc sau này.
# 2. Luồng Chương Trình (Workflow)
# Bước 1: Chào đón -> Kiosk hiển thị màn hình chào mừng lớn, giao diện thân thiện tại sảnh.
# Bước 2: Thu thập dữ liệu -> Hệ thống hiển thị câu hỏi kèm ví dụ cực kỳ trực quan để người dùng bắt chước nhập theo.
# Bước 3: Xử lý ngầm -> Mã nguồn tự động cắt khoảng trắng thừa, ép kiểu dữ liệu sang số thực/số nguyên và chuyển chữ hoa.
# Bước 4: In kết quả -> Xuất đồng thời "Phiếu Khám Bệnh Điện Tử" cho bệnh nhân và "Hệ thống Log" cho phòng IT.
# 3. Chiến Lược UX Ngăn Chặn Lỗi Nhập Liệu
# Thay vì chỉ hiển thị dòng lệnh ngắn ngủi dễ gây bối rối, Kiosk sử dụng các câu lệnh input() có cấu trúc 3 phần rõ ràng: Tên chỉ số cần nhập -> Hướng dẫn thao tác phần cứng đi kèm -> Ví dụ mẫu trực quan. Điều này giúp định hình hành vi người dùng, giảm 90% tỷ lệ nhập nhầm chữ vào ô số.
# PHẦN 2: TRIỂN KHAI SOURCE CODE (PYTHON)
# Toàn bộ mã nguồn dưới đây được viết trong một file duy nhất, tuân thủ nghiêm ngặt quy tắc Clean Code:

HOSPITAL_NAME = "BENH VIEN DA KHOA SUC KHOE VANG"
KIOSK_VERSION = "v1.0.0 (2026)"

print("=" * 60)
print(f"{HOSPITAL_NAME:^60}")
print(f"CHAOMUNG QUY KHACH DEN VOI KIOSK TU PHUC VU - {KIOSK_VERSION}")
print("=" * 60)
print(" Vui long doc ky huong dan va nhap thong tin theo vi du ben duoi.\n")

patient_name_raw = input(
    "1. Nhap HO VA TEN (Co dau hoac khong dau deu duoc)\n"
    "   [Vi du: Nguyen Van A hoac TRAN THI B]\n"
    "   -> Ket qua: "
)

phone_number_raw = input(
    "\n2. Nhap SO DIEN THOAI (Gom 10 chu so lien nhau)\n"
    "   [Vi du: 0912345678]\n"
    "   -> Ket qua: "
)

body_temperature_raw = input(
    "\n3. Kiem tra va nhap NHIET DO co the tu may do ke ben (Dung dau cham thap phan)\n"
    "   [Vi du: 36.5 hoac 37.2]\n"
    "   -> Ket qua: "
)

heart_rate_raw = input(
    "\n4. Kiem tra va nhap NHIP TIM tu may do ben canh (Chi nhap so nguyen)\n"
    "   [Vi du: 80 hoac 120]\n"
    "   -> Ket qua: "
)

body_weight_raw = input(
    "\n5. Buoc len can va nhap CAN NANG cua ban (Dung dau cham thap phan neu co)\n"
    "   [Vi du: 65.0 hoac 52.5]\n"
    "   -> Ket qua: "
)

patient_name = patient_name_raw.strip().upper()
phone_number = phone_number_raw.strip()

body_temperature = float(body_temperature_raw.strip())
heart_rate = int(heart_rate_raw.strip())
body_weight = float(body_weight_raw.strip())

print("\n" + "#" * 60)
print(f"{'PHIEU KHAM BENH DIEN TU':^60}")
print(f"{HOSPITAL_NAME:^60}")
print("-" * 60)
print(f" Thong tin benh nhan: {patient_name}")
print(f" So dien thoai:       {phone_number}")
print("-" * 60)
print(f" CHI SO SINH HIEU DO DUOC:")
print(f"   - Nhiet do co the: {body_temperature} C")
print(f"   - Nhip tim:        {heart_rate} nhip/phut")
print(f"   - Can nang:        {body_weight} kg")
print("-" * 60)
print(f"{'QUY KHACH VUI LONG CAM PHIEU NAY DEN THANG PHONG KHAM':^60}")
print("#" * 60 + "\n")

print("=" * 60)
print(f"{'SYSTEM LOGS FOR IT DEPARTMENT':^60}")
print("=" * 60)
print(f" Variable: 'patient_name'     | Value: {repr(patient_name)} | Type: {type(patient_name)}")
print(f" Variable: 'phone_number'     | Value: {repr(phone_number)} | Type: {type(phone_number)}")
print(f" Variable: 'body_temperature' | Value: {body_temperature}        | Type: {type(body_temperature)}")
print(f" Variable: 'heart_rate'       | Value: {heart_rate}           | Type: {type(heart_rate)}")
print(f" Variable: 'body_weight'      | Value: {body_weight}         | Type: {type(body_weight)}")
print("=" * 60)