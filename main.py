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
    total, method = balance(txs)

    print(
        f"Số dư: {money(total)} "
        f"(tính bằng {method}, {len(txs)} giao dịch)"
    )

    if len(txs) <= 500:
        spend = largest_spend(txs)

        if spend is not None:
            print(
                f"Khoản chi lớn nhất: "
                f"{spend[0]} {money(spend[2])}"
            )

def benchmark_menu():
    rows = benchmark(SIZES)

    print("n | đệ quy (ms) | vòng lặp (ms)")

    for n, rec_time, loop_time in rows:
        print(f"{n} | {rec_time:.3f} | {loop_time:.3f}")

    if recursion_fails(5000):
        print("Đệ quy với 5000 giao dịch: gặp RecursionError")
    else:
        print("Đệ quy với 5000 giao dịch: chạy được")


def main():
    txs = make_txs()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            summary(txs)

        elif choice == "2":
            try:
                kind = input("Loại (NAP/CHI): ")
                amount = input("Số tiền (đồng): ")

                transaction = add_tx(txs, kind, amount)

                total, _ = balance(txs)

                print(
                    f"Đã ghi {transaction[0]}. "
                    f"Số dư: {money(total)}"
                )

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            txs = make_txs()
            big_txs = make_big_txs(20000)
            txs.extend(big_txs)
            print(f"Đã nạp lịch sử {len(txs)} giao dịch.")
        elif choice == "4":
            benchmark_menu()

        elif choice == "5":
            print("Đã đăng xuất ví. Tạm biệt!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()