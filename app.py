"""Ứng dụng desktop (Windows/macOS) — GUI tkinter, dùng lõi src.lab."""
import tkinter as tk
from tkinter import messagebox
from src.lab import ChannelDay, Lab
FIELDS=[("ch","Kênh","shopee"),("rev","Doanh thu đã đối soát (đ, trống=chưa lấy được)","300000"),
("pen","Chưa đối soát (đ)","90000"),("cost","Chi phí (đ)","50000"),("hours","Giờ công","2"),
("clicks","Click (trống=chưa lấy được)",""),("orders","Đơn (trống=chưa lấy được)","")]
def main():
    root=tk.Tk(); root.title("Affiliate Profit Lab"); root.geometry("520x700")
    entries={}
    for key,label,default in FIELDS:
        tk.Label(root,text=label,anchor="w").pack(fill="x",padx=16,pady=(10,0))
        e=tk.Entry(root); e.insert(0,default); e.pack(fill="x",padx=16); entries[key]=e
    out=tk.Text(root,height=10); out.pack(fill="both",expand=True,padx=16,pady=12)
    def num(k):
        v=entries[k].get().strip(); return None if v=="" else float(v)
    def calc():
        try:
            lab=Lab(); lab.add(ChannelDay(entries["ch"].get().strip() or "kenh","2026-12-21",
                revenue=num("rev"),pending=num("pen"),cost=num("cost"),hours=num("hours"),
                clicks=None if num("clicks") is None else int(num("clicks")),
                orders=None if num("orders") is None else int(num("orders"))))
            r=lab.records[0]
            text=(f"Lãi ròng: {r.net_profit()}\nLãi/giờ: {r.profit_per_hour()}\n"
                  f"Chuyển đổi: {r.conversion_rate()}\n\n{lab.morning_report()}")
        except Exception as e:
            messagebox.showerror("Lỗi nhập liệu",str(e)); return
        out.delete("1.0","end"); out.insert("end",text)
    tk.Button(root,text="Tính lãi + báo cáo sáng",command=calc,height=2).pack(fill="x",padx=16,pady=(0,16))
    calc(); root.mainloop()
if __name__=="__main__": main()
