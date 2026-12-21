"""Phòng thí nghiệm lợi nhuận affiliate — code gốc, thư viện chuẩn.

Nguyên tắc dữ liệu trung thực:
- Không lấy được số thì để None ("chưa lấy được"), tuyệt đối không ghi 0.
- Tiền chưa đối soát tách riêng, không tính vào lãi ròng đã chốt.
- Chỉ tính lãi ròng và lãi/giờ khi đủ số.
"""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ChannelDay:
    channel: str
    date: str                       # YYYY-MM-DD
    revenue: float | None = None    # hoa hồng đã đối soát
    pending: float | None = None    # chưa đối soát
    cost: float | None = None       # chi phí (quảng cáo, mẫu, công cụ)
    hours: float | None = None      # giờ công bỏ ra
    clicks: int | None = None
    orders: int | None = None

    def net_profit(self) -> float | None:
        if self.revenue is None or self.cost is None:
            return None
        return round(self.revenue - self.cost, 2)

    def profit_per_hour(self) -> float | None:
        net = self.net_profit()
        if net is None or not self.hours:
            return None
        return round(net / self.hours, 2)

    def conversion_rate(self) -> float | None:
        if not self.clicks or self.orders is None:
            return None
        return round(self.orders / self.clicks * 100, 2)


def _fmt(v, suffix=""):
    return "chưa lấy được" if v is None else f"{v:,.0f}{suffix}"


@dataclass
class Lab:
    records: list[ChannelDay] = field(default_factory=list)

    def add(self, record: ChannelDay) -> None:
        for name in ("revenue", "pending", "cost", "hours"):
            v = getattr(record, name)
            if v is not None and v < 0:
                raise ValueError(f"{name} không được âm")
        self.records.append(record)

    def by_channel(self, channel: str) -> list[ChannelDay]:
        return [r for r in self.records if r.channel == channel]

    def total_net(self) -> float | None:
        nets = [r.net_profit() for r in self.records]
        known = [n for n in nets if n is not None]
        return round(sum(known), 2) if known else None

    def total_pending(self) -> float | None:
        vals = [r.pending for r in self.records if r.pending is not None]
        return round(sum(vals), 2) if vals else None

    def best_channel(self) -> str | None:
        """Kênh lãi/giờ cao nhất — chỉ xét kênh đủ số, tiền thật."""
        best, best_val = None, None
        channels = {r.channel for r in self.records}
        for ch in channels:
            recs = self.by_channel(ch)
            nets = [r.net_profit() for r in recs if r.net_profit() is not None]
            hours = sum(r.hours or 0 for r in recs)
            if nets and hours > 0:
                val = sum(nets) / hours
                if best_val is None or val > best_val:
                    best, best_val = ch, val
        return best

    def morning_report(self) -> str:
        """Báo cáo sáng 4 câu: tiền từ đâu, kênh nào tăng, rủi ro, việc hôm nay."""
        total, pending, best = self.total_net(), self.total_pending(), self.best_channel()
        missing = sorted({r.channel for r in self.records if r.revenue is None})
        lines = [
            f"1. Tiền lãi ròng đã đối soát: {_fmt(total, 'đ')}; chưa đối soát: {_fmt(pending, 'đ')}.",
            f"2. Kênh hiệu quả nhất theo lãi/giờ: {best or 'chưa đủ số để kết luận'}.",
            f"3. Rủi ro/thiếu số: {', '.join(missing) if missing else 'không có kênh thiếu số'}.",
            "4. Việc hôm nay: chỉ nhân rộng kênh có tiền thật; kênh chưa có số thì lấy số trước.",
        ]
        return "\n".join(lines)
