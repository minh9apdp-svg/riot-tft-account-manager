import csv
import secrets
import string
import threading
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sync_playwright = None

RIOT_SIGNUP_URL = "https://authenticate.riotgames.com/"

class RiotHelper:
    def __init__(self, root):
        self.root = root
        self.root.title("RIOT GAMING | Registration Helper")
        self.root.geometry("760x590")
        self.root.minsize(700, 540)
        self.root.configure(bg="#101010")
        self.browser = None
        self.context = None
        self.page = None
        self.username = tk.StringVar()
        self.password = tk.StringVar()
        self.status = tk.StringVar(value="Sẵn sàng — mỗi lần chỉ hỗ trợ một lượt đăng ký.")
        self._style()
        self._ui()

    def _style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TButton", font=("Segoe UI", 10, "bold"), padding=9,
                        background="#d9272e", foreground="white", borderwidth=0)
        style.map("TButton", background=[("active", "#f04449"), ("disabled", "#555555")])
        style.configure("Secondary.TButton", background="#292929", foreground="white")
        style.map("Secondary.TButton", background=[("active", "#414141")])
        style.configure("TEntry", padding=9, fieldbackground="#202020", foreground="white")
        style.configure("TLabel", background="#101010", foreground="#eeeeee", font=("Segoe UI", 10))
        style.configure("Muted.TLabel", background="#101010", foreground="#aaaaaa", font=("Segoe UI", 9))
        style.configure("Header.TLabel", background="#101010", foreground="#ffffff",
                        font=("Segoe UI", 22, "bold"))
        style.configure("Section.TLabel", background="#101010", foreground="#ff454b",
                        font=("Segoe UI", 11, "bold"))

    def _ui(self):
        top = tk.Frame(self.root, bg="#d9272e", height=7)
        top.pack(fill="x")
        header = tk.Frame(self.root, bg="#101010")
        header.pack(fill="x", padx=28, pady=(20, 12))
        ttk.Label(header, text="RIOT GAMING", style="Header.TLabel").pack(anchor="w")
        ttk.Label(header, text="REGISTRATION HELPER  •  WINDOWS", style="Muted.TLabel").pack(anchor="w", pady=(3, 0))

        body = tk.Frame(self.root, bg="#101010")
        body.pack(fill="both", expand=True, padx=28, pady=8)

        ttk.Label(body, text="THÔNG TIN TÀI KHOẢN", style="Section.TLabel").pack(anchor="w", pady=(4, 10))
        self._field(body, "TÊN NGƯỜI DÙNG", self.username)
        self._field(body, "MẬT KHẨU", self.password, show="•")

        row = tk.Frame(body, bg="#101010")
        row.pack(fill="x", pady=(8, 14))
        ttk.Button(row, text="TẠO THÔNG TIN", command=self.generate).pack(side="left")
        ttk.Button(row, text="SAO CHÉP", style="Secondary.TButton", command=self.copy_credentials).pack(side="left", padx=8)

        ttk.Label(body, text="TRÌNH DUYỆT RIOT", style="Section.TLabel").pack(anchor="w", pady=(8, 8))
        brow = tk.Frame(body, bg="#101010")
        brow.pack(fill="x")
        ttk.Button(brow, text="MỞ TRANG RIOT", command=self.open_browser).pack(side="left")
        ttk.Button(brow, text="ĐIỀN TRƯỜNG NHẬN DIỆN ĐƯỢC", style="Secondary.TButton",
                   command=self.fill_fields).pack(side="left", padx=8)

        note = tk.Label(body, text=("Tool chỉ điền trường tên người dùng/mật khẩu khi nhận diện rõ ràng. "
                                    "Bạn tự kiểm tra, gửi biểu mẫu, giải CAPTCHA và xác minh email."),
                        bg="#191919", fg="#c9c9c9", justify="left", wraplength=680,
                        padx=14, pady=12, font=("Segoe UI", 9))
        note.pack(fill="x", pady=(18, 14))

        ttk.Label(body, text="LƯU TÀI KHOẢN", style="Section.TLabel").pack(anchor="w", pady=(2, 8))
        ttk.Button(body, text="LƯU THÔNG TIN VÀO CSV", style="Secondary.TButton",
                   command=self.save_csv).pack(anchor="w")

        status_box = tk.Frame(self.root, bg="#1b1b1b")
        status_box.pack(fill="x", side="bottom")
        tk.Label(status_box, textvariable=self.status, bg="#1b1b1b", fg="#eeeeee",
                 anchor="w", padx=18, pady=11, font=("Segoe UI", 9)).pack(fill="x")

    def _field(self, parent, label, variable, show=None):
        ttk.Label(parent, text=label, style="Muted.TLabel").pack(anchor="w", pady=(4, 5))
        entry = ttk.Entry(parent, textvariable=variable, show=show)
        entry.pack(fill="x", ipady=3, pady=(0, 8))

    def generate(self):
        alphabet = string.ascii_lowercase + string.digits
        name = "Player" + "".join(secrets.choice(alphabet) for _ in range(8))
        # 12+ chars, with uppercase, lowercase, digits and a symbol.
        chars = string.ascii_letters + string.digits + "!@#$%&*"
        pwd = [
            secrets.choice(string.ascii_lowercase),
            secrets.choice(string.ascii_uppercase),
            secrets.choice(string.digits),
            secrets.choice("!@#$%&*"),
        ] + [secrets.choice(chars) for _ in range(12)]
        secrets.SystemRandom().shuffle(pwd)
        self.username.set(name)
        self.password.set("".join(pwd))
        self.status.set("Đã tạo thông tin ngẫu nhiên. Hãy kiểm tra tính khả dụng của tên người dùng.")

    def copy_credentials(self):
        if not self.username.get() or not self.password.get():
            messagebox.showinfo("Thiếu thông tin", "Bấm TẠO THÔNG TIN trước.")
            return
        text = f"Tên người dùng: {self.username.get()}\nMật khẩu: {self.password.get()}"
        self.root.clipboard_clear()
        self.root.clipboard_append(text)
        self.status.set("Đã sao chép tên người dùng và mật khẩu.")

    def open_browser(self):
        if sync_playwright is None:
            messagebox.showerror("Thiếu thư viện", "Hãy chạy install.bat trước khi sử dụng.")
            return
        if self.page is not None:
            try:
                if not self.page.is_closed():
                    self.page.bring_to_front()
                    self.status.set("Trình duyệt Riot đang mở.")
                    return
            except Exception:
                pass
        try:
            # Keep Playwright creation and all later page operations on the same UI thread.
            self._pw = sync_playwright().start()
            self.browser = self._pw.chromium.launch(headless=False)
            self.context = self.browser.new_context()
            self.page = self.context.new_page()
            self.page.goto(RIOT_SIGNUP_URL, wait_until="domcontentloaded", timeout=60000)
            self.status.set("Đã mở trang Riot. Hoàn tất các bước cần thiết trên trang.")
        except Exception as e:
            self.status.set("Không mở được trình duyệt.")
            messagebox.showerror("Không mở được trình duyệt", str(e))

    def fill_fields(self):
        if self.page is None:
            messagebox.showinfo("Trình duyệt chưa mở", "Bấm MỞ TRANG RIOT trước.")
            return
        username, password = self.username.get().strip(), self.password.get()
        if not username or not password:
            messagebox.showinfo("Thiếu thông tin", "Bấm TẠO THÔNG TIN trước.")
            return
        try:
            # Only use explicit, semantically named username fields; never guess at a generic text box.
            user_selectors = [
                'input[autocomplete="username"]',
                'input[name="username" i]',
                'input[id*="username" i]',
                'input[placeholder*="username" i]',
            ]
            user_field = None
            for selector in user_selectors:
                candidate = self.page.locator(selector).first
                if candidate.count() and candidate.is_visible():
                    user_field = candidate
                    break
            if user_field is None:
                messagebox.showwarning(
                    "Chưa nhận diện được ô tên người dùng",
                    "Không tìm thấy trường có nhãn/thuộc tính tên người dùng rõ ràng. "
                    "Hãy tự nhập hoặc dùng nút SAO CHÉP."
                )
                return

            pass_fields = self.page.locator('input[type="password"]')
            visible = []
            for i in range(pass_fields.count()):
                field = pass_fields.nth(i)
                if field.is_visible():
                    visible.append(field)
            if not visible:
                messagebox.showwarning("Chưa thấy ô mật khẩu", "Trang hiện tại chưa hiển thị ô mật khẩu.")
                return

            user_field.fill(username)
            visible[0].fill(password)
            if len(visible) > 1:
                visible[1].fill(password)
            self.status.set("Đã điền các trường nhận diện được. Hãy kiểm tra trước khi tự gửi biểu mẫu.")
        except Exception as e:
            messagebox.showerror("Không thể điền", str(e))

    def save_csv(self):
        if not self.username.get().strip() or not self.password.get():
            messagebox.showinfo("Thiếu thông tin", "Không có thông tin để lưu.")
            return
        path = filedialog.asksaveasfilename(
            title="Lưu thông tin tài khoản",
            defaultextension=".csv",
            filetypes=[("CSV", "*.csv")],
            initialfile="riot_accounts.csv"
        )
        if not path:
            return
        exists = False
        try:
            with open(path, "r", encoding="utf-8-sig"):
                exists = True
        except FileNotFoundError:
            pass
        with open(path, "a", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f)
            if not exists:
                writer.writerow(["created_at", "username", "password", "status"])
            writer.writerow([datetime.now().isoformat(timespec="seconds"),
                             self.username.get(), self.password.get(), "Chưa xác nhận"])
        self.status.set("Đã lưu CSV. File chứa mật khẩu dạng văn bản; hãy giữ an toàn.")

    def on_close(self):
        try:
            if self.context:
                self.context.close()
            if self.browser:
                self.browser.close()
            if hasattr(self, "_pw"):
                self._pw.stop()
        except Exception:
            pass
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = RiotHelper(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()
