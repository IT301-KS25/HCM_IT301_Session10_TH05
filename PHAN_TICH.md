# Phân tích và thiết kế: hàng đợi thanh toán MoMo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng đợi | Không có | Mỗi yêu cầu một dòng YC00001 \| 0901112223 \| 150.000đ, cuối cùng Đang chờ: N yêu cầu | Hàng trống: không có dòng yêu cầu, in Đang chờ: 0 yêu cầu |
| 2. Gửi yêu cầu | Số điện thoại (chuỗi), số tiền (chuỗi) | Đã nhận YC00005: 300.000đ. | Sai số điện thoại: Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0. Số tiền không phải số nguyên hoặc ngoài khoảng: Lỗi: Số tiền phải là số nguyên từ 1.000 đến 50.000.000 |
| 3. Xử lý yêu cầu | k (chuỗi, cần là số nguyên dương) | Mỗi yêu cầu đã lấy một dòng Đã xử lý YC00001 \| 0901112223 \| 150.000đ, theo thứ tự gửi | k lớn hơn số yêu cầu: xử lý hết hàng. k sai: Lỗi: Số yêu cầu phải là số nguyên dương. Hàng trống: Lỗi: Không có yêu cầu đang chờ |
| 4. Đo ba cách | Không có | Bảng thời gian lấy hết (ms) với n = 20000, 40000, 80000 và dòng số byte của list, deque 80000 phần tử | Không có dữ liệu nhập nên không có bẫy nhập sai |
| 5. Thoát | Không có | Chương trình kết thúc | Không có |
| Menu | Lựa chọn (chuỗi) | Chạy chức năng tương ứng | Ngoài 1 đến 5 (kể cả rỗng, chữ): Lỗi: Lựa chọn phải là số từ 1 đến 5, rồi in lại menu |

## 2. Luồng chương trình


make_queue()                       # hàng đợi mẫu 4 yêu cầu
lặp mãi:
    in menu
    đọc lựa chọn
    thử:
        nếu 1: in từng yêu cầu trong queue.requests, rồi in tổng số
        nếu 2: đọc số điện thoại, số tiền
               submit(): kiểm tra -> cấp mã YC + 5 chữ số -> append vào cuối deque
               in "Đã nhận <mã>: <số tiền>."
        nếu 3: đọc k
               process(): kiểm tra k -> kiểm tra hàng trống
                          -> popleft min(k, số yêu cầu) lần
               in từng yêu cầu đã xử lý
        nếu 4: bench_drain((20000, 40000, 80000)) -> in bảng
               memory_report(80000) -> in số byte
        nếu 5: thoát vòng lặp
        ngược lại: báo lỗi menu
    bắt ValueError: in "Lỗi: <thông báo>"   # lỗi chỉ hỏng đúng lượt đó, chương trình không dừng


Hàm nghiệp vụ (submit, process, bench_drain, memory_report) không gọi input(), print(); chúng chỉ nhận tham số, trả kết quả hoặc raise ValueError. Việc đọc và in nằm hết ở main.py.

## 3. Thời gian

| Cách | Lấy một phần tử (Big-O) | Lấy hết n phần tử (Big-O) |
|---|---|---|
| list.pop(0) | O(n), vì mọi phần tử phía sau phải dịch sang trái một ô | O(n²) |
| LinkedQueue | O(1), chỉ đổi con trỏ head | O(n) |
| deque.popleft | O(1) | O(n) |

Phiên bản Python, máy đo: Python 3.12.3, đo trong môi trường Linux của Claude (không phải máy của bạn). Khi nộp, bạn chạy chức năng 4 trên máy mình rồi thay bảng dưới bằng số của bạn.

| n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms) |
|---|---|---|---|
| 20.000 | 27.1 | 1.9 | 0.4 |
| 40.000 | 114.6 | 3.7 | 0.8 |
| 80.000 | 464.9 | 7.1 | 1.8 |

Khi n gấp đôi:

- list.pop(0) tăng khoảng 4,2 lần (27.1 → 114.6) rồi khoảng 4,1 lần (114.6 → 464.9). Gần 4 lần, đúng với O(n²).
- LinkedQueue tăng khoảng 1,9 lần mỗi bước, gần 2 lần, đúng với O(n).
- deque tăng khoảng 2 đến 2,3 lần mỗi bước, gần 2 lần, đúng với O(n). Số đo nhỏ nên dao động nhiều hơn.

Ở n = 80.000, list chậm hơn deque khoảng 250 lần.

## 4. Bộ nhớ

Số byte của chính cấu trúc khi chứa 80.000 số nguyên (không tính các số), đo bằng sys.getsizeof:

| Cấu trúc | Số byte |
|---|---|
| list | 640056 |
| deque | 660760 |

deque nhiều hơn list khoảng 3%. list chỉ giữ một mảng con trỏ liên tục. deque chia dữ liệu thành nhiều khối nhỏ nối với nhau nên có thêm phần quản lý khối. Chênh lệch này nhỏ so với mức tăng tốc độ.

LinkedQueue tự cài so với deque:

| | LinkedQueue | deque |
|---|---|---|
| Tốc độ | O(1) mỗi thao tác, nhưng chậm hơn deque vài lần (7.1 ms so với 1.8 ms ở n = 80.000) vì chạy bằng mã Python | Nhanh nhất, được viết bằng C |
| Bộ nhớ | Mỗi phần tử là một đối tượng Node riêng (giá trị, con trỏ next, kèm phần quản lý đối tượng) nên tốn nhiều hơn hẳn một mảng | Gọn: các phần tử nằm trong khối liên tục |
| Công sức bảo trì | Phải tự viết, tự kiểm thử, tự sửa lỗi (con trỏ head, tail, trường hợp hàng rỗng) | Có sẵn trong thư viện chuẩn, đã được kiểm thử kỹ, người khác đọc là hiểu |

## 5. Kết luận

MoMo nên dùng collections.deque cho hàng đợi thanh toán:

- Giờ cao điểm hàng đợi có hàng chục nghìn yêu cầu. Với list.pop(0), thời gian lấy hết tăng theo bình phương (n gấp đôi thì gấp khoảng 4 lần), nên không phù hợp.
- LinkedQueue đã đạt O(1) nhưng vẫn chậm hơn deque, tốn bộ nhớ hơn và phải tự bảo trì.
- deque nhanh nhất, bộ nhớ chỉ hơn list khoảng 3%, không cần viết thêm mã. Đây cũng là lựa chọn của trưởng nhóm.

LinkedQueue vẫn có giá trị để học cách hàng đợi hoạt động, nhưng trong hệ thống thật thì dùng deque.