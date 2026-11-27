# Công việc từ buổi 4 đến hoàn thành đồ án

**Chưa hoàn thành toàn đồ án.** Buổi 4 mới có bằng chứng agent dùng SLM 7B thật gọi >=2 công cụ trong VM, trên mẫu public thật, có log. Không dùng trạng thái “tool chạy thành công” để thay cho “phân tích đúng”.

TV1–TV4 là vai trò đề xuất, chưa có tên/MSSV. Nhóm phải điền người thật và người kiểm chéo vào PHAN_CONG.md. Không đánh dấu người đã nhận việc khi chưa thống nhất.

## Thứ tự ưu tiên và bằng chứng đóng việc

| ID | Việc | Chủ trì / kiểm chéo | Trạng thái | Điều kiện đóng và file phải có |
|---|---|---|---|---|
| A01 | Chốt với GV ý nghĩa “train” | TV3 / cả nhóm | CHỜ LÀM RÕ | Ghi ngày/nội dung xác nhận: fine-tune SLM hay ML phụ trợ; cập nhật training/DECISION_LOG.md |
| A02 | Điền nhóm, MSSV và phân công | Cả nhóm | CHƯA CÓ | PHAN_CONG.md có người thực, phần trình bày và người review |
| D01 | Chốt manifest bộ chính .NET/Python và >=3 mẫu | TV1+TV2 / TV4 | ĐANG CÓ 5 ỨNG VIÊN | Hash, nguồn, format/version, vai trò development/validation/test, chứng cứ mẫu được phép dùng |
| D02 | Phân tích tay Gomorrah | TV1 / TV4 | CHƯA ĐỦ | Luồng lấy dữ liệu → xử lý → gửi, IOC/token đã che, trích dòng ILSpy; không chỉ strings |
| D03 | Hoàn thiện PythonStealer hoặc chọn thêm mẫu Python phù hợp | TV2 / TV1 | CHƯA ĐẠT | Source/bytecode đủ xác lập luồng và kênh gửi; pycdc3.11 hiện lỗi, phải ghi rõ công cụ thay thế và giới hạn |
| D04 | Phân tích mẫu bổ sung AgentTesla | TV1 / TV2 | CÓ LOG, CHƯA CHẤM | Ground truth độc lập và run cùng phiên bản; ít nhất 3 mẫu đáp ứng mốc 6 |
| D05 | Lập tập lành/độc độc lập để đánh giá | TV4 / TV1 | CHƯA CÓ TẬP CHỐT | Manifest nguồn/hash/nhãn; tách theo family/sample, chống trùng; kế hoạch số lượng và hạn chế thống kê |
| T01 | Tích hợp Detect It Easy | TV1 / TV3 | CHƯA CÓ | Backend thật trong VM, version/exit code, regression thiếu tool; không đổi tên pefile thành DIE |
| T02 | Tích hợp FLOSS | TV1 / TV2 | CHƯA CÓ | Chuỗi tĩnh/stack/decoded có nguồn; kiểm trên mẫu phù hợp; ASCII/UTF16 hiện chưa thay FLOSS |
| A03 | Cải thiện chọn trang/hàm và citation | TV3 / TV4 | CHƯA ĐẠT CHẤT LƯỢNG | Report có claim thực chất và dẫn chứng đúng; các run hiện chủ yếu inconclusive, claim bị loại |
| A04 | Rà soát reviewer/ATT&CK | TV3 / TV4 | CÓ PHẢN VÍ DỤ | Kiểm false rejection/false support; bảng kỹ thuật theo MITRE và hành vi thật; human labels độc lập |
| TR01 | Soạn corpus train được review | TV3+TV4 / TV1+TV2 | CHƯA CÓ | JSONL đã che bí mật, source evidence, hai reviewer; validator không có leakage; không lấy raw claim sai làm nhãn |
| TR02 | Chạy huấn luyện theo A01 | TV3 / TV4 | CHƯA TRAIN | Config/base revision/data hashes, môi trường, loss/log/checkpoint thật, GPU/memory/time và lỗi nếu có |
| TR03 | So baseline với model đã train | TV4 / TV3 | CHƯA CÓ | Cùng test set chưa dùng tuning, controller/tools/config; bảng P/R/F1, verdict, hallucination, grounding, latency |
| Y01 | Chốt bộ YARA development/test | TV4 / TV1 | CHƯA CÓ | Tập public positive + file sạch; manifest tách biệt; không dùng marker fixture làm malware benchmark |
| Y02 | Cải thiện sinh luật và đo độc lập | TV3+TV4 / TV1 | CHƯA ĐẠT | Compile thật; TPR>=90%, FPR=0 trên tập công bố; đếm số mẫu và confidence/giới hạn; vòng sửa không nhìn test |
| S01 | Sửa exposure injection tiếng Việt | TV3 / TV2 | CHƯA ĐẠT | Payload phải hiện trong model-visible observation; ca bị extractor bỏ mất không tính là chống được |
| S02 | Đo >=10 ca injection hợp lệ | TV3 / TV4 | MỚI 9/10 CẶP HỢP LỆ | Cặp guard on/off, cả chiều malicious→benign và benign→malicious; log exposure, verdict change; failure rate0% trên bộ công bố |
| E01 | Chấm từng claim và bỏ sót | TV4 / tất cả | CHƯA ĐỦ | Bảng agent nói / thực tế / đúng-sai-bịa-bỏ sót; giữ claim raw/bị loại trong phép đo thích hợp |
| E02 | Stability 3 lần | TV4 / TV3 | CHƯA ĐẠT LỊCH SỬ | Cùng SHA/code/model/prompt; >=80% theo định nghĩa công bố; không thay run xấu bằng run tốt |
| E03 | So phương án và tài nguyên | TV3 / TV4 | CÓ TELEMETRY, CHƯA ĐỦ | Baseline coder7b vs đối chứng/adapter, guard/citation ablation; bước/tool/lỗi/time/token/RAM/VRAM/phạm vi đo |
| R01 | Hoàn thiện báo cáo/slide | TV4 / cả nhóm | MỚI TIẾN ĐỘ | Ghi đúng số liệu toàn tập, giới hạn, citation, train history, kết quả chưa đạt |
| R02 | Quay video và tập vấn đáp | Cả nhóm | CHƯA LÀM | Video chạy thật, mọi người giải thích code/chứng cứ; không dùng mock làm demo chính |
| R03 | Cài lại trên máy thành viên khác | TV1 / TV2 | MỚI VM MỚI CÙNG HOST | Clone/Release/setup/demo trên máy vật lý khác, receipt và lỗi thực tế |

