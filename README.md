# Affiliate Profit Lab

Lõi tính toán cho phòng thí nghiệm kiếm tiền affiliate đa kênh (Shopee, TikTok Shop, YouTube, Facebook, Telegram...) — viết gốc bằng Python, chỉ dùng thư viện chuẩn.

## Nguyên tắc dữ liệu
- **Không lấy được số thì ghi "chưa lấy được"** (`None`), tuyệt đối không ghi 0 — 0 thật và chưa biết là hai chuyện khác nhau.
- **Tiền chưa đối soát tách riêng**, không tính vào lãi ròng đã chốt.
- Chỉ tính **lãi ròng** và **lãi ròng/giờ** khi đủ số; thiếu số thì trả `None`.
- Chỉ nhân rộng kênh có tiền thật.

## Tính năng
- `ChannelDay`: số liệu một kênh trong một ngày (doanh thu, chờ đối soát, chi phí, giờ công, click, đơn).
- Lãi ròng, lãi/giờ, tỷ lệ chuyển đổi.
- `Lab.best_channel()`: kênh lãi/giờ cao nhất trong các kênh đủ số.
- `Lab.morning_report()`: báo cáo sáng 4 câu — tiền từ đâu, kênh nào hiệu quả, rủi ro/thiếu số, việc hôm nay.

## Ví dụ
```python
from src.lab import ChannelDay, Lab

lab = Lab()
lab.add(ChannelDay("shopee", "2026-12-21", revenue=300_000, cost=50_000, hours=2, pending=90_000))
lab.add(ChannelDay("tiktok", "2026-12-21"))  # chưa lấy được số
print(lab.morning_report())
```

## Kiểm thử
```bash
python3 -m unittest discover -s tests -v
```

## Giấy phép
MIT — xem file LICENSE.

## Tải ứng dụng (Windows / macOS / Android / iOS)
- **Windows**: file `affiliate-profit-lab-windows.exe` trong [Releases](https://github.com/Nien7979/affiliate-profit-lab/releases) — chạy trực tiếp.
- **macOS** (Apple Silicon): `affiliate-profit-lab-macos.zip` trong Releases — giải nén, chuột phải app → Mở lần đầu.
- **Android**: `affiliate-profit-lab-android.apk` trong Releases — cài trực tiếp.
- **iOS/iPhone**: mở https://nien7979.github.io/affiliate-profit-lab/ bằng Safari → Chia sẻ → **Thêm vào Màn hình chính** (PWA chạy offline). Không có IPA cài trực tiếp vì Apple yêu cầu ký bằng tài khoản Apple Developer trả phí.
- Chạy từ mã nguồn: `python3 app.py` (GUI) hoặc xem thư mục `web/` (PWA).
