# Buổi 4 — demo với mẫu public thật

Source ở root repo duongthanhmong/PhanTichMaDoc_DoAn. Đọc docs/TEAM_SETUP.md để cài từ đầu. Thuyết minh/slide gốc/backlog/training có link từ README.

Hai lượt chạy public đã kiểm: Gomorrah .NET, 4 công cụ thành công/100,4 giây; PythonStealer 2024, 5 công cụ thành công/90,9 giây. SLM Qwen2.5 Coder 7B Q4_K_M chạy cục bộ, công cụ chạy trong VM Ubuntu host-only. Demo không dùng mock hoặc fixture. Các mẫu không được thực thi.

## Tài nguyên đi kèm

- ollama-model.tar.part01–03: store model thật, tổng khoảng 4,68 GB; script tự ghép/kiểm hash.
- model-assets.json: hash các phần và từng member, nguồn/giấy phép.
- Năm file *.research.zip: public_gomorrah, public_agenttesla, public_python2024, public_luna, public_mercurial.
- research-assets.json: nguồn/hash archive và mẫu. Mật khẩu nghiên cứu: infected; chỉ giải mã bằng importer trong VM.
- config/release-assets.lock.json trong source khóa SHA256 toàn bộ asset.

Model giữ giấy phép Qwen Apache-2.0 trong blob và docs/licenses. Tool native/Ubuntu được tải từ upstream theo lock riêng, không gộp VM chứa khóa của người phát triển. Mỗi thành viên tạo VM/khóa riêng, không cần khóa MalwareBazaar để dùng bộ archive này.

## Giới hạn cần giữ khi trình bày

Cả hai verdict còn inconclusive. pycdc chưa phục hồi source Python 3.11 đầy đủ; pycdas chỉ đọc bytecode. Claim reviewer có sai sót; chưa xác nhận P/R/F1, verdict accuracy, hallucination, grounding, stability hoặc YARA đạt ngưỡng toàn đồ án. Unit tests và hash chain không thay thế bảng chấm độc lập. Receipt trong deliverables/real-demo-evidence là bản trích metadata, không giả làm nhật ký gốc đầy đủ.

Bản này chỉ là mốc buổi 4. Chưa fine-tune; training/ ghi trạng thái 0 run và quy trình/code ứng viên, không có loss/checkpoint giả.

Release này chứa mã độc nghiên cứu thật đã mã hóa. Không giải nén hoặc thực thi mẫu trên máy thật; làm theo TEAM_SETUP.md và SECURITY.md.
