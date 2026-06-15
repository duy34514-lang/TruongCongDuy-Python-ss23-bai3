import math


def display_schedule(flight_list):

    if not flight_list:

        print(
            "Chưa có dữ liệu chuyến bay."
        )

        return

    print(
        "----- DANH SÁCH CHUYẾN BAY & HẬU CẦN -----"
    )

    for index, flight in enumerate(
        flight_list, 1
    ):

        water_box = math.ceil(
            flight["passengers"] / 10
        )

        print(
            f"{index}. Mã: {flight['flight_id']} | "
            f"Khởi hành: {flight['depart_time']} | "
            f"Số khách: {flight['passengers']} | "
            f"Dự phòng: {water_box} thùng nước."
        )
