from core.show_flights import show_flights
from core.add_new_flight import add_new_flight

from utils.time_caculater import calculate_eta
from utils.file_helper import create_log_folder

def main():
    flights = [
    {"flight_id": "RA001", "passengers": 154, "depart_time": "2026-06-15 08:00:00", "duration_min": 120}, # Hà Nội - TP.HCM
    {"flight_id": "RA002", "passengers": 85,  "depart_time": "2026-06-15 13:30:00", "duration_min": 45}   # Hà Nội - Vinh
]
    while True:

        print("\n===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====")
        print("1. Hiển thị lịch trình và Thống kê hậu cần")
        print("2. Tiếp nhận chuyến bay mới")
        print("3. Tính thời gian hạ cánh dự kiến (ETA)")
        print("4. Khởi tạo thư mục lưu trữ log hệ thống")
        print("5. Thoát chương trình")
        print("==================================================")

        choice = input("Nhập vào lựa chọn của bạn: ")

        match choice:
            case "1":
                show_flights(flights)
            case "2":
                add_new_flight(flights)
            case "3":
                calculate_eta(flights)
            case "4":
                create_log_folder()
            case "5":
                print("Thoát")
                break
            case _:
                print("Nhập vào sai lựa chọn, vui lòng nhập lại")

if __name__ == "__main__":
    main()
