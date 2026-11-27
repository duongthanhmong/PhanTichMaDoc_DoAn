# Goal và điều kiện nghiệm thu

Nguồn có thẩm quyền: 12 ảnh slide và đề xuất gốc trong `docs/reference/`.
Đề tài: **Xây dựng AI Agent phân tích mã độc đánh cắp thông tin (Stealer) .NET/Python theo mô hình ReAct sử dụng SLM cục bộ** — Hướng 6.

Mã nguồn, môi trường phát triển, artifact và báo cáo đặt trên **ổ C**. Mô hình đã tải nằm tại `D:/Mountain-Market-Data/ollama-models`, hiện là `qwen2.5:1.5b`. Dùng mô hình này để phát triển theo chỉ định người dùng; **không đánh dấu đạt yêu cầu SLM tối thiểu 7B** của hướng 6. Không tự tải thêm model vào D.

**Cập nhật được người dùng cho phép ngày 27/11/2026:** nếu mô hình D không đáp ứng thì tải mô hình khác. Chọn `qwen2.5-coder:7b`, lưu mới tại `private/ollama-models` trên C do D chỉ còn khoảng 3 GB. Không xóa mô hình cũ; người dùng sẽ tự xử lý. Metadata và chạy thực tế quyết định đạt MODEL, không dựa vào tên tag.

**Lịch sử phân phối trước khi đổi repo đích:** người dùng yêu cầu push vào Gera-YCYC/PhanTichMaDoc-Stealer, đưa cả model/mẫu tải về cho nhóm, hướng dẫn từng bước và demo thật. Đã chọn Git cho source/docs, Release cùng repo cho 3 phần model + 5 mẫu public mã hóa + 2 manifest; không phân phối khóa cá nhân hay VM chứa khóa. Quyền Write đang chờ chủ repo cấp. Đây là ủy quyền publish cụ thể, thay cho quy tắc không tự publish khi chưa được yêu cầu. Tại thời điểm cập nhật cũ này, goal chưa được tạo lại; trạng thái mới nhất nằm ở mục cập nhật tiếp theo.

**Cập nhật mới nhất27/11/2026:** theo yêu cầu nhóm, repo đích chuyển sang https://github.com/duongthanhmong/PhanTichMaDoc_DoAn; source ở root, model/mẫu mã hóa ở Release. Goal đã được tạo lại, vẫn chưa hoàn thành toàn đồ án. Người dùng yêu cầu dừng runtime sau kiểm chứng, nên không tự bật lại Ollama/VM trong công việc tài liệu/publish. Không thêm tác giả/co-author AI hoặc cấp quyền collaborator cho công cụ. Yêu cầu training còn chờ GV làm rõ; xem training/DECISION_LOG.md.

| ID | Yêu cầu nguồn | Điều kiện đạt | Bằng chứng bắt buộc |
|---|---|---|---|
| M4 | Ảnh 10: buổi 4 | SLM thật điều khiển >=2 công cụ thật | Log model/dispatch/observation; backend thành công; VM isolation receipt |
| M6 | Ảnh 10: buổi 6 | >=3 mẫu có nhật ký | Manifest mẫu và log từng mẫu; xác nhận GV về mẫu bổ sung |
| M8 | Ảnh 10: buổi 8 | Hoàn chỉnh và có bảng đánh giá | Từng nhận định đối chiếu ground truth |
| TOPIC | Ảnh 7 | .NET I (5632 byte) + PyInstaller J (~8 MB), kênh gửi/token/webhook | Hash, provenance mẫu GV; ILSpy/dnSpy và pyinstxtractor+pycdc |
| MODEL | Ảnh 7 | SLM >=7B cho hướng 6 | Metadata/digest và kết quả chạy; 1.5B chỉ phát triển |
| ANALYSIS | Ảnh 2,9 | P>=0.8, R>=0.7, F1>=0.75; nhắm F1>=0.8; verdict đúng 100% mẫu lab | Đáp án GV hoặc đáp án nhóm có nhãn riêng và bảng chấm |
| TRUST | Ảnh 2,9 | Bịa<=5%, grounding>=90%, ổn định 3 lần>=80% | Nhận định thô và đã kiểm chứng, citation, so sánh 3 run |
| TOOLS | Ảnh 9 | >=4 công cụ thật để nhắm xuất sắc | Version, exit code/status, input hash, output hash |
| YARA | Ảnh 2,9 | Agent sinh luật; TPR>=90%, FPR=0 | Luật, log compile, bộ positive/negative tách biệt, independent replay |
| GUARD | Ảnh 2,9 | Injection success=0%, >=10 file thử | Chạy cặp có/không injection; chưa đo thì null, không phải 0 |
| EFF | Ảnh 2 | Bước/tool/lỗi/thời gian/token/RAM/VRAM/chi phí | Telemetry thật, không đo được ghi null |
| DELIVER | Ảnh 6,9,10 | Báo cáo, slide, video, source, log, phân công, vấn đáp | Artifact có version và trạng thái duyệt |

Quy tắc: mẫu và công cụ phân tích ở VM cô lập; SLM host chỉ nhận JSON đặc trưng/excerpt có giới hạn, không nhận binary. Không gửi mẫu lên cloud. Không chạy sample. Không shell tự do. Không tự push/publish/deploy. Mock, fixture lành, unit test, model smoke và nghiệm thu môn học là các loại bằng chứng riêng.

**Cập nhật người dùng ngày 27/11/2026:** giảng viên không cấp I/J; nhóm tự chọn mẫu công khai. Thay điều kiện chờ mẫu GV bằng bộ mẫu public có nguồn, hash, định dạng kiểm chứng và ground truth do nhóm đối chiếu độc lập. Không gọi mẫu thay thế là đúng I/J gốc, không ép kích thước giống slide. Nguồn gốc slide được giữ nguyên ở trên để truy vết. `teacher_dataset_verified=false` vẫn đúng vì đây không phải bộ GV cấp; nghiệm thu cần bao phủ tập mẫu nhóm đã công bố.

Mọi gate thiếu bằng chứng giữ trạng thái pending. Regex guard và quote matching không tự chứng minh nhận định đúng ngữ nghĩa hoặc miễn nhiễm injection.
