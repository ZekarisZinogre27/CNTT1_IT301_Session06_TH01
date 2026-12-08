"""Chương trình menu dòng lệnh quầy thuốc Long Châu. Chạy: python main.py"""
from quay_thuoc import make_shelf, receive, sell


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NHÀ THUỐC LONG CHÂU - QUẦY THUỐC =====")
    print("1. Xem quầy thuốc")
    print("2. Nhập thuốc")
    print("3. Tra cứu thuốc")
    print("4. Bán thuốc")
    print("5. Thoát")


def show_shelf(shelf):
    """Chức năng 1: mỗi thuốc một dòng "<i>. <mã> | <tên> | <số hộp> hộp", rồi "Đang lưu <size>/<capacity> ô, đã chép <copies> lần"."""
    for i in range(shelf.size()):
        code, name, qty = shelf.get(i)
        print(f"{i + 1}. {code} | {name} | {qty} hộp")
    print(f"Đang lưu {shelf.size()}/{shelf.capacity()} ô, đã chép {shelf.copies} lần")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shelf = make_shelf()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng: ").strip()
            if choice == "1":
                show_shelf(shelf)
            elif choice == "2":
                code = input("Nhập mã thuốc: ")
                name = input("Nhập tên thuốc: ")
                qty = input("Nhập số hộp: ")
                kind, item = receive(shelf, code, name, qty)
                if kind == "thêm":
                    print(f"Đã thêm mới {item[0]}: còn {item[2]} hộp.")
                else:
                    print(f"Đã cộng thêm {item[0]}: còn {item[2]} hộp.")
            elif choice == "3":
                code = input("Nhập mã thuốc: ")
                shelf.checks = 0
                i = shelf.find(code)
                if i is None:
                    print(f"Không có thuốc này (so sánh {shelf.checks} mã).")
                else:
                    _, name, qty = shelf.get(i)
                    print(f"Vị trí {i + 1}: {name}, còn {qty} hộp (so sánh {shelf.checks} mã).")
            elif choice == "4":
                code = input("Nhập mã thuốc: ")
                qty = input("Nhập số hộp: ")
                item = sell(shelf, code, qty)
                print(f"Đã bán {item[0]}: còn {item[2]} hộp.")
            elif choice == "5":
                print("Đã đóng quầy. Chúc sức khỏe!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            break


if __name__ == "__main__":
    main()
