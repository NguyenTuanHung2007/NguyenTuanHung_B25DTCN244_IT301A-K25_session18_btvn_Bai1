"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import timeit
import re

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code = code.strip()
    if not re.fullmatch(r"DMX\d{3}", code, re.IGNORECASE):
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    try:
        price = int(price_text.strip())
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if not 10 <= price <= 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    # Mã so trùng theo dạng chuẩn (in hoa) để dmx101 và DMX101 là một mã
    upper = code.upper()
    for item in products:
        if item[0] == upper:
            raise ValueError(f"Mã đã có: {upper}")
    products.append([upper, name, price])
    return upper


def less(a, b, counter):
    """So hai sản phẩm theo (giá, mã); đếm một phép so sánh mỗi lần gọi; True nếu a đứng trước b."""
    counter[0] += 1
    if a[2] != b[2]:
        return a[2] < b[2]
    return a[0] < b[0]


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")
    arr = [item[:] for item in products]  # chép để không sửa danh sách gốc
    counter = [0]
    n = len(arr)
    if algorithm == "selection":
        for i in range(n - 1):
            best = i
            for j in range(i + 1, n):
                if not less(arr[j], arr[best], counter):
                    continue
                best = j
            if best != i:
                arr[i], arr[best] = arr[best], arr[i]
    elif algorithm == "bubble":
        for i in range(n - 1):
            swapped = False  # cờ dừng sớm
            for j in range(n - 1 - i):
                if not less(arr[j], arr[j + 1], counter):
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            if not swapped:
                break
    else:  # insertion
        for i in range(1, n):
            key = arr[i][:]
            j = i - 1
            while j >= 0 and less(key, arr[j], counter):
                arr[j + 1] = arr[j]
                j -= 1
            arr[j + 1] = key
    return arr, counter[0]


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rng = random.Random(5)
    rows = []
    for n in sizes:
        # Dựng dữ liệu trước khi bấm giờ; mỗi thuật toán xếp bản chép riêng nên cùng đầu vào
        data = [["DMX%04d" % k, "SP %d" % k, rng.randint(10, 100000)] for k in range(n)]
        row = [n]
        for alg in ALGORITHMS:
            ms = timeit.timeit(lambda: sort_products(data, alg), number=1) * 1000
            row.append(ms)
        rows.append(row)
    return rows
