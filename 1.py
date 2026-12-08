import math
import random
import tkinter as tk
from tkinter import ttk


class GraphicsLabApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Основні функції базової графіки")
        self.root.geometry("820x540")

        self.anim_running = False
        self.anim_x = 80.0
        self.anim_dir = 1.0
        self.anim_phase = 0
        self.anim_job = None
        self.last_mouse_pt: tuple[int, int] | None = None

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)

        self._build_tab_pixel_pen()
        self._build_tab_shapes()
        self._build_tab_line_styles()
        self._build_tab_sine()
        self._build_tab_animation()
        self._build_tab_pen_brush()

        tk.Button(self.root, text="Вихід", width=12, command=self._exit_app).pack(pady=(0, 8))

    def _exit_app(self):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
        self.root.quit()

    def _build_tab_pixel_pen(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Малювання пікселем і пером")

        self.c1 = tk.Canvas(tab, width=480, height=400, bg="white", highlightthickness=1)
        self.c1.pack(side=tk.LEFT, padx=10, pady=10, fill=tk.BOTH, expand=True)

        ctrl = ttk.Frame(tab)
        ctrl.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 12), pady=12)

        ttk.Button(ctrl, text="Піксель", command=self.draw_astroid_pixels).pack(fill=tk.X, pady=3)
        ttk.Button(ctrl, text="Перо", command=self.draw_astroid_pen).pack(fill=tk.X, pady=3)

        self.mouse_mode = tk.StringVar(value="dots")
        box = ttk.LabelFrame(ctrl, text="Миша малює", padding=8)
        box.pack(fill=tk.X, pady=10)
        ttk.Radiobutton(box, text="Точки", variable=self.mouse_mode, value="dots").pack(anchor=tk.W)
        ttk.Radiobutton(box, text="Відрізки", variable=self.mouse_mode, value="lines").pack(anchor=tk.W)

        ttk.Button(ctrl, text="Очищення", command=lambda: self.c1.delete("all")).pack(fill=tk.X, pady=4)

        self.c1.bind("<Button-1>", self._on_c1_click)

    def draw_astroid_pixels(self):
        self.c1.delete("astroid")
        w = int(self.c1.winfo_width() or 480)
        h = int(self.c1.winfo_height() or 400)
        cx, cy = w // 2, h // 2
        a = min(cx, cy) - 25
        for i in range(0, 361):
            t = 2.0 * math.pi * i / 360.0
            px = int(a * (math.cos(t) ** 3))
            py = int(a * (math.sin(t) ** 3))
            x, y = cx + px, cy + py
            self.c1.create_rectangle(x, y, x + 1, y + 1, fill="blue", outline="blue", tags="astroid")

    def draw_astroid_pen(self):
        self.c1.delete("astroid")
        w = int(self.c1.winfo_width() or 480)
        h = int(self.c1.winfo_height() or 400)
        cx, cy = w // 2, h // 2
        a = min(cx, cy) - 25
        pts: list[float] = []
        for i in range(0, 361):
            t = 2.0 * math.pi * i / 360.0
            px = a * (math.cos(t) ** 3)
            py = a * (math.sin(t) ** 3)
            pts.extend([cx + px, cy + py])
        if len(pts) >= 4:
            self.c1.create_line(pts, fill="red", width=2, tags="astroid")

    def _on_c1_click(self, event):
        if self.mouse_mode.get() == "dots":
            r = 2
            self.c1.create_oval(
                event.x - r, event.y - r, event.x + r, event.y + r, fill="blue", outline="blue"
            )
            self.last_mouse_pt = (event.x, event.y)
        else:
            if self.last_mouse_pt is not None:
                self.c1.create_line(
                    self.last_mouse_pt[0], self.last_mouse_pt[1], event.x, event.y, fill="black", width=2
                )
            self.last_mouse_pt = (event.x, event.y)

    def _build_tab_shapes(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Фігури")

        self.c2 = tk.Canvas(tab, bg="white", highlightthickness=1)
        self.c2.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 4))

        ttk.Button(tab, text="Показати", command=self.draw_shapes).pack(pady=(0, 10))

    def draw_shapes(self):
        self.c2.delete("all")
        font = ("Arial", 9, "bold")

        self.c2.create_arc(20, 20, 110, 110, start=0, extent=135, style=tk.ARC, width=2)
        self.c2.create_text(65, 125, text="Arc", font=font)

        self.c2.create_arc(140, 20, 230, 110, start=0, extent=180, style=tk.CHORD, width=2)
        self.c2.create_text(185, 125, text="Chord", font=font)

        self.c2.create_oval(260, 35, 370, 95, width=2)
        self.c2.create_text(315, 125, text="Ellipse", font=font)

        self.c2.create_arc(400, 20, 490, 110, start=20, extent=110, style=tk.PIESLICE, width=2)
        self.c2.create_text(445, 125, text="Pie", font=font)

        poly_pts = [30, 220, 55, 180, 80, 210, 105, 180, 120, 220]
        self.c2.create_polygon(poly_pts, fill="#eef5ff", outline="black", width=2)
        self.c2.create_text(75, 240, text="Polygon", font=font)

        line_pts = [160, 220, 185, 180, 210, 210, 235, 180, 250, 220]
        self.c2.create_line(line_pts, fill="black", width=2)
        self.c2.create_text(205, 240, text="Polyline", font=font)

        self.c2.create_rectangle(280, 175, 360, 225, outline="black", width=2)
        self.c2.create_text(320, 240, text="Rectangle", font=font)

        r = 12
        x0, y0, x1, y1 = 390, 175, 470, 225
        self.c2.create_polygon(
            [
                x0 + r, y0, x1 - r, y0, x1, y0 + r, x1, y1 - r,
                x1 - r, y1, x0 + r, y1, x0, y1 - r, x0, y0 + r,
            ],
            smooth=True,
            fill="white",
            outline="black",
            width=2,
        )
        self.c2.create_text(430, 240, text="RoundRect", font=font)

    def _build_tab_line_styles(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Стилі ліній")

        self.c3 = tk.Canvas(tab, bg="white", highlightthickness=1)
        self.c3.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 4))

        ttk.Button(tab, text="Показати", command=self.draw_line_styles).pack(pady=(0, 10))

    def draw_line_styles(self):
        self.c3.delete("all")
        styles = [
            ("psSolid", (), 2),
            ("psDash", (10, 6), 2),
            ("psDot", (2, 5), 2),
            ("psDashDot", (10, 4, 2, 4), 2),
            ("psDashDotDot", (10, 4, 2, 4, 2, 4), 2),
            ("psInsideFrame", (), 4),
        ]
        for idx, (label, dash, width) in enumerate(styles):
            y = 30 + idx * 42
            self.c3.create_text(20, y, text=label, anchor=tk.W, font=("Consolas", 10, "bold"))
            if dash:
                self.c3.create_line(160, y, 540, y, dash=dash, width=width, fill="black")
            else:
                self.c3.create_line(160, y, 540, y, width=width, fill="black")

    def _build_tab_sine(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Синусоїди")

        row = ttk.Frame(tab)
        row.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        left_box = ttk.LabelFrame(row, text="Пікселі", padding=4)
        left_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 6))
        self.c4_pix = tk.Canvas(left_box, bg="white", highlightthickness=1)
        self.c4_pix.pack(fill=tk.BOTH, expand=True)

        right_box = ttk.LabelFrame(row, text="Перо", padding=4)
        right_box.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(6, 0))
        self.c4_pen = tk.Canvas(right_box, bg="white", highlightthickness=1)
        self.c4_pen.pack(fill=tk.BOTH, expand=True)

        ttk.Button(tab, text="Намалювати", command=self.draw_sines).pack(pady=(0, 10))

    def draw_sines(self):
        self.c4_pix.delete("all")
        self.c4_pen.delete("all")

        w = int(self.c4_pix.winfo_width() or 340)
        h = int(self.c4_pix.winfo_height() or 280)
        mid = h / 2.0
        amp = (h / 2.0) - 15

        pts: list[float] = []
        for px in range(0, max(w, 2)):
            x = px * 4.0 * math.pi / max(w, 1)
            y = math.sin(x)
            py = int(mid - y * amp)
            self.c4_pix.create_rectangle(px, py, px + 1, py + 1, fill="black", outline="black")
            pts.extend([float(px), float(py)])

        if len(pts) >= 4:
            self.c4_pen.create_line(pts, fill="black", width=2)

    def _build_tab_animation(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Мультиплікація")

        self.c5 = tk.Canvas(tab, bg="white", highlightthickness=1)
        self.c5.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 4))

        ttk.Button(tab, text="Пуск/Стоп", command=self.toggle_animation).pack(pady=(0, 10))
        self.c5.bind("<Configure>", lambda _e: self._draw_stickman())
        self._draw_stickman()

    def toggle_animation(self):
        self.anim_running = not self.anim_running
        if self.anim_running:
            self._step_animation()
        elif self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None

    def _step_animation(self):
        if not self.anim_running:
            return
        w = max(int(self.c5.winfo_width() or 600), 120)
        step = 8.0
        if self.anim_x >= w - 50:
            self.anim_dir = -1.0
        elif self.anim_x <= 50:
            self.anim_dir = 1.0
        self.anim_x += self.anim_dir * step
        self.anim_phase = 1 - self.anim_phase
        self._draw_stickman()
        self.anim_job = self.root.after(120, self._step_animation)

    def _draw_stickman(self):
        self.c5.delete("all")
        w = int(self.c5.winfo_width() or 600)
        h = int(self.c5.winfo_height() or 320)
        ground_y = h - 45

        self.c5.create_line(15, ground_y, w - 15, ground_y, width=3, fill="black")

        x = self.anim_x
        head_y = ground_y - 95
        neck_y = ground_y - 80
        hip_y = ground_y - 45

        self.c5.create_oval(x - 10, head_y - 10, x + 10, head_y + 10, width=2)
        self.c5.create_line(x, head_y + 10, x, hip_y, width=2)

        swing = 14 if self.anim_phase == 0 else -14
        self.c5.create_line(x, neck_y + 6, x - 18, neck_y + 22 - swing, width=2)
        self.c5.create_line(x, neck_y + 6, x + 18, neck_y + 22 + swing, width=2)
        self.c5.create_line(x, hip_y, x - 14 + swing, ground_y, width=2)
        self.c5.create_line(x, hip_y, x + 14 - swing, ground_y, width=2)

    def _build_tab_pen_brush(self):
        tab = ttk.Frame(self.notebook)
        self.notebook.add(tab, text="Перо і пензель")

        row = ttk.Frame(tab)
        row.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        self.c6 = tk.Canvas(row, bg="white", highlightthickness=1)
        self.c6.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        self.c6.bind("<Button-1>", self._on_c6_click)

        panel = ttk.Frame(row)
        panel.pack(side=tk.RIGHT, fill=tk.Y)

        self.action_var = tk.StringVar(value="rect")
        act_box = ttk.LabelFrame(panel, text="Дії", padding=6)
        act_box.pack(fill=tk.X, pady=(0, 8))
        ttk.Radiobutton(act_box, text="Прямокутник", variable=self.action_var, value="rect").pack(anchor=tk.W)
        ttk.Radiobutton(act_box, text="Еліпс", variable=self.action_var, value="oval").pack(anchor=tk.W)
        ttk.Radiobutton(act_box, text="Текст", variable=self.action_var, value="text").pack(anchor=tk.W)

        self.brush_var = tk.StringVar(value="solid")
        br_box = ttk.LabelFrame(panel, text="Стилі пензля", padding=6)
        br_box.pack(fill=tk.X, pady=(0, 8))
        ttk.Radiobutton(br_box, text="Суцільний", variable=self.brush_var, value="solid").pack(anchor=tk.W)
        ttk.Radiobutton(br_box, text="Штрихований", variable=self.brush_var, value="stipple").pack(anchor=tk.W)

        self.pen_var = tk.StringVar(value="black")
        pen_box = ttk.LabelFrame(panel, text="Колір пера", padding=6)
        pen_box.pack(fill=tk.X, pady=(0, 8))
        ttk.Radiobutton(pen_box, text="Чорний", variable=self.pen_var, value="black").pack(anchor=tk.W)
        ttk.Radiobutton(pen_box, text="Синій", variable=self.pen_var, value="blue").pack(anchor=tk.W)
        ttk.Radiobutton(pen_box, text="Червоний", variable=self.pen_var, value="red").pack(anchor=tk.W)

        ttk.Button(panel, text="Очищення", command=lambda: self.c6.delete("all")).pack(fill=tk.X, pady=4)

    def _on_c6_click(self, event):
        dx = random.randint(35, 95)
        dy = random.randint(25, 75)
        palette = ["#ffd166", "#06d6a0", "#118ab2", "#f78c6b", "#cdb4db"]
        fill_col = random.choice(palette)
        stipple = "gray25" if self.brush_var.get() == "stipple" else ""
        outline_col = self.pen_var.get()

        act = self.action_var.get()
        if act == "rect":
            self.c6.create_rectangle(
                event.x, event.y, event.x + dx, event.y + dy,
                fill=fill_col, stipple=stipple, outline=outline_col, width=2
            )
        elif act == "oval":
            self.c6.create_oval(
                event.x, event.y, event.x + dx, event.y + dy,
                fill=fill_col, stipple=stipple, outline=outline_col, width=2
            )
        elif act == "text":
            self.c6.create_text(
                event.x, event.y, text="Графіка", fill=outline_col, font=("Arial", 11, "bold")
            )


if __name__ == "__main__":
    root = tk.Tk()
    app = GraphicsLabApp(root)
    root.mainloop()