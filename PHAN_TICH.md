# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem quầy | không có | <i>. <mã> \| <tên> \| <số hộp> hộp mỗi thuốc một dòng, rồi Đang lưu <size>/<capacity> ô, đã chép <copies> lần | không có |
| 2. Nhập thuốc | mã (chuỗi), tên (chuỗi), số hộp (chuỗi, đổi sang số nguyên) | Đã thêm mới <mã>: còn <n> hộp. hoặc Đã cộng thêm <mã>: còn <n> hộp. | Lỗi: Mã thuốc phải có dạng LC và 3 chữ số; Lỗi: Số hộp phải là số nguyên dương; Lỗi: Tên thuốc không được để trống |
| 3. Tra cứu | mã (chuỗi) | Vị trí <k>: <tên>, còn <n> hộp (so sánh <c> mã). | Không có thuốc này. |
| 4. Bán thuốc | mã (chuỗi), số hộp (chuỗi, đổi sang số nguyên) | Đã bán <mã>: còn <n> hộp. | Lỗi: Không có thuốc <MÃ>; Lỗi: Số hộp phải là số nguyên dương; Lỗi: Không đủ hàng: còn <n> hộp |
| 5. Thoát | không có | Đã đóng quầy. Chúc sức khỏe! | Lựa chọn khác 1-5: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Tạo quầy mẫu bằng make_shelf().
2. Lặp: in menu, đọc lựa chọn.
3. Chọn 1: duyệt get(i) in từng thuốc, rồi in size/capacity/copies.
4. Chọn 2: đọc mã, tên, số hộp; receive kiểm tra mã, số hộp, rồi tìm mã. Có rồi thì cộng dồn (bỏ qua tên), chưa có thì kiểm tra tên rồi append.
5. Chọn 3: đặt checks = 0, gọi find, in vị trí hoặc báo không có, kèm số lần so sánh.
6. Chọn 4: đọc mã, số hộp; kiểm tra mã tồn tại, số hộp hợp lệ, đủ hàng rồi trừ.
7. Mọi ValueError được bắt và in Lỗi: <thông báo>, quầy giữ nguyên; quay lại bước 2.
8. Chọn 5: in lời chào và thoát vòng lặp.

## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

Tổng số lần chép khi thêm n thuốc: 1 + 2 + 4 + ... + 2^k, với 2^k là lũy thừa 2 lớn nhất nhỏ hơn n. Tổng này bằng 2^(k+1) - 1 < 2n, nên trung bình mỗi lần thêm chép chưa đến 2 phần tử.

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| get(i) | O(1) | truy cập thẳng theo chỉ số |
| append (lần không đầy) | O(1) | chỉ gán vào ô trống tiếp theo |
| append (lần đầy) | O(n) | phải chép n phần tử sang vùng mới |
| append (trung bình nhiều lần) | O(1) khấu hao | tổng chép khi thêm n thuốc < 2n |
| find theo mã | O(n) | duyệt tuần tự, xấu nhất so sánh cả n thuốc |
| receive, sell | O(n) | tốn một lần find, các bước còn lại O(1) |
