Phân tích lỗi:

1. Với 7 đơn và 3 đơn mỗi trang, 7 // 3 bằng bao nhiêu? Viết công thức số trang làm tròn lên chỉ dùng phép tính số nguyên, kiểm tra với 6 đơn, 7 đơn, 0 đơn.
=>  
    * Với 7 đơn và 3 đơn mỗi trang ta có 7//3 bằng 2.
    * Do chỉ lấy phần nguyên đơn cuối cùng sẽ rơi xuống tramh thứ 3.
    -> Ta có công thức: total_page = (n_orders + size - 1) // size
    * Kiểm tra lần lược với 7,6,0:
        + 7 đơn: (7+3-1)//3 = 9//3 = 3 trang - trang 3 chứa 1 đơn
        + 6 đơn: (6+3-1)//3 = 8//3 = 2 trang - đủ 2 trang 
        + 0 đơn: (0+3-1)//3 = 2//3 = 0 trang - Không có trang nào
--------------------------------------------------------------
2. Với trang 1, mã hiện tại tính start bằng bao nhiêu? Đơn mới nhất nằm ở vị trí nào trong newest_first? Sửa công thức thế nào?
=>  
    * Mã hiện tại tính start = page * size = 1 * 3 = 3
    * Đơn mới nhất sẽ nằm ở vị trí 0 trong newest_first
    * Sửa công thức: start = (page - 1) * size
--------------------------------------------------------------
3. Vì sao trang 0 lại hiện ra ba đơn? Cần kiểm tra điều kiện gì trước khi lấy đơn?
=> 
    * Với page = 0, mã hiện tại tính start = 0 * 3 = 0 và lấy newest_first[0:3], đúng ba đơn mới nhất. 
    * Hàm không kiểm tra số trang có hợp lệ hay không, nên trang 0 vô tình trùng với nội dung đúng của trang 1. Với số âm, lát cắt dùng chỉ số âm (đếm từ cuối) nên cũng có thể trả về đơn sai.
    * Trước khi cần kiểm tra: 1 <= page <= total_pages(len(orders), size)
--------------------------------------------------------------
4. Lát cắt orders[ : :-1] tạo thêm bao nhiêu phần tử với khách có 50.000 đơn? Bộ nhớ phụ của get_page hiện tại là O(?)
=> 
    * orders[ : :-1] là lát cắt nên tạo một list mới chứa toàn bộ đơn theo thứ tự ngược
    * Với khách có 50.000 đơn, mỗi lần gọi get_page tạo thêm 50.000 phần tử, rồi lát cắt newest_first[start:start + size] tạo thêm size phần tử nữa.
    * Bộ nhớ phụ của get_page hiện tại là O(n), với n là số đơn của khách.
--------------------------------------------------------------
5. Viết lại get_page sao cho chỉ tạo list size phần tử: đơn mới nhất của trang page nằm ở vị trí nào trong orders? Chạy tay với trang 2 (7 đơn, 3 đơn mỗi trang).
=> 
    * Vị trí j trong newest_first ứng với vị trí n - 1 - j trong orders. Đơn mới nhất của trang page có j = (page - 1) * size, nên nằm ở: start = n - 1 - (page - 1) * size
    * Chạy tay với trang 2, 7 đơn, 3 đơn mỗi trang:
        "n = 7, total_pages = 3, trang 2 hợp lệ.
        start = 7 - 1 - (2 - 1) * 3 = 3.
        end = max(3 - 3, -1) = 0.
        i = 3: orders[3] = DH8004.
        i = 2: orders[2] = DH8003.
        i = 1: orders[1] = DH8002.
        i = 0 là end nên dừng. Kết quả ['DH8004', 'DH8003', 'DH8002']."
--------------------------------------------------------------
6. Lập bảng thời gian và bộ nhớ phụ (Big-O theo n và size) của get_page trước và sau khi sửa.
=> 
    | `get_page` | Thời gian | Bộ nhớ phụ |
    |---|---|---|
    | Trước khi sửa | O(n): đảo cả danh sách tốn n bước, cắt thêm size bước | O(n): list đảo ngược n phần tử cộng list kết quả size phần tử |
    | Sau khi sửa | O(size): kiểm tra trang và tính start là O(1), vòng lặp chạy nhiều nhất size lần | O(size): chỉ list kết quả, nhiều nhất size phần tử |