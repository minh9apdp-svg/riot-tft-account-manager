import csv
import secrets
import string
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import webbrowser
from datetime import datetime

APP_TITLE = "Riot TFT Account Manager"
SIGNUP_URL = "https://account.riotgames.com/"

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(APP_TITLE)
        self.geometry("940x650")
        self.minsize(820, 560)
        self.configure(bg="#10121c")
        self.rows = []
        self._style()
        self._build()
        self._refresh()

    def _style(self):
        style = ttk.Style(self)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TFrame", background="#10121c")
        style.configure("Panel.TFrame", background="#191d2b")
        style.configure("TLabel", background="#10121c", foreground="#e8eaff", font=("Segoe UI", 10))
        style.configure("Title.TLabel", font=("Segoe UI", 20, "bold"), foreground="#79e7ff")
        style.configure("Sub.TLabel", foreground="#aab2d5")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=8)
        style.configure("Accent.TButton", background="#6547d8", foreground="white")
        style.map("Accent.TButton", background=[("active", "#8067ed")])
        style.configure("Treeview", background="#191d2b", fieldbackground="#191d2b",
                         foreground="#e8eaff", rowheight=27, bordercolor="#343a55")
        style.configure("Treeview.Heading", background="#292f45", foreground="#79e7ff",
                        font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", "#454078")])

    def _build(self):
        root = ttk.Frame(self, padding=18)
        root.pack(fill="both", expand=True)

        ttk.Label(root, text="RIOT TFT ACCOUNT MANAGER", style="Title.TLabel").pack(anchor="w")
        ttk.Label(root, text="Local account organizer • Windows 10 • Cyberpunk interface",
                  style="Sub.TLabel").pack(anchor="w", pady=(2, 14))

        warning = tk.Label(root,
            text="Lưu ý: Công cụ không tự tạo tài khoản hàng loạt, không tự điền/submit biểu mẫu và không vượt CAPTCHA. "
                 "Hãy đăng ký trực tiếp với Riot; chỉ lưu tài khoản bạn sở hữu.",
            bg="#30251d", fg="#ffd59a", padx=12, pady=10, wraplength=870, justify="left")
        warning.pack(fill="x", pady=(0, 14))

        panel = ttk.Frame(root, style="Panel.TFrame", padding=14)
        panel.pack(fill="x")
        tk.Label(panel, text="THÔNG TIN TÀI KHOẢN", bg="#191d2b", fg="#79e7ff",
                 font=("Segoe UI", 11, "bold")).grid(row=0, column=0, columnspan=4, sticky="w", pady=(0, 10))

        self.email = tk.StringVar()
        self.username = tk.StringVar()
        self.password = tk.StringVar()
        self.status = tk.StringVar(value="Chưa đăng ký")

        self._field(panel, "Email", self.email, 1, 0, 2)
        self._field(panel, "Riot ID / tên đăng nhập", self.username, 1, 2, 2)
        self._field(panel, "Mật khẩu", self.password, 3, 0, 2)
        ttk.Label(panel, text="Trạng thái").grid(row=3, column=2, sticky="w", padx=(10, 4), pady=5)
        status_box = ttk.Combobox(panel, textvariable=self.status,
                                  values=["Chưa đăng ký", "Đã đăng ký", "Cần xác minh", "Không sử dụng"],
                                  state="readonly", width=25)
        status_box.grid(row=3, column=3, sticky="ew", padx=4, pady=5)
        for c in range(4):
            panel.columnconfigure(c, weight=1)

        actions = ttk.Frame(root)
        actions.pack(fill="x", pady=12)
        ttk.Button(actions, text="Mở trang Riot", style="Accent.TButton",
                   command=lambda: webbrowser.open(SIGNUP_URL)).pack(side="left", padx=(0, 7))
        ttk.Button(actions, text="Tạo mật khẩu mạnh", command=self._generate_password).pack(side="left", padx=7)
        ttk.Button(actions, text="Lưu tài khoản", command=self._add).pack(side="left", padx=7)
        ttk.Button(actions, text="Xóa mục chọn", command=self._delete).pack(side="left", padx=7)
        ttk.Button(actions, text="Xuất CSV", command=self._export).pack(side="right", padx=7)
        ttk.Button(actions, text="Nhập CSV", command=self._import).pack(side="right", padx=7)

        table_frame = ttk.Frame(root)
        table_frame.pack(fill="both", expand=True)
        cols = ("email", "username", "status", "created")
        self.table = ttk.Treeview(table_frame, columns=cols, show="headings")
        for col, title, width in [
            ("email", "EMAIL", 260), ("username", "RIOT ID / USERNAME", 230),
            ("status", "TRẠNG THÁI", 160), ("created", "NGÀY THÊM", 160)
        ]:
            self.table.heading(col, text=title)
            self.table.column(col, width=width, anchor="w")
        self.table.pack(side="left", fill="both", expand=True)
        scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        scroll.pack(side="right", fill="y")
        self.table.configure(yscrollcommand=scroll.set)

        footer = ttk.Frame(root)
        footer.pack(fill="x", pady=(10, 0))
        self.count_label = ttk.Label(footer, text="0 tài khoản trong danh sách", style="Sub.TLabel")
        self.count_label.pack(side="left")
        ttk.Label(footer, text="Dữ liệu chỉ lưu khi bạn xuất CSV.",
                  style="Sub.TLabel").pack(side="right")

    def _field(self, parent, label, var, row, col, span=1):
        ttk.Label(parent, text=label).grid(row=row, column=col, sticky="w", padx=4, pady=5)
        entry = ttk.Entry(parent, textvariable=var, show="*" if label == "Mật khẩu" else "")
        entry.grid(row=row+1, column=col, columnspan=span, sticky="ew", padx=4, pady=(0, 5))

    def _generate_password(self):
        alphabet = string.ascii_letters + string.digits + "!@#$%_-"
        value = "".join(secrets.choice(alphabet) for _ in range(18))
        self.password.set(value)
        messagebox.showinfo("Mật khẩu", "Đã tạo mật khẩu ngẫu nhiên. Hãy lưu an toàn và không dùng lại mật khẩu.")

    def _add(self):
        email = self.email.get().strip()
        username = self.username.get().strip()
        password = self.password.get()
        if not email or not username or not password:
            messagebox.showwarning("Thiếu thông tin", "Nhập email, Riot ID/tên đăng nhập và mật khẩu trước khi lưu.")
            return
        if any(r["email"].lower() == email.lower() for r in self.rows):
            messagebox.showwarning("Trùng email", "Email này đã có trong danh sách.")
            return
        self.rows.append({
            "email": email, "username": username, "password": password,
            "status": self.status.get(), "created": datetime.now().strftime("%Y-%m-%d %H:%M")
        })
        self.email.set(""); self.username.set(""); self.password.set("")
        self.status.set("Chưa đăng ký")
        self._refresh()

    def _delete(self):
        selected = self.table.selection()
        if not selected:
            return
        indexes = sorted((self.table.index(i) for i in selected), reverse=True)
        for idx in indexes:
            if 0 <= idx < len(self.rows):
                del self.rows[idx]
        self._refresh()

    def _refresh(self):
        for item in self.table.get_children():
            self.table.delete(item)
        for r in self.rows:
            self.table.insert("", "end", values=(r["email"], r["username"], r["status"], r["created"]))
        self.count_label.config(text=f"{len(self.rows)} tài khoản trong danh sách")

    def _export(self):
        if not self.rows:
            messagebox.showinfo("Chưa có dữ liệu", "Danh sách đang trống.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".csv",
            filetypes=[("CSV", "*.csv")], initialfile="riot_accounts.csv")
        if not path:
            return
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=["email", "username", "password", "status", "created"])
            writer.writeheader()
            writer.writerows(self.rows)
        messagebox.showinfo("Hoàn tất", f"Đã xuất {len(self.rows)} mục.")

    def _import(self):
        path = filedialog.askopenfilename(filetypes=[("CSV", "*.csv")])
        if not path:
            return
        added = 0
        try:
            with open(path, newline="", encoding="utf-8-sig") as f:
                for r in csv.DictReader(f):
                    email = (r.get("email") or "").strip()
                    if not email or any(x["email"].lower() == email.lower() for x in self.rows):
                        continue
                    self.rows.append({
                        "email": email, "username": (r.get("username") or "").strip(),
                        "password": r.get("password") or "", "status": r.get("status") or "Chưa đăng ký",
                        "created": r.get("created") or datetime.now().strftime("%Y-%m-%d %H:%M")
                    })
                    added += 1
            self._refresh()
            messagebox.showinfo("Đã nhập", f"Đã thêm {added} mục.")
        except Exception as e:
            messagebox.showerror("Lỗi nhập CSV", str(e))

if __name__ == "__main__":
    App().mainloop()
