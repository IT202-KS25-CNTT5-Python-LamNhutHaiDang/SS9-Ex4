order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]


# HIỂN THỊ DANH SÁCH
def display_orders():
    if len(order_list) == 0:
        print("Danh sách đơn hàng hiện đang trống.")
    else:
        print("Danh sách đơn hàng hiện tại:")
        for i, order in enumerate(order_list, start=1):
            print(f"{i}. {order}")


# THỐNG KÊ TRẠNG THÁI
def statistics():
    status_count = {
        "PENDING": 0,
        "DELIVERING": 0,
        "COMPLETED": 0,
        "CANCELLED": 0
    }

    for order in order_list:
        parts = order.split(" - ")
        if len(parts) == 2:
            status = parts[1].strip().upper()
            if status in status_count:
                status_count[status] += 1

    print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
    total = 0

    for key, value in status_count.items():
        print(f"{key}: {value}")
        total += value

    print(f"Tổng số đơn hàng: {total}")


# MENU CHÍNH
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    # CHỨC NĂNG 1
    if choice == "1":
        display_orders()

    # CHỨC NĂNG 2
    elif choice == "2":
        while True:
            print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
            print("1. Thêm đơn hàng mới")
            print("2. Sửa đơn hàng theo vị trí")
            print("3. Xóa đơn hàng theo vị trí")
            print("4. Quay lại menu chính")

            sub_choice = input("Nhập lựa chọn: ").strip()

            # ---- Thêm đơn hàng ----
            if sub_choice == "1":
                code = input("Nhập mã đơn hàng: ").strip().upper()
                status = input("Nhập trạng thái: ").strip().upper()

                order_list.append(f"{code} - {status}")
                print("Thêm đơn hàng thành công!")

            # ---- Sửa đơn hàng ----
            elif sub_choice == "2":
                pos = input("Nhập vị trí cần sửa: ").strip()

                if not pos.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                pos = int(pos) - 1

                if pos < 0 or pos >= len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    code = input("Nhập mã mới: ").strip().upper()
                    status = input("Nhập trạng thái mới: ").strip().upper()
                    order_list[pos] = f"{code} - {status}"
                    print("Cập nhật thành công!")

            # ---- Xóa đơn hàng ----
            elif sub_choice == "3":
                pos = input("Nhập vị trí cần xóa: ").strip()

                if not pos.isdigit():
                    print("Vị trí không hợp lệ!")
                    continue

                pos = int(pos) - 1

                if pos < 0 or pos >= len(order_list):
                    print("Không tồn tại đơn hàng ở vị trí này!")
                else:
                    removed = order_list.pop(pos)
                    print(f"Đã xóa đơn hàng: {removed}")

            # ---- Quay lại ----
            elif sub_choice == "4":
                break

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

    # CHỨC NĂNG 3
    elif choice == "3":
        statistics()

    # CHỨC NĂNG 4
    elif choice == "4":
        print("Thoát chương trình")
        break

    # INPUT SAI MENU
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")