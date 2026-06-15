import os


def create_folder():

    folder = "aviation_logs"

    if os.path.exists(folder):

        print(
            "Thư mục đã tồn tại, bỏ qua bước khởi tạo"
        )

        return

    print(
        "[SYSTEM] Thư mục chưa tồn tại. Đang tạo..."
    )

    os.mkdir(folder)

    print(
        "[SYSTEM] Tạo thư mục thành công!"
    )
