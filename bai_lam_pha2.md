# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 10
- **Họ tên:** Nguyễn Trường Vũ
- **Lớp:** CNTT2
- **Link repository:** https://github.com/TruongVu2511/HN_KS25_CNTT2_CTDL-GT_H01.git
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):** ChatGPT
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:** https://chatgpt.com/share/6b2393c6-171c-83ec-8090-2ca84f8b6d8c

## 4.6. Máy rời hàng chờ

> Chấm trực tiếp trên file phonedoc/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file phonedoc/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py

```text
(Dán toàn bộ kết quả vào đây – xoá dòng này)

```

| Trường hợp | Đúng/Sai so với Mục 4.6 | Nếu Sai: chỗ sai |
|---|---|---|
| TH1. Hàng rỗng |Đúng | |
| TH2. Hàng chỉ có 1 máy, máy đó rời hàng |Đúng | |
| TH3. Máy cuối rời hàng, sau đó thêm 1 máy mới |Đúng | |
| TH4. Mã bảo hành không có trong hàng |Đúng | |

### b) Độ phức tạp của roi_hang

| Bước | Độ phức tạp (xấu nhất) | Lý do (một câu) |
|---|---|---|
| Tìm node có giá trị value |O(n) |Dùng vòng lặp while để tìm |
| Gỡ node khỏi hàng (đã biết node đó và node đứng trước) |O(1) |Chỉ nối 2 node trước và sau, bỏ qua node hiện tại để xóa |

Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?
Có , vì khi dùng danh sách liên kết đôi , khi gỡ node khỏi hàng không cần phải dịch các node khác