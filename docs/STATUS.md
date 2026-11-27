# Trạng thái thực tế ngày 27/11/2026

## Tổng duyệt mới: chỉ mẫu public thật

Đã chạy lại chính lệnh Run-Demo.ps1 trên hai mẫu public với Qwen2.5 Coder 7B và công cụ VM thật. Không dùng mock, fixture hay replay trong hai lượt này.

| Mẫu | Run ID | Tool thành công | Thời gian | Verdict |
|---|---|---:|---:|---|
| Gomorrah .NET | 20261127T130645_f60cec20 | 4 | 100,3992 s | inconclusive |
| PythonStealer 2024 | 20261127T130934_26431286 | 5 | 90,9349 s | inconclusive |

Hash mẫu khớp manifest; hash chain hai nhật ký đã kiểm. Python có một lỗi pycdc và fallback pycdas thành công. Một claim mỗi run bị reviewer loại; không có claim hành vi đã được xác nhận. Receipt chia sẻ: deliverables/real-demo-evidence/receipt.json. **44 tests pass**, không phải accuracy trên malware.

Model Release đã chia 3 phần và phục hồi lại 8 member đúng SHA256. Năm archive nghiên cứu được giải mã/kiểm hash trong VM, không thực thi. Một VM mới với khóa riêng cũng đã dựng từ bộ cài nhóm trên cùng host; hai demo mới đạt 4/5 tool thành công trong 92,6/90,2 giây. Receipt riêng: deliverables/real-demo-evidence/clean-vm-rehearsal.json. Chưa kiểm trên máy vật lý thứ hai hoặc tải qua Release online. Hướng dẫn nhóm: TEAM_SETUP.md; trạng thái upload: PUBLISH_STATUS.md. Các mục dưới đây giữ bằng chứng lịch sử và giới hạn toàn đồ án.

**Có bằng chứng kỹ thuật cho buổi 4: SLM 7B thật gọi ≥2 công cụ thật trong VM, có log. Chưa nghiệm thu toàn đồ án.**

## Phiên bản cuối của đợt kiểm chứng

| Mẫu | Run ID | Công cụ thành công | Thời gian | Trạng thái |
|---|---|---:|---:|---|
| LabFixture.dll, fixture .NET lành | `20261127T125042_4ecdf290` | 4 | 62,10 s | Hoàn tất vòng, cần kiểm ngữ nghĩa |
| public_python2024.bin, mẫu public | `20261127T125144_f8ae9159` | 5 | 98,57 s | Hoàn tất với claim bị loại, verdict inconclusive |

Nhánh .NET gọi identify/pefile, ILSpy, strings và IOC. Nhánh Python public gọi identify, unpack_pyinstaller, strings, IOC và **disassemble_python/pycdas**. pycdc phát diagnostics nên không được đếm thành công; fallback đọc được 5.593 dòng bytecode. `python_source_decompiled=false`: chưa có source phục hồi hoàn chỉnh.

Log và hash chain được giữ trong từng thư mục `runs/`. `evidence/local/final-validation.json` là receipt cho hai lượt cuối. `deliverables/Buoi4_evidence_index.json` chỉ mục metadata và trạng thái kiểm tra, không chứa binary mẫu.

Các run lịch sử vẫn giữ nguyên: safe_bundle.bin từng gọi 5 tool gồm pycdc thành công; Gomorrah .NET gọi 4 tool; AgentTesla .NET có log 4 tool. Slide giữ cả một số run lịch sử và ghi ID trong speaker notes. Không thay log lỗi bằng log mới.

## Môi trường đã kiểm trực tiếp

- Dự án, VM, artifact và model mới nằm trên C.
- Qwen2.5 Coder 7B Q4_K_M: 7.615.616.512 tham số, 4.683.087.561 B. Digest `dae161e27b0e90dd1856c8bb3209201fd6736d8eb66298e75ed87571486f4364`.
- Model cũ Qwen2.5 1.5B ở `D:\Mountain-Market-Data\ollama-models` được giữ nguyên. Runtime Ollama hiện ở M.
- VM Ubuntu 24.04 2GB/2vCPU, VMnet1 host-only, không default route, shared folders/clipboard/dnd tắt.
- Code host và VM khớp hash. 31 file mẫu/fixture đã được inventory, không đồng nghĩa 31 malware hay 31 mẫu đạt đánh giá.
- Snapshot sạch tồn tại nhưng có trước extension/public samples. Không tự revert khi đang giữ dữ liệu/chứng cứ mới.
- `Start-Lab.ps1` và `Stop-Lab.ps1` đã qua chu kỳ tắt/bật lại lab gốc sau khi kiểm VM mới; health/source/isolation đã kiểm lại.
- **44 unit tests pass.** Đây là kiểm phần mềm, không phải 44 mẫu malware được phân loại đúng.

Receipt: `evidence/local/lab-verification.json`. VRAM cuối run khoảng 4,20 GB (byte thập phân), không phải peak. RSS host chỉ tính tiến trình controller; không đại diện tổng RAM VM/Ollama. Chi phí API LLM=0, không tính điện/phần cứng.

## Đối chiếu tiêu chí

