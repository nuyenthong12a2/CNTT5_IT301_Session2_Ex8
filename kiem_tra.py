import contextlib
import inspect
import io
import tracemalloc

with contextlib.redirect_stdout(io.StringIO()):
    import phan_trang

total_pages = phan_trang.total_pages
get_page = phan_trang.get_page

ORDERS = ["DH8001", "DH8002", "DH8003", "DH8004", "DH8005", "DH8006", "DH8007"]


def check_total_pages():
    cases = [(7, 3, 3), (6, 3, 2), (0, 3, 0), (1, 3, 1), (3, 3, 1), (10, 4, 3), (50000, 20, 2500), (50001, 20, 2501)]
    for n_orders, size, expected in cases:
        actual = total_pages(n_orders, size)
        if actual != expected:
            return False, f"total_pages({n_orders}, {size}) trả về {actual}, cần {expected}"
    return True, "total_pages làm tròn lên đúng"


def check_page_content():
    expected_pages = {
        1: ["DH8007", "DH8006", "DH8005"],
        2: ["DH8004", "DH8003", "DH8002"],
        3: ["DH8001"],
    }
    for page, expected in expected_pages.items():
        actual = get_page(ORDERS, page, 3)
        if actual != expected:
            return False, f"Trang {page} trả về {actual}, cần {expected}"
    big = [f"DH{i}" for i in range(1, 101)]
    collected = []
    for page in range(1, total_pages(len(big), 7) + 1):
        collected.extend(get_page(big, page, 7))
    if collected != big[::-1]:
        return False, "Ghép các trang của 100 đơn không ra đủ đơn từ mới đến cũ"
    return True, "Các trang đúng đơn, đơn mới nhất ở trang 1"


def check_invalid_pages():
    for page in [0, -1, -5, 4, 100]:
        actual = get_page(ORDERS, page, 3)
        if actual != []:
            return False, f"Trang {page} trả về {actual}, cần []"
    if get_page([], 1, 3) != []:
        return False, "Danh sách rỗng, trang 1 phải trả về []"
    return True, "Trang không tồn tại trả về list rỗng"


def check_orders_unchanged():
    orders = list(ORDERS)
    snapshot = list(orders)
    for page in range(-1, 6):
        get_page(orders, page, 3)
    if orders != snapshot:
        return False, f"get_page đã sửa list orders thành {orders}"
    return True, "List orders giữ nguyên sau khi gọi get_page"


def check_memory():
    source = inspect.getsource(get_page)
    for banned in ["[::-1]", "reverse(", "reversed(", "copy(", "list(orders", "orders[:]"]:
        if banned in source:
            return False, f"get_page dùng {banned} nên tạo bản sao cả danh sách"
    big = [f"DH{i}" for i in range(50000)]
    tracemalloc.start()
    get_page(big, 1, 20)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    if peak > 20000:
        return False, f"get_page dùng thêm {peak} byte với 50.000 đơn, size 20"
    return True, f"Bộ nhớ phụ chỉ {peak} byte với 50.000 đơn, size 20"


checks = [
    ("Mục 1 - Số trang", check_total_pages),
    ("Mục 2 - Nội dung từng trang", check_page_content),
    ("Mục 3 - Trang không tồn tại", check_invalid_pages),
    ("Mục 4 - Không sửa orders", check_orders_unchanged),
    ("Mục 5 - Bộ nhớ phụ O(size)", check_memory),
]

passed = 0
for name, check in checks:
    try:
        ok, message = check()
    except Exception as error:
        ok, message = False, f"Lỗi khi chạy: {type(error).__name__}: {error}"
    status = "ĐẠT" if ok else "CHƯA ĐẠT"
    print(f"{name}: {status} - {message}")
    if ok:
        passed += 1

print(f"Kết quả: {passed}/{len(checks)} mục đạt")