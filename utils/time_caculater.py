from datetime import datetime, timedelta


def calculate_eta(flights):
    print(
        "----- TÍNH TOÁN THỜI GIAN HẠ CÁNH (ETA) -----"
    )

    flight_id = input("Nhập mã chuyến bay cần tính: ").strip().upper()

    for flight in flights:

        if flight["flight_id"] == flight_id:

            departure_time = datetime.strptime(flight["depart_time"],"%Y-%m-%d %H:%M:%S")

            eta_time = departure_time + timedelta(minutes=flight["duration_min"])

            print(
                f"-> Chuyến bay {flight_id} "
                f"cất cánh lúc: {flight['depart_time']}"
            )

            print(
                f"-> Thời gian hạ cánh dự kiến (ETA): "
                f"{eta_time}"
            )

            return

    print("Không tìm thấy chuyến bay.")