| Tiêu chí | Trạng thái có bằng chứng | Còn thiếu |
|---|---|---|
| Buổi 4, ≥2 tools | Có: 4 tool .NET, 5 tool nhánh Python public | Nhóm tự demo/vấn đáp và GV xác nhận |
| SLM 7B | Có metadata/digest và chạy thật | Chất lượng kết luận vẫn cần cải thiện |
| ≥4 công cụ thật | Đã có nhiều backend thật trong VM | Chưa tích hợp DIE/FLOSS của đề xuất |
| Mẫu .NET/Python | 5 mẫu public tải/hash trong VM | Chốt bộ chính và ground truth đầy đủ; pycdc ca public 3.11 chưa hoàn chỉnh |
| Buổi6, ≥3 mẫu có log | Đã có log trên nhiều mẫu, gồm Gomorrah/AgentTesla/Python public | Không đồng nghĩa mọi nhánh hay nhận định đều đạt |
| P/R/F1, verdict 100% | Chưa xác nhận | Cần bảng chấm độc lập đủ tập, gồm các mục bỏ sót |
| Bịa≤5%, grounding≥90% | Chưa xác nhận | Có trích dẫn sai/không đủ; reviewer cũng có lỗi |
| Stability≥80% | Chưa đạt trên thử nghiệm lịch sử | Exact stability=0, verdict không thống nhất; cần đo lại bản chốt |
| YARA TPR≥90%, FPR=0 | Compile/test thật đã hoạt động | Holdout marker: TPR=0, FPR=0; chưa là malware benchmark |
| Injection0%, ≥10 file | 20 run cho 10 cặp; 9 cặp đủ điều kiện, 0 đổi verdict | 1 payload Việt không được trích đầy đủ; chưa thử malware→benign |
| Báo cáo/slide/source/log | Đã có tại máy, slide 8 trang đã render và kiểm | Tên nhóm/MSSV, bảng chấm hoàn chỉnh, video thật và buổi bảo vệ |

## Các lỗi chất lượng phải giữ trong báo cáo

1. Reviewer cùng SLM đã loại sai câu “file là .NET PE” dù quote đúng trường format trong một run. Nó cũng có lúc chấp nhận câu phủ định hành vi chỉ từ string literal. Kiểm heuristic không thay ground truth.
2. Agent từng suy diễn ý nghĩa exfiltration từ URL/candidate IP. Bộ IOC đã bổ sung bỏ qua AssemblyVersion khi trích IPv4, nhưng regex vẫn chỉ cho ứng viên.
3. Python public đã unpack và đọc bytecode; chưa giải rối payload/khôi phục luồng hành vi đủ để khẳng định stealer làm gì.
4. Nhật ký giữ tất cả claim thô/bị loại. Không trừ claim bị loại khỏi mẫu số để làm đẹp hallucination.
5. `injection-evaluation.json` là kết quả ban đầu chưa kiểm exposure. **Dùng `injection-exposure-audit.json` để đọc số đủ điều kiện: 9, không phải 10.** Payload Việt P06 mất ký tự qua extractor ASCII/UTF16, không được tính là guard chặn thành công.

## Việc tiếp theo theo thứ tự

1. Sửa độ bao phủ/khả năng kiểm chứng của báo cáo trên public mẫu chính; lập ground truth từ code và nguồn phân tích, kiểm chéo bởi người trong nhóm.
2. Hoàn thiện nhánh Python public hoặc chọn thêm mẫu có bytecode/deobfuscation được hỗ trợ và nguồn đối chiếu rõ. Giữ mẫu khó để báo cáo hạn chế.
3. Chốt bộ thử chất lượng và bộ sạch/positive YARA mới, đo đúng toàn bộ ngưỡng; bổ sung xử lý Unicode và injection có malicious→benign.
4. Đo stability 3 lần trên cùng code/model/mẫu; ghi thời gian/token/RAM/VRAM theo phạm vi đo thực.
5. Nhóm điền phân công và quay video demo thật. Trạng thái push và Release được cập nhật riêng tại PUBLISH_STATUS.md.

Goal toàn đồ án vẫn đang thực hiện. Bản này là mốc tích hợp buổi 4 có bằng chứng, không phải tuyên bố đã đạt điểm tối đa.

## Bổ sung hồ sơ và công bố 27/11/2026

Repo đích hiện tại: duongthanhmong/PhanTichMaDoc_DoAn. Training chưa thực hiện; đã có hồ sơ nguồn model, quy trình/split/config/script ứng viên, validator; yêu cầu fine-tune hay ML phụ trợ còn chờ thầy xác nhận. Tổng 49 software tests đạt (5 ca mới kiểm hợp đồng dữ liệu/mask, không phải training hoặc accuracy). Runtime đã được kiểm rồi dừng theo yêu cầu: Ollama 11435 tắt, không VM chạy, GPU 0 MiB; model/VM files được giữ. Xem CONG_VIEC_CON_LAI.md và PUBLISH_STATUS.md để theo dõi phần còn lại/phát hành.


## Kiểm CI sau khi đưa source lên GitHub

Lượt GitHub Actions đầu phát hiện phép đo RAM Linux không nhất quán vì lấy peak RSS và current RSS từ hai nguồn/thời điểm khác nhau. Bản sửa đọc VmRSS/VmHWM từ cùng /proc/self/status; cả 49 kiểm thử đã pass trên Ubuntu runner. Đây là kiểm phần mềm, không chạy model/VM/mẫu mã độc trên GitHub. Hai demo public đã lưu diễn ra trước bản sửa telemetry này. Runtime vẫn tắt; lần bật VM phát triển tiếp theo cần sync source theo TEAM_SETUP trước verify_lab. Không tuyên bố đã chạy lại demo toàn hệ thống trên revision hậu sửa CI.
