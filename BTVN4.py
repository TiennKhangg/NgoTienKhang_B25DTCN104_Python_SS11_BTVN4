product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("""
        ===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====
        1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho
        2. Bán sản phẩm cho khách hàng
        3. Nhập thêm hàng vào kho
        4. Xem báo cáo doanh thu
        5. Thoát chương trình
    """)
    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        continue

    choice = int(choice)

    match choice:
        case 1:
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for i, p in enumerate(product_list, start=1):
                    if p["quantity"] == 0:
                        status = "Hết hàng"
                    elif p["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    print(f"{i}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | "
                          f"Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

        case 2:
            search = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            try:
                qty = int(input("Nhập số lượng khách mua: "))
            except ValueError:
                print("Số lượng mua không hợp lệ")
                continue
            if qty <= 0:
                print("Số lượng mua không hợp lệ")
                continue
            for p in product_list:
                if p["product_id"] == search:
                    if qty > p["quantity"]:
                        print("Số lượng trong kho không đủ để bán")
                        break
                    total = p["price"] * qty
                    p["quantity"] -= qty
                    p["sold"] += qty
                    print(f"Tổng tiền khách cần thanh toán: {total:,}đ")
                    break
            else:
                print("Không tìm thấy sản phẩm cần bán")

        case 3:
            search = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            try:
                qty = int(input("Nhập số lượng nhập thêm: "))
            except ValueError:
                print("Số lượng nhập kho không hợp lệ")
                continue
            if qty <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue
            for p in product_list:
                if p["product_id"] == search:
                    p["quantity"] += qty
                    print("Đã nhập thêm hàng vào kho.")
                    break
            else:
                print("Không tìm thấy sản phẩm cần nhập kho")

        case 4:
            if not any(p["sold"] > 0 for p in product_list):
                print("Chưa có doanh thu phát sinh.")
            else:
                print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
                total_revenue = 0
                best_seller = None
                for i, p in enumerate(product_list, start=1):
                    revenue = p["price"] * p["sold"]
                    total_revenue += revenue
                    if best_seller is None or p["sold"] > best_seller["sold"]:
                        best_seller = p
                    print(f"{i}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue:,}đ")
                print(f"Tổng doanh thu: {total_revenue:,}đ")
                print(f"Sản phẩm bán chạy nhất: {best_seller['product_name']}")

        case 5:
            print("Thoát chương trình.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")