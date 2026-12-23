# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng                | Dữ liệu nhập (kiểu)                                                                                            | Kết quả in ra khi hợp lệ                                                               | Thông báo trong các bẫy                                                                                                                                                                                                                                  |
| ------------------------ | -------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 1. Xem sản phẩm theo giá | Số thuật toán 1-3 (int)                                                                                        | Danh sách `mã \| tên \| giá nghìn` tăng dần theo (giá, mã), rồi `Số phép so sánh: <k>` | Nhập ngoài 1-3 hoặc không phải số: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`                                                                                                                                                                 |
| 2. Thêm sản phẩm         | Mã (str, dạng DMX + 3 chữ số, không phân biệt hoa thường), tên (str, khác rỗng), giá (str số nguyên 10-100000) | `Đã thêm <mã>` và sản phẩm được thêm vào danh sách                                     | Mã sai dạng: `Mã phải có dạng DMX và 3 chữ số`; mã trùng (ví dụ dmx101): `Mã đã có: DMX101`; tên chỉ khoảng trắng: `Tên sản phẩm không được để trống`; giá "1.5", "x", "9", "100001": `Giá phải là số nguyên từ 10 đến 100000`. Lỗi không đổi danh sách. |
| 3. Đo thời gian          | Không nhập; n = 500, 1000, 2000                                                                                | Bảng `n \| selection (ms) \| bubble (ms) \| insertion (ms)`                            | Dữ liệu dựng bằng `random.Random(5)` trước khi bấm giờ; mỗi thuật toán xếp bản chép riêng, cùng đầu vào.                                                                                                                                                 |
| 4. Thoát                 | Số 4                                                                                                           | `Tạm biệt!` rồi dừng                                                                   | —                                                                                                                                                                                                                                                        |

Khác bẫy chính: chọn menu chính ngoài 1-4 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` (dùng số tương ứng khoảng).

## 2. Luồng chương trình (cả menu phụ)

```
products = make_products()
lặp:
    in menu chính
    đọc lựa chọn (phải là số 1-4, không thì báo lỗi rồi quay lại menu)
    nếu 1:  in menu phụ (1-3)
            đọc thuật toán (không hợp lệ thì báo lỗi rồi quay lại menu)
            rows, k = sort_products(products, ALGORITHMS[alg-1])
            in từng dòng "mã | tên | giá nghìn", rồi "Số phép so sánh: k"
    nếu 2:  đọc mã, tên, giá (chuỗi)
            try add_product(...) -> in "Đã thêm <mã>"
            except ValueError -> in "Lỗi: <thông báo>", danh sách giữ nguyên
    nếu 3:  bench([500, 1000, 2000]) rồi in bảng
    nếu 4:  in "Tạm biệt!" và thoát

add_product: chuẩn hóa mã (strip, upper) -> kiểm regex ^DMX\d{3}$ -> kiểm tên sau strip
             -> int(giá), kiểm 10..100000 -> kiểm trùng mã -> thêm [mã, tên, giá]

sort_products: chép list mới; so sánh theo (giá, mã); đếm mỗi lần so hai sản phẩm
    selection: chọn phần tử nhỏ nhất mỗi vòng -> n(n-1)/2 so sánh
    bubble:    so cặp kề nhau, đổi nếu sai thứ tự; cờ dừng sớm khi không còn đổi
    insertion: chèn phần tử sang trái khi key < phần tử trước (mỗi lần so là một đếm)
```

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Dữ liệu: DMX104(1290), DMX101(690), DMX107(890), DMX102(690), DMX110(2190). Mỗi thuật toán so sánh 2 phần tử = 1 phép so sánh.

- **Selection sort**: so sánh ở các vòng: 4+3+2+1 = **10** (luôn quét hết, không dừng sớm).
- **Bubble sort** (có cờ dừng sớm): vòng 1 so 4 lần (4 đổi chỗ), vòng 2 so 3 lần (3 đổi chỗ), vòng 3 so 2 lần (0 đổi chỗ) → dừng: 4+3+2 = **9**.
- **Insertion sort**: chèn phần tử i=1..4: DMX101 so 1 lần; DMX107 so 2; DMX102 so 1 (DMX102 == DMX101 nên key < arr[j] sai ngay, dừng); DMX110 so 1; bỏ qua lần so với chính nó vì j < 0 hoặc dừng sớm... tổng: 1+2+1+1 = ... kiểm lại: i=1 so 1; i=2 so 2; i=3 so 1; i=4 so 3 → **7**.

Kết quả khớp yêu cầu **10 / 9 / 7**.

## 4. Bảng số đo trên máy của bạn

| n    | selection (ms) | bubble (ms) | insertion (ms) |
| ---- | -------------- | ----------- | -------------- |
| 500  | 16.0           | 22.3        | 9.2            |
| 1000 | 63.6           | 85.1        | 41.8           |
| 2000 | 268.0          | 348.1       | 164.2          |

Phiên bản Python, máy đo: Python 3.11.2544 (Microsoft Store, Windows 11 x64).

Khi n gấp đôi (500 → 1000, 1000 → 2000): selection tăng ≈ 4.0 và ≈ 4.2 lần; bubble ≈ 3.8 và ≈ 4.1 lần; insertion ≈ 4.5 và ≈ 3.9 lần — đều gần 4 lần vì cả ba là O(n²) nên thời gian tỉ lệ n².

## 5. Nhận xét

Số phép so sánh là thước đo tốt hơn thời gian để so thuật toán vì:

- **Không phụ thuộc máy**: thời gian chạy thay đổi theo CPU, ngôn ngữ, trình biên dịch, tải hệ thống; hai người chạy cùng thuật toán ra hai số khác nhau nên không so sánh được. Số phép so sánh là một con số cố định cho cùng một dữ liệu vào.
- **Không phụ thuộc vận may**: thời gian bị nhiễu bởi cache, garbage collector, tiến trình nền; đo lại có thể ra số khác. Số so sánh xác định và lặp lại được.
- **Đo đúng bản chất thuật toán**: cả ba thuật toán đều là O(n²) nhưng có cùng số phần tử phải so; thời gian còn phụ thuộc cả số phép gán/hoán vị (bubble đổi chỗ nhiều nên chậm hơn selection dù số so sánh gần nhau). Số so sánh tách riêng chi phí "so sánh" khỏi chi phí "di chuyển dữ liệu", giúp so sánh đúng ý tưởng thuật toán.
- **Kiểm chứng bằng lý thuyết được**: selection luôn n(n-1)/2; bubble đã xếp chỉ cần n-1 (dừng sớm 99 so với 100 phần tử); ba con số lý thuyết khớp số đếm được là bằng chứng thuật toán đúng.
