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
