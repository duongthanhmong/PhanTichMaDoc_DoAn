# Trạng thái phát hành

Repo được nhóm chỉ định: https://github.com/duongthanhmong/PhanTichMaDoc_DoAn (public). Source nằm ngay ở root. Tài khoản người dùng có quyền quản trị; không thêm AI/co-author/collaborator.

Release: buoi4-real-demo-20261127. Đợt phát hành gồm 10 asset: 3 phần model,5 archive mẫu mã hóa,2 manifest, tổng 4.723.303.595byte. SHA256 khóa tại config/release-assets.lock.json. Upload được giữ draft đến khi kiểm đủ size/digest trên GitHub; receipt công bố bổ sung sau xác minh.

Model đã phục hồi 8 member đúng hash; 5 mẫu đã giải mã/kiểm hash trong VM; hai demo thật đã chạy lại trên lab gốc và VM mới. Chi tiết ở deliverables/real-demo-evidence. Không thực thi mẫu. Chưa kiểm máy vật lý thứ hai.

Bản này chỉ đạt bằng chứng tích hợp buổi 4. Chưa fine-tune; các metric cuối môn còn mở. Đọc STATUS, training/README và CONG_VIEC_CON_LAI.

Khóa cá nhân, seed/VM chứa khóa và raw logs không đưa lên Git/Release. Runtime đã dừng theo yêu cầu; file model/VM giữ cục bộ. Sau khi clone, mỗi thành viên dựng khóa/VM riêng theo TEAM_SETUP.
