from data.flights import flights


from core import (
    display_schedule,
    add_flight
)


from utils import (
    calculate_eta,
    create_folder
)


def main():

    while True:

        print("""
===== HỆ THỐNG ĐIỀU HÀNH BAY RIKKEI AVIATION =====

1. Hiển thị lịch trình
2. Thêm chuyến bay
3. Tính ETA
4. Tạo thư mục log
5. Thoát

==================================================
""")

        try:

            choice = int(
                input(
                    "Nhập lựa chọn:"
                )
            )

        except ValueError:

            print(
                "Vui lòng nhập số từ 1-5"
            )

            continue

        if choice == 1:

            display_schedule(
                flights
            )

        elif choice == 2:

            add_flight(
                flights
            )

        elif choice == 3:

            calculate_eta(
                flights
            )

        elif choice == 4:

            create_folder()

        elif choice == 5:

            print(
                "Cảm ơn kỹ sư đã sử dụng hệ thống!"
            )

            break

        else:

            print(
                "Chức năng không hợp lệ!"
            )


if __name__ == "__main__":

    main()
