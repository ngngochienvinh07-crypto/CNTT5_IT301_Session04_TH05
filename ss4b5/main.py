"""Chương trình menu dòng lệnh lịch sử ví ZaloPay. Chạy: python main.py"""
from vi_dien_tu import make_txs, make_big_txs, money, balance, largest_spend, add_tx, benchmark, recursion_fails

SIZES = (200, 400, 800)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== ZALOPAY - LỊCH SỬ VÍ =====")
    print("1. Xem số dư và khoản chi lớn nhất")
    print("2. Nạp hoặc chi")
    print("3. Nạp lịch sử dài (giả lập)")
    print("4. Đo đệ quy và vòng lặp")
    print("5. Thoát")


def summary(txs):
    """In số dư cùng khoản chi lớn nhất nếu lịch sử đủ ngắn."""
    amount, method = balance(txs)
    print(f"Số dư: {money(amount)} (tính bằng {method}, {len(txs)} giao dịch)")
    if len(txs) <= 500:
        largest = largest_spend(txs)
        if largest is None:
            print("Không có khoản chi.")
        else:
            print(f"Khoản chi lớn nhất: {largest[0]} {money(largest[2])}")


def benchmark_menu():
    """In bảng thời gian và kết quả thử đệ quy với 5.000 giao dịch."""
    print("n | đệ quy (ms) | vòng lặp (ms)")
    for size, recursive_ms, loop_ms in benchmark(SIZES):
        print(f"{size} | {recursive_ms:.3f} | {loop_ms:.3f}")
    result = "gặp RecursionError" if recursion_fails(5000) else "không gặp RecursionError"
    print(f"Đệ quy với 5000 giao dịch: {result}")


def main():
    """Lặp menu, xử lý lỗi từng thao tác và giữ chương trình hoạt động."""
    txs = make_txs()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break
        try:
            if choice == "1":
                summary(txs)
            elif choice == "2":
                kind = input("Loại (NAP/CHI): ")
                amount = input("Số tiền (đồng): ")
                transaction = add_tx(txs, kind, amount)
                print(f"Đã ghi {transaction[0]}. Số dư: {money(balance(txs)[0])}")
            elif choice == "3":
                fake_count = max(0, 20006 - len(txs))
                txs.extend(make_big_txs(fake_count))
                print(f"Đã nạp lịch sử {len(txs)} giao dịch.")
            elif choice == "4":
                benchmark_menu()
            elif choice == "5":
                print("Đã đăng xuất ví. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
