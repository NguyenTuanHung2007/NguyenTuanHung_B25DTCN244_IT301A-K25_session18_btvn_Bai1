"""Chương trình menu dòng lệnh xếp sản phẩm Điện Máy Xanh. Chạy: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def read_choice(prompt, low, high):
    """Đọc một lựa chọn số trong khoảng [low, high]; báo lỗi khi không phải số hoặc ngoài khoảng."""
    text = input(prompt).strip()
    if not text.isdigit() or not low <= int(text) <= high:
        raise ValueError(f"Lựa chọn không hợp lệ, vui lòng nhập số từ {low} đến {high}.")
    return int(text)


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ chọn thuật toán; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    products = make_products()
    names = {"selection": "Selection sort", "bubble": "Bubble sort", "insertion": "Insertion sort"}
    while True:
        show_menu()
        try:
            choice = read_choice("Chọn chức năng (1-4): ", 1, 4)
        except ValueError as error:
            print(error)
            continue
        if choice == 4:
            print("Tạm biệt!")
            break
        if choice == 1:
            # Menu phụ chọn thuật toán
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            try:
                alg = read_choice("Chọn thuật toán (1-3): ", 1, 3)
            except ValueError as error:
                print(error)
                continue
            rows, count = sort_products(products, ALGORITHMS[alg - 1])
            for item in rows:
                print(f"{item[0]} | {item[1]} | {item[2]} nghìn")
            print(f"Số phép so sánh: {count}")
        elif choice == 2:
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price = input("Giá (nghìn đồng): ")
            try:
                added = add_product(products, code, name, price)
                print(f"Đã thêm {added}")
            except ValueError as error:
                print(f"Lỗi: {error}")
        else:  # choice == 3
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for n, sel, bub, ins in bench([500, 1000, 2000]):
                print(f"{n} | {sel:.1f} | {bub:.1f} | {ins:.1f}")


if __name__ == "__main__":
    main()
