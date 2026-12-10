1. Input / Output
- remove_cancelled(orders): bỏ đơn hủy tại chỗ, trả số đơn xóa (không có -> 0, hủy hết -> []).
- keep_last(orders, k): giữ k đơn cuối tại chỗ, trả số đơn bỏ (k >= len -> 0, k <= 0 -> []).
- cleanup_message(orders, k): chạy 2 hàm trên và trả câu thông báo.

2. Bản cũ (remove trong vòng lặp)
Xóa làm các phần tử sau dồn lên trong khi biến lặp vẫn tăng nên bỏ sót đơn hủy liền nhau (GF3) và phải dịch nhiều tham chiếu (tổng 6 lần trên mẫu).

3. Dọn một lượt; chạy tay
Dùng chỉ số ghi w = 0: duyệt từng đơn, đơn giữ lại ghi vào orders[w] rồi tăng w, cuối cùng cắt orders[w:] = [].
Ví dụ: giữ GF1, GF4, GF5, GF7 (w=4), cắt đuôi còn 4 đơn, xóa 3.

4. keep_last, list mới và cắt đuôi
- Không ghi đè vì vị trí đọc luôn nằm sau vị trí ghi (start + i > i).
- List comprehension tạo list mới chỉ đổi biến cục bộ, không sửa list gốc tại chỗ.
- Cắt đuôi tốn O(n) nên không làm tăng Big-O của hàm.

5. Bộ dữ liệu thử
Đã thử đủ 5 bẫy (liền nhau, không hủy, hủy hết, k biên, tại chỗ, 200.000 đơn): kết quả thật đều như mong đợi và chạy dưới 1 giây.

6. Độ phức tạp
- Bản cũ: O(n^2) thời gian, O(1) bộ nhớ.
- remove_cancelled, keep_last: O(n) thời gian, O(1) bộ nhớ.
