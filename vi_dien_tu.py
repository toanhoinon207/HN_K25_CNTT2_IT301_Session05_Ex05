"""Nghiệp vụ lịch sử giao dịch ví ZaloPay của một người dùng.

Mỗi giao dịch là một list: [mã giao dịch, loại "NAP" hoặc "CHI", số tiền (đồng)]. Lịch sử xếp theo thời gian.
Số dư = tổng NAP - tổng CHI. Có hai cách cài: ĐỆ QUY (theo chỉ số, không cắt list) và VÒNG LẶP.
"""
import timeit

RECURSION_SAFE = 500           # lịch sử dài hơn mức này thì không dùng bản đệ quy
SAMPLE_TXS = [
    ["ZP001", "NAP", 500000], ["ZP002", "CHI", 45000], ["ZP003", "CHI", 120000],
    ["ZP004", "NAP", 200000], ["ZP005", "CHI", 89000], ["ZP006", "CHI", 35000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE_TXS]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"ZP{k}", "NAP" if k % 3 == 0 else "CHI", 1000 + k % 9 * 1000] for k in range(n)]


def money(amount):
    """Có sẵn. 411000 -> "411.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"

def net_rec(txs, i=0):
    """Số dư của txs[i:]. Đệ quy theo chỉ số i (không cắt list), không vòng lặp."""
    # Đã duyệt hết giao dịch
    if i == len(txs):
        return 0

    # Nạp tiền thì cộng, chi tiền thì trừ
    if txs[i][1] == "NAP":
        return txs[i][2] + net_rec(txs, i + 1)

    return -txs[i][2] + net_rec(txs, i + 1)

def net_loop(txs):
    """Số dư, viết bằng vòng lặp."""
    total = 0

    for tx in txs:
        if tx[1] == "NAP":
            total += tx[2]
        else:
            total -= tx[2]

    return total

def balance(txs):
    """Trả về bộ (số dư, cách tính): chọn đệ quy hoặc vòng lặp theo độ dài lịch sử."""
    if len(txs) <= RECURSION_SAFE:
        return net_rec(txs), "đệ quy"

    return net_loop(txs), "vòng lặp"


def largest_spend(txs, i=0):
    """Khoản CHI lớn nhất trong txs[i:] hoặc None; bằng nhau lấy khoản đứng trước."""
    if i == len(txs):
        return None

    current = None
    if txs[i][1] == "CHI":
        current = txs[i]

    remaining = largest_spend(txs, i + 1)

    if current is None:
        return remaining

    if remaining is None:
        return current

    if current[2] >= remaining[2]:
        return current

    return remaining


def add_tx(txs, kind_text, amount_text):
    """Thêm giao dịch mới; kiểm tra loại, số tiền và số dư."""
    kind = kind_text.strip().upper()

    if kind not in ("NAP", "CHI"):
        raise ValueError("Loại phải là NAP hoặc CHI")

    amount_text = amount_text.strip()

    if not amount_text.isdigit() or int(amount_text) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    amount = int(amount_text)

    if kind == "CHI":
        current_balance, _ = balance(txs)

        if amount > current_balance:
            raise ValueError(
                f"Số dư không đủ: còn {money(current_balance)}"
            )

    transaction_number = len(txs) + 1
    transaction = [f"ZP{transaction_number:03d}", kind, amount]

    txs.append(transaction)

    return transaction

def benchmark(sizes, number=20):
    """Đo thời gian chạy đệ quy và vòng lặp, đơn vị mili giây."""
    results = []

    for n in sizes:
        txs = make_big_txs(n)

        rec_time = timeit.timeit(
            lambda: net_rec(txs),
            number=number
        ) * 1000 / number

        loop_time = timeit.timeit(
            lambda: net_loop(txs),
            number=number
        ) * 1000 / number

        results.append((n, rec_time, loop_time))

    return results

def recursion_fails(n):
    """True nếu net_rec gặp RecursionError, False nếu chạy được."""
    txs = make_big_txs(n)

    try:
        net_rec(txs)
        return False
    except RecursionError:
        return True