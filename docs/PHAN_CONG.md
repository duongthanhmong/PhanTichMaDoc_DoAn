# Phân công và bảo vệ đồ án

Nhóm tối đa 4 sinh viên theo ảnh 6. Chưa có danh sách tên/MSSV, nên bảng này là đề xuất vai trò để nhóm điền; không đại diện phân công đã thống nhất.

| Thành viên | Trách nhiệm chính | Đầu ra phải tự kiểm và trình bày |
|---|---|---|
| Điền tên/MSSV 1 | VM, tool adapters và dữ liệu .NET | Giải thích pefile/ILSpy, nguồn/hash mẫu, mạng cô lập, log lỗi |
| Điền tên/MSSV 2 | Python/PyInstaller | Giải thích unpack, pycdc/pycdas, giới hạn version, chứng cứ kênh gửi |
| Điền tên/MSSV 3 | ReAct, SLM và guard | Giải thích schema, action/observation, giới hạn bước, citation, injection |
| Điền tên/MSSV 4 | Ground truth, YARA, đánh giá và báo cáo | Bảng đúng/sai/bịa/bỏ sót, P/R/F1, stability, TPR/FPR, slide/video |

Nếu nhóm ít hơn 4 người, gộp vai trò nhưng mọi thành viên vẫn phải trình bày. Không chỉ học thao tác chạy lệnh; phải giải thích được vì sao một kết luận còn chưa chắc chắn.

## Quy trình kiểm tra chéo

Người viết đáp án đọc chứng cứ gốc và nguồn public trước khi xem kết luận agent. Người thứ hai kiểm citation/luồng dữ liệu. Bất đồng giữ trạng thái chưa thống nhất, không tính vào điểm đã được duyệt. Dùng cùng manifest mẫu và ghi version model/code cho mọi thử nghiệm so sánh.

## Video demo

Chưa ghi hình. Khi nhóm ghi: quay màn hình lệnh Start-Lab, chạy một mẫu, mở log và report, chỉ ra một giới hạn thật, trình bày bảng đánh giá. Mục tiêu khoảng 5–7 phút. Che token/SSH key và thông tin nhạy cảm trong IOC trước khi chia sẻ. Không dùng ảnh tạo sinh hoặc log mock làm cảnh chạy thật.

## Backlog sau buổi4

Mỗi thành viên nhận việc theo [CONG_VIEC_CON_LAI.md](CONG_VIEC_CON_LAI.md), ghi tên/MSSV thực và người kiểm chéo. TV3 phụ trách làm rõ/train, TV4 phụ trách split/đánh giá độc lập; TV1–TV2 cung cấp ground truth từ .NET/Python. Chỉ đóng việc bằng run/commit/artifact có thật. Training chưa thực hiện và không được điền thành tích giả.
