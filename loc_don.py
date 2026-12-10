def is_cancelled(status):
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    n = len(orders)
    w = 0
    for don in orders:
        if not is_cancelled(don[1]):
            orders[w] = don
            w += 1
    orders[w:] = []
    return n - w


def keep_last(orders, k):
    n = len(orders)
    if k >= n:
        return 0
    if k <= 0:
        orders[:] = []
        return n
    start = n - k
    for i in range(k):
        orders[i] = orders[start + i]
    orders[k:] = []
    return start


def cleanup_message(orders, k):
    huy = remove_cancelled(orders)
    cu = keep_last(orders, k)
    return f"Đã xóa {huy} đơn hủy, bỏ {cu} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])
