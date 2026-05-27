# Nhập số lượng phòng học
room_count = int(input("Nhập số lượng phòng học: "))

# Kiểm tra số lượng phòng hợp lệ
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")

else:
    # Duyệt từng phòng học
    for room in range(1, room_count + 1):

        print(f"\n--- Phòng học {room} ---")

        # Nhập số hàng ghế
        row_count = int(input("Nhập số hàng ghế: "))

        # Nhập số ghế mỗi hàng
        seat_count = int(input("Nhập số ghế mỗi hàng: "))

        # Edge Case 2:
        # Kiểm tra dữ liệu không hợp lệ
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        # Edge Case 3:
        # Kiểm tra phòng quá lớn
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        # In sơ đồ phòng học
        print("Sơ đồ chỗ ngồi:")

        for row in range(row_count):

            # In một hàng ghế
            for seat in range(seat_count):
                print("*", end="")

            # Xuống dòng sau mỗi hàng
            print()