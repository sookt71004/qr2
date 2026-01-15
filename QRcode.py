import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import qrcode
from PIL import Image, ImageTk

# Global counter for windows
window_count = 0
max_windows = 5

class QRApp:
    def __init__(self, root):
        global window_count
        window_count += 1
        self.window_id = window_count
        self.root = root

        root.title(f"QR 코드 생성기 - 창 {self.window_id}")
        root.geometry("520x480")
        root.resizable(True, True)

        # XP style
        style = ttk.Style()
        style.theme_use('winnative')  # or 'classic' for XP feel

        # Menu bar
        menubar = tk.Menu(root)
        filemenu = tk.Menu(menubar, tearoff=0)
        filemenu.add_command(label="새로운 창 띄우기", command=self.new_window)
        filemenu.add_separator()
        filemenu.add_command(label="종료", command=root.quit)
        menubar.add_cascade(label="파일", menu=filemenu)
        root.config(menu=menubar)

        self.url_var = tk.StringVar()
        self.fill_color_var = tk.StringVar(value="black")
        self.back_color_var = tk.StringVar(value="white")

        top = ttk.Frame(root)
        top.pack(padx=10, pady=10, fill="x")

        ttk.Label(top, text="링크 입력:").pack(anchor="w")
        entry = ttk.Entry(top, textvariable=self.url_var)
        entry.pack(fill="x", pady=5)

        # Color selection
        color_frame = ttk.Frame(top)
        color_frame.pack(fill="x", pady=5)
        ttk.Label(color_frame, text="QR 색상:").pack(side="left")
        fill_combo = ttk.Combobox(color_frame, textvariable=self.fill_color_var, values=["black", "red", "blue", "green", "pink", "purple", "orange"], state="readonly")
        fill_combo.pack(side="left", padx=5)
        ttk.Label(color_frame, text="배경 색상:").pack(side="left")
        back_combo = ttk.Combobox(color_frame, textvariable=self.back_color_var, values=["white", "yellow", "lightblue", "lightgreen", "lightpink", "lavender", "peachpuff"], state="readonly")
        back_combo.pack(side="left", padx=5)

        btn_frame = ttk.Frame(top)
        btn_frame.pack(fill="x", pady=5)

        ttk.Button(btn_frame, text="생성", command=self.generate).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="생성 후 저장", command=self.generate_and_save).pack(side="left", padx=5)

        self.preview = ttk.Label(root)
        self.preview.pack(padx=10, pady=10)

        self.last_img = None

        # Make window draggable
        self.drag_data = {"x": 0, "y": 0}
        root.bind("<ButtonPress-1>", self.start_drag)
        root.bind("<B1-Motion>", self.on_drag)

        # Handle window close
        root.protocol("WM_DELETE_WINDOW", self.on_close)

    def start_drag(self, event):
        self.drag_data["x"] = event.x
        self.drag_data["y"] = event.y

    def on_drag(self, event):
        x = event.x_root - self.drag_data["x"]
        y = event.y_root - self.drag_data["y"]
        event.widget.geometry(f"+{x}+{y}")

    def new_window(self):
        global window_count
        if window_count < max_windows:
            new_root = tk.Toplevel()
            QRApp(new_root)
        else:
            messagebox.showwarning("최대 창 수", "최대 5개의 창만 열 수 있습니다.")

    def on_close(self):
        global window_count
        window_count -= 1
        self.root.destroy()

    def generate_qr_image(self, data, fill_color="black", back_color="white", box_size=10, border=4):
        qr = qrcode.QRCode(
            version=None,
            error_correction=qrcode.constants.ERROR_CORRECT_M,
            box_size=box_size,
            border=border,
        )
        qr.add_data(data)
        qr.make(fit=True)
        img = qr.make_image(fill_color=fill_color, back_color=back_color)
        return img

    def generate(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning("입력 필요", "먼저 링크를 입력하세요.")
            return
        fill_color = self.fill_color_var.get()
        back_color = self.back_color_var.get()
        img = self.generate_qr_image(url, fill_color=fill_color, back_color=back_color)
        # resize for preview
        img = img.resize((300, 300), Image.NEAREST)
        self.last_img = ImageTk.PhotoImage(img)
        self.preview.configure(image=self.last_img)

    def generate_and_save(self):
        url = self.url_var.get().strip()
        if not url:
            messagebox.showwarning("입력 필요", "먼저 링크를 입력하세요.")
            return
        fill_color = self.fill_color_var.get()
        back_color = self.back_color_var.get()
        img = self.generate_qr_image(url, fill_color=fill_color, back_color=back_color)
        path = filedialog.asksaveasfilename(defaultextension=".png",
                                            filetypes=[("PNG 이미지", "*.png")],
                                            initialfile="qrcode.png")
        if not path:
            return
        try:
            img.save(path)
            messagebox.showinfo("저장 완료", f"QR코드를 저장했습니다:\n{path}")
        except Exception as e:
            messagebox.showerror("저장 실패", str(e))


def main():
    root = tk.Tk()
    app = QRApp(root)
    root.mainloop()


if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "--test":
        # headless test: generate a QR and save
        img = qrcode.make('https://example.com')
        img.save('test_qr.png')
        print('Saved test_qr.png')
    else:
        main()
