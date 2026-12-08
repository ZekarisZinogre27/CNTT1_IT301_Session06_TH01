"""Nghiệp vụ quầy thuốc Long Châu: danh sách thuốc trên quầy lưu bằng mảng động tự cài.

Mỗi phần tử là một list [mã thuốc, tên thuốc, số hộp]. Lớp DrugArray dùng _data = [None] * capacity như vùng lưu trữ
có số ô cố định: chỉ đọc, gán theo chỉ số; đầy thì tạo vùng gấp đôi và chép sang (đếm vào copies).
"""


class DrugArray:
    """Mảng động chứa thuốc trên quầy: capacity ban đầu 1, gấp đôi khi đầy, không thu gọn."""

    def __init__(self):
        self._capacity = 1
        self._size = 0
        self._data = [None] * self._capacity
        self.copies = 0                          # số phần tử đã chép khi đổi vùng lưu trữ
        self.checks = 0                          # số lần so sánh mã khi tìm

    def size(self):
        """Có sẵn. Số thuốc đang lưu."""
        return self._size

    def capacity(self):
        """Có sẵn. Số ô của vùng lưu trữ hiện tại."""
        return self._capacity

    def get(self, i):
        """Có sẵn. Phần tử tại chỉ số i (0 đến size() - 1); sai báo IndexError("Chỉ số ngoài phạm vi phần tử")."""
        if type(i) is not int or not 0 <= i < self._size:
            raise IndexError("Chỉ số ngoài phạm vi phần tử")
        return self._data[i]

    def append(self, item):
        """Thêm item vào cuối; đầy thì gấp đôi số ô (dùng hàm phụ đổi vùng lưu trữ, đếm copies). Không dùng list.append trên _data."""
        if self._size == self._capacity:
            new_data = [None] * (self._capacity * 2)
            for i in range(self._size):
                new_data[i] = self._data[i]
                self.copies += 1
            self._data = new_data
            self._capacity *= 2
        self._data[self._size] = item
        self._size += 1

    def find(self, code):
        """Chỉ số đầu tiên của thuốc có mã code (không phân biệt hoa thường) hoặc None; mỗi lần so sánh mã tăng checks 1."""
        code = str(code).strip().upper()
        for i in range(self._size):
            self.checks += 1
            if self._data[i][0].upper() == code:
                return i
        return None

    def items(self):
        """List các thuốc theo thứ tự (chỉ lấy size phần tử đầu, không lấy ô trống)."""
        return [self._data[i] for i in range(self._size)]


SAMPLE = [["LC101", "Panadol Extra", 24], ["LC102", "Berberin", 15], ["LC103", "Vitamin C 500mg", 40]]


def make_shelf():
    """Có sẵn. DrugArray chứa 3 thuốc mẫu (đã đặt lại copies, checks về 0)."""
    shelf = DrugArray()
    for row in SAMPLE:
        shelf.append(row[:])
    shelf.copies = shelf.checks = 0
    return shelf


def receive(shelf, code, name, qty_text):
    """Nhập thuốc: mã đã có thì cộng số hộp (bỏ qua tên), mã mới thì thêm vào cuối. Trả về ("cộng", thuốc) hoặc ("thêm", thuốc).
    Lỗi (quầy giữ nguyên): "Mã thuốc phải có dạng LC và 3 chữ số", "Số hộp phải là số nguyên dương", "Tên thuốc không được để trống"."""
    code = str(code).strip().upper()
    if not (len(code) == 5 and code.startswith("LC") and all(c in "0123456789" for c in code[2:])):
        raise ValueError("Mã thuốc phải có dạng LC và 3 chữ số")
    text = str(qty_text).strip()
    if not (text and all(c in "0123456789" for c in text)) or int(text) <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    qty = int(text)
    i = shelf.find(code)
    if i is not None:
        item = shelf.get(i)
        item[2] += qty
        return ("cộng", item)
    name = str(name).strip()
    if not name:
        raise ValueError("Tên thuốc không được để trống")
    item = [code, name, qty]
    shelf.append(item)
    return ("thêm", item)


def sell(shelf, code, qty_text):
    """Bán thuốc, trả về thuốc sau khi bán. Lỗi (quầy giữ nguyên): "Không có thuốc <MÃ>",
    "Số hộp phải là số nguyên dương", "Không đủ hàng: còn <n> hộp"."""
    code = str(code).strip().upper()
    i = shelf.find(code)
    if i is None:
        raise ValueError(f"Không có thuốc {code}")
    text = str(qty_text).strip()
    if not (text and all(c in "0123456789" for c in text)) or int(text) <= 0:
        raise ValueError("Số hộp phải là số nguyên dương")
    qty = int(text)
    item = shelf.get(i)
    if qty > item[2]:
        raise ValueError(f"Không đủ hàng: còn {item[2]} hộp")
    item[2] -= qty
    return item
