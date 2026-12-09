"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def parse_positive_int(text):
    """Đọc số phiên nguyên dương; sai báo ValueError."""
    try:
        value = int(text.strip())
    except ValueError:
        raise ValueError("Số phiên phải là số nguyên dương")
    if value <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    return value


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                session_count = add_price(prices, input("Giá đóng cửa (đồng): "))
                print(f"Đã thêm phiên {session_count}.")
            elif choice == "2":
                k = parse_positive_int(input("Số phiên: "))
                recent, avg = recent_average(prices, k)
                if not recent:
                    print("Chưa có dữ liệu phiên nào.")
                else:
                    print(", ".join(money(p) for p in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(avg)}")
            elif choice == "3":
                result = best_trade(prices)
                if result is None:
                    print("Không có cách mua bán nào có lãi.")
                else:
                    buy_day, sell_day, profit = result
                    print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {money(profit)} mỗi cổ phiếu.")
            elif choice == "4":
                print("n | best_trade (ms) | getsizeof list giá (byte)")
                prev_ms = None
                for n, ms, size_bytes in benchmark(SIZES):
                    ms_text = f"{ms:.2f}" if prev_ms is None else f"{ms:.2f} (x{ms / prev_ms:.1f})"
                    print(f"{n} | {ms_text} | {size_bytes}")
                    prev_ms = ms
            elif choice == "5":
                print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
