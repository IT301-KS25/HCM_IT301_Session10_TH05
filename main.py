"""Chương trình menu dòng lệnh hàng đợi thanh toán MoMo. Chạy: python main.py"""
from thanh_toan import make_queue, money, submit, process, bench_drain, memory_report

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MOMO - HÀNG ĐỢI THANH TOÁN =====")
    print("1. Xem hàng đợi")
    print("2. Gửi yêu cầu")
    print("3. Xử lý yêu cầu")
    print("4. Đo ba cách cài hàng đợi")
    print("5. Thoát")


def show_queue(queue):
    """In từng yêu cầu đang chờ và tổng số."""
    for code, phone, amount in queue.requests:
        print(f"{code} | {phone} | {money(amount)}")
    print(f"Đang chờ: {len(queue.requests)} yêu cầu")


def run_submit(queue):
    """Hỏi số điện thoại, số tiền rồi gửi yêu cầu."""
    phone = input("Số điện thoại: ").strip()
    amount_text = input("Số tiền: ").strip()
    code, _, amount = submit(queue, phone, amount_text)
    print(f"Đã nhận {code}: {money(amount)}.")


def run_process(queue):
    """Hỏi k rồi xử lý k yêu cầu đầu hàng."""
    k_text = input("Số yêu cầu cần xử lý: ").strip()
    for code, phone, amount in process(queue, k_text):
        print(f"Đã xử lý {code} | {phone} | {money(amount)}")


def run_bench():
    """In bảng thời gian lấy hết hàng đợi và bộ nhớ."""
    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
    for n, t_list, t_linked, t_deque in bench_drain(SIZES):
        print(f"{n} | {t_list:.1f} | {t_linked:.1f} | {t_deque:.1f}")
    mem_list, mem_deque = memory_report(SIZES[-1])
    print(f"{SIZES[-1]} phần tử: list {mem_list} byte, deque {mem_deque} byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    queue = make_queue()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                show_queue(queue)
            elif choice == "2":
                run_submit(queue)
            elif choice == "3":
                run_process(queue)
            elif choice == "4":
                run_bench()
            elif choice == "5":
                break
            else:
                raise ValueError("Lựa chọn phải là số từ 1 đến 5")
        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()