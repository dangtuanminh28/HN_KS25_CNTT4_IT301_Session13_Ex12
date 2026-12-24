# Phân tích và thiết kế: lượt dùng mã khuyến mãi

## 1. Input / Output


| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ                   | Trả về trong các bẫy                                                                                                                                                 |
| --------------------- | ---------------------------- | --------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `add_code`            | code(str), max_uses(int)     | In ra: "Đã thêm mã (code)"          | - Nếu mã tồn tại: "Mã đã tồn tại: (code)" và "Số lượt không hợp lệ: (max_uses)"                                                                          |
| `use`                 | customer(str), code(str)     | In ra "Áp dụng (code) cho (customer)" | - Nếu mã không tồn tại: "Mã không tồn tại"<br> <br />- Nếu mã trùng: "Khách đã dùng (code) này" <br> <br />- Hết lượt: "Mã (code) đã hết lượt" |
| `remaining`           | code(str)                    | In ra số lượt còn lại              | Mã không tồn tại: Trả -1                                                                                                                                            |

## 2. Chạy tay use của kịch bản


| Lệnh                   | Lượt còn lại XANH50 | Các cặp (khách, mã) đã dùng   | Thông báo                                |
| ----------------------- | ----------------------- | ------------------------------------ | ------------------------------------------ |
| use("KH001", "XANH50")  | 1                       | (KH001, XANH50)                      | Áp dụng XANH50 cho KH001 (còn 1 lượt) |
| use("kh001", " xanh50") | 1                       | (KH001, XANH50)                      | KH001 đã dùng mã XANH50                |
| use("KH002", "XANH50")  | 0                       | (KH001, XANH50)<br />(KH002, XANH50) | Áp dụng XANH50 cho KH002 (còn 0 lượt) |
| use("KH003", "XANH50")  | 0                       | Không đổi                         | Mã XANH50 đã hết lượt                |
| use("KH003", "TET2026") | 0                       | Không đổi                         | Mã không tồn tại: TET2026              |

## 3. Thiết kế dữ liệu, khóa tuple

* Dict (mã -> số lượt còn lại): trả lời "mã còn mấy lượt" và kiểm tra tồn tại
* Set các cặp (khách, mã) đã dùng. Hỏi "khách đã dùng mã này chưa"
* Vì tuple bất biến nên mới làm phần tử của set được, khác với list. Giữ đủ cả 2 chiều khách–mã để không chặn nhầm khách khác hay mã khác

## 4. Thứ tự kiểm tra

1. Kiểm tra mã có tồn tại self.remaining_by_code
2. Kiểm tra (customer, code) đã có trong self.used_pairs chưa
3. Kiểm tra remaining > 0

VD: Mã A có max_uses = 1, KH1 đã dùng A (còn 0 lượt). Nếu gọi use("KH1", "A"):

- Đã dùng: "KH1 đã dùng mã A"
- Hết lượt: "Mã A đã hết lượt"

## 5. Chi phí nếu dùng list

Nếu lưu danh sách khách đã dùng bằng list cho mỗi mã và kiểm tra customer in used_list mỗi lần use:

- Với U lượt đã dùng (tối đa max_uses = 60.000) và N = 100.000 yêu cầu, số phép so sánh trung bình cỡ approx 100.000 times frac{U}{2}, dễ vượt giới hạn 2 giây

Kịch bản bổ sung:


| Đầu vào         | Kết quả mong đợi                    | Kết quả chạy thật |
| ------------------ | --------------------------------------- | --------------------- |
| add_code("VIP", 2) | "Đã thêm mã VIP (2 lượt)"         | Giống dự đoán     |
| use("KH1", "VIP")  | "Áp dụng VIP cho KH1 (còn 1 lượt)" | Giống dự đoán     |
| use("KH1", "vip")  | "KH1 đã dùng mã VIP"                | Giống dự đoán     |
| use("KH2", "VIP")  | "Áp dụng VIP cho KH2 (còn 0 lượt)" | Giống dự đoán     |
| use("KH3", "VIP")  | "Mã VIP đã hết lượt"              | Giống dự đoán     |
| use("KH2", "VIP")  | "KH2 đã dùng mã VIP"                | Giống dự đoán     |

## 6. Bộ dữ liệu thử


| Đầu vào                                               | Kết quả mong đợi               | Kết quả chạy thật |
| -------------------------------------------------------- | ---------------------------------- | --------------------- |
| add_code("XANH50", 2)                                    | "Đã thêm mã XANH50 (2 lượt)" | Giống dự đoán     |
| add_code("xanh50", 5)                                    | "Mã đã tồn tại: XANH50"       | Giống dự đoán     |
| add_code("SANBAY", 0)                                    | "Số lượt không hợp lệ"       | Giống dự đoán     |
| use("kh001", "xanh50") (sau mã XANH50)                  | "KH001 đã dùng mã XANH50"      | Giống dự đoán     |
| use("KH003", "XANH50") (hết lượt)                     | "Mã XANH50 đã hết lượt"      | Giống dự đoán     |
| TET 60.000 lượt, 100.000 yêu cầu của 80.000 khách | "KH2 đã dùng mã VIP"           | Giống dự đoán     |

## 7. Độ phức tạp


| Hàm      | Thời gian | Bộ nhớ phụ | Lý do                                                                 |
| --------- | ---------- | ------------- | ---------------------------------------------------------------------- |
| add_code  | O(1)       | O(1)          | Kiểm tra/gán khóa O(1). Mỗi lần thêm tối đa 1 mã              |
| use       | O(1)       | O(1)          | 2 lần tra dict, set, trừ lượt và.add(pair). Thêm tối đa 1 cặp |
| remaining | O(1)       | O(1)          | dict.get() chỉ đọc, không cấp phát thêm                         |