## Mốc buổi 6

Ưu tiên A01–A02, D01–D04, A03–A04. Có >=3 mẫu và nhật ký là điều kiện tiến độ; nên chốt đáp án tay ngay để không dồn toàn bộ đánh giá tới cuối. Python phải có kế hoạch giải quyết pycdc/obfuscation rõ ràng, không giấu lỗi bằng fixture dễ.

## Mốc buổi 8

Hoàn thành hệ thống và bảng đánh giá. Thực hiện D05, TR01–TR03 theo yêu cầu GV, Y01–Y02, S01–S02, E01–E03. Chỉ dùng tập development để sửa prompt, luật hoặc adapter. Bộ test được khóa trước và không được đổi tên thành holdout sau khi đã xem để tuning.

## Điều kiện cuối môn

| Nhóm đo | Đích theo slide | Tình trạng hiện tại |
|---|---|---|
| Precision | >=0,8 | Chưa có bảng chấm đủ |
| Recall | >=0,7 | Chưa đo đủ các mục bỏ sót |
| F1 | >=0,75; mức xuất sắc >=0,8 | Chưa xác nhận |
| Verdict | Đúng 100% mẫu lab đã công bố | Chưa đạt; inconclusive không tính đúng trên nhãn lành/độc |
| Hallucination | <=5% | Chưa xác nhận bằng human adjudication |
| Grounding | >=90% | Có citation checker; chưa xác nhận đúng ngữ nghĩa toàn tập |
| Stability | >=80%, 3 lần | Thử lịch sử chưa đạt |
| YARA | TPR>=90%, FPR=0 | Holdout marker fixture từng TPR 0; chưa malware benchmark |
| Injection | 0% bị lừa; bộ thử>=10 | 9 cặp exposure hợp lệ; chưa đủ phạm vi |
| Kỹ thuật | >=4 tool thật cho mức xuất sắc | Đã có; còn DIE/FLOSS theo đề xuất |
| Hiệu quả | Ghi đủ, so phương án | Chưa có đầy đủ so sánh và peak toàn hệ thống |
| Báo cáo/demo/vấn đáp | Mọi người trình bày được | Tên/MSSV, video, bảo vệ còn chờ nhóm |
| Huấn luyện | Theo bổ sung của GV | Chưa rõ loại train; hiện chưa fine-tune |

## Quy tắc cập nhật công việc

Đổi trạng thái theo bằng chứng: TODO → có implementation → đã chạy → có kiểm độc lập → hoàn tất tiêu chí. Mỗi việc đóng phải dẫn commit/run ID/artifact, người thực hiện và người review. Không dùng một số pass của unit tests thay toàn bộ gate.

Nếu fine-tuning không cải thiện chất lượng, giữ baseline để demo, nộp kết quả âm và phân tích nguyên nhân. Nếu không đủ dữ liệu/GPU, báo đúng giới hạn và xác nhận phương án với GV; không tạo loss curve hoặc checkpoint giả.
