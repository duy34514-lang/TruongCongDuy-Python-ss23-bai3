from datetime import datetime, timedelta


def calculate_eta(flight_list):

    flight_id = input(
        "Nhập mã chuyến bay cần tính:"
    )

    flight_id = flight_id.strip().upper()

    for flight in flight_list:

        if flight["flight_id"] == flight_id:

            start = datetime.strptime(

                flight["depart_time"],

                "%Y-%m-%d %H:%M:%S"

            )

            eta = start + timedelta(

                minutes=flight["duration_min"]

            )

            print(
                "-> Chuyến bay",
                flight_id,
                "cất cánh lúc:",
                start
            )

            print(
                "-> ETA:",
                eta
            )

            return

    print(
        "Không tìm thấy chuyến bay!"
    )
