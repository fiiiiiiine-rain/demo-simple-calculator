import random
import customtkinter as ctk

class CalculatorView(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.controller = None # 初始化时控制器为空，稍后注入
        self.buttons = {}      # 存储按钮对象
        self.base_buttons = {} # 存储进制切换按钮

        # --- 窗口基础设置 ---
        self.title("简易计算器")
        self.geometry("340x560")
        self.resizable(False, False)
        self.configure(fg_color="white")

        # --- 顶部装饰 ---
        self.decor_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.decor_frame.pack(side="top", fill="x", pady=(5, 0))
        
        self.stickers = ["🐚", "🌸", "🧀", "🎀", "💜", "🐱", "🌺", "🦋"]
        for sticker in self.stickers:
            label = ctk.CTkLabel(self.decor_frame, text=sticker, font=("Arial", 22))
            label.pack(side="left", padx=10)

        # --- 背景装饰 ---
        self.bg_stickers = []
        bg_items = ["🐚", "💜", "🎀", "🦋", "🌸", "🧀", "🐱", "✨", "🍓", "🫧", "🌺", "🍄", "🪴", "💐", "🌼", "🪻", "🫐", "🍇", "💄", "👛", "🪭", "🎀", "🌸", "💮", "🌻", "🥀", "🌷", "🏵️", "💝", "🧸", "🎁", "🎈", "🎉", "🎊", "⭐", "🌟", "💫", "🔮", "🧁", "🍩", "🍪", "🧁", "🍭", "🍬", "🍫", "🍡", "🧧", "📎", "🖊️", "🖌️", "📏", "📐", "✂️", "🗑️", "📁", "📂", "🗂️", "📅", "📆", "🗒️", "🗓️", "📇", "📈", "📉", "📊", "📋", "📌", "📍", "📎", "🖇️", "📏", "📐", "✂️", "🔗", "⛓️", "🧰", "🧲", "📡", "🔋", "🔌", "💡", "🔦", "🕯️", "🪔", "🧯", "🛒", "💳", "💰", "💵", "💴", "💶", "💷", "🪙", "💸", "💳", "🎰", "🎱", "🎳", "🎮", "🎲", "🧩", "🧸", "🎪", "🎭", "🎨", "🎬", "🎤", "🎧", "🎼", "🎹", "🥁", "🎷", "🎺", "🎸", "🪕", "🎻", "🎲", "♟️", "🎯", "🎳"]
        for i, item in enumerate(bg_items * 6):
            label = ctk.CTkLabel(self, text=item, font=("Arial", random.randint(10, 32)), text_color="#e8daef")
            x_pos = random.randint(5, 310)
            y_pos = random.randint(70, 530)
            label.place(x=x_pos, y=y_pos)
            self.bg_stickers.append(label)

        # --- 1. 顶部模式切换 ---
        self.mode_segment = ctk.CTkSegmentedButton(
            self, 
            values=["标准模式", "程序员", "时间"], 
            command=self.on_mode_segment_click,
            selected_color="#9b59b6",
            selected_hover_color="#8e44ad"
        )
        self.mode_segment.pack(pady=(10, 5))
        self.mode_segment.set("标准模式")

        # --- 2. 显示区域 ---
        self.display_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.display_frame.pack(padx=20, pady=(10, 10), fill="x")

        self.entry = ctk.CTkEntry(
            self.display_frame, 
            height=60, 
            font=("Inter", 32, "bold"), 
            justify="right",
            corner_radius=10,
            border_width=2
        )
        self.entry.pack(fill="x")
        self.entry.insert(0, "0")
        
        self.sub_label = ctk.CTkLabel(self.display_frame, text="", font=("Inter", 12), text_color="gray")
        self.sub_label.pack(anchor="e", padx=5)

        # --- 2.5 进制切换区域 (仅程序员模式) ---
        self.base_frame = ctk.CTkFrame(self.display_frame, fg_color="transparent")
        self._setup_base_buttons()

        # --- 3. 按钮区域容器 ---
        self.button_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.button_frame.pack(padx=20, pady=10, fill="both", expand=True)

        # 初始加载标准按钮
        self.setup_standard_buttons()
        self.protocol("WM_DELETE_WINDOW", self.on_close)

    def set_controller(self, controller):
        """注入控制器"""
        self.controller = controller

    def on_mode_segment_click(self, value):
        """当模式切换被点击时，通知控制器"""
        if self.controller:
            self.controller.handle_mode_change(value)

    def update_display(self, main_text, sub_text=None):
        """更新主显示屏"""
        self.entry.delete(0, "end")
        self.entry.insert(0, main_text)
        if sub_text is not None:
            self.sub_label.configure(text=sub_text)

    def get_display_text(self):
        """Get current text from the main display."""
        return self.entry.get()

    def resize_window(self, width, height):
        self.geometry(f"{width}x{height}")

    def clear_button_frame(self):
        for widget in self.button_frame.winfo_children():
            widget.destroy()
        self.buttons = {}

    def _setup_base_buttons(self):
        """创建 HEX, DEC, OCT, BIN 按钮"""
        bases = ["HEX", "DEC", "OCT", "BIN"]
        for base in bases:
            btn = ctk.CTkButton(
                self.base_frame,
                text=base,
                height=24,
                font=("Inter", 12, "bold"),
                anchor="w",
                fg_color="#d5f5e3",
                text_color="#1e8449",
                hover_color="#abebc6",
                command=lambda b=base: self.controller.handle_base_change(b) if self.controller else None
            )
            btn.pack(fill="x", pady=1)
            self.base_buttons[base] = btn

    def update_base_selection(self, active_base):
        """高亮当前选中的进制按钮"""
        colors = {
            "active": ("#27ae60", "#1e8449"),
            "inactive": "#d5f5e3"
        }
        text_colors = {
            "active": "white",
            "inactive": "#1e8449"
        }
        for base, btn in self.base_buttons.items():
            if base == active_base:
                btn.configure(fg_color=colors["active"], text_color=text_colors["active"])
            else:
                btn.configure(fg_color=colors["inactive"], text_color=text_colors["inactive"])

    def set_base_frame_visibility(self, visible):
        """控制进制切换区域的显示/隐藏"""
        if visible:
            self.base_frame.pack(fill="x", pady=(5, 0))
        else:
            self.base_frame.pack_forget()

    def update_button_states(self, base):
        """根据当前进制禁用不适用的按钮"""
        hex_chars = "ABCDEF"
        digits = "0123456789"
        
        valid_chars = ""
        if base == "HEX":
            valid_chars = digits + hex_chars
        elif base == "DEC":
            valid_chars = digits
        elif base == "OCT":
            valid_chars = "01234567"
        elif base == "BIN":
            valid_chars = "01"
            
        for char, btn in self.buttons.items():
            if char in hex_chars + digits:
                state = "normal" if char in valid_chars else "disabled"
                btn.configure(state=state)
            
            # 程序员模式通常不支持小数点
            if char == ".":
                btn.configure(state="disabled")

    def setup_standard_buttons(self):
        self.set_base_frame_visibility(False)
        self.clear_button_frame()
        buttons = [
            ('CLEAR', 0, 0, "danger"), ('Backspace', 0, 1, "action", 2), ('/', 0, 3, "action"),
            ('7', 1, 0, "normal"), ('8', 1, 1, "normal"), ('9', 1, 2, "normal"), ('*', 1, 3, "action"),
            ('4', 2, 0, "normal"), ('5', 2, 1, "normal"), ('6', 2, 2, "normal"), ('-', 2, 3, "action"),
            ('1', 3, 0, "normal"), ('2', 3, 1, "normal"), ('3', 3, 2, "normal"), ('+', 3, 3, "action"),
            ('0', 4, 0, "normal", 2), ('.', 4, 2, "normal"), ('=', 4, 3, "success")
        ]
        self._create_grid(buttons, cols=4)

    def setup_programmer_buttons(self):
        """程序员模式：按照指定布局排列按钮"""
        self.set_base_frame_visibility(True)
        self.clear_button_frame()
        buttons = [
            ("A", 0, 0, "normal", 1), ("<<", 0, 1, "action"), (">>", 0, 2, "action"),
            ("CLEAR", 0, 3, "danger"), ("Backspace", 0, 4, "action"),
            ("B", 1, 0, "normal", 1), ("(", 1, 1, "normal"), (")", 1, 2, "normal"),
            ("%", 1, 3, "action"), ("÷", 1, 4, "action"),
            ("C", 2, 0, "normal", 1), ("7", 2, 1, "normal"), ("8", 2, 2, "normal"),
            ("9", 2, 3, "normal"), ("×", 2, 4, "action"),
            ("D", 3, 0, "normal", 1), ("4", 3, 1, "normal"), ("5", 3, 2, "normal"),
            ("6", 3, 3, "normal"), ("−", 3, 4, "action"),
            ("E", 4, 0, "normal", 1), ("1", 4, 1, "normal"), ("2", 4, 2, "normal"),
            ("3", 4, 3, "normal"), ("+", 4, 4, "action"),
            ("F", 5, 0, "normal", 1), ("+/-", 5, 1, "action"), ("0", 5, 2, "normal"),
            (".", 5, 3, "normal"), ("=", 5, 4, "success"),
        ]
        self._create_grid(buttons, cols=5)

    def setup_time_buttons(self):
        """设置时间模式按钮"""
        self.set_base_frame_visibility(False)
        self.clear_button_frame()
        buttons = [
            ('CLEAR', 0, 0, "danger"), ('Backspace', 0, 1, "action"), ('-', 0, 2, "action"), ('=', 0, 3, "success"),
            ('1', 1, 0, "normal"), ('2', 1, 1, "normal"), ('3', 1, 2, "normal"), ('h', 1, 3, "time"),
            ('4', 2, 0, "normal"), ('5', 2, 1, "normal"), ('6', 2, 2, "normal"), ('m', 2, 3, "time"),
            ('7', 3, 0, "normal"), ('8', 3, 1, "normal"), ('9', 3, 2, "normal"), ('+', 3, 3, "action"),
            ('0', 4, 0, "normal", 3), ('.', 4, 3, "normal")
        ]
        self._create_grid(buttons, cols=4)

    def _create_grid(self, buttons, cols):
        rows = max((btn[1] for btn in buttons), default=-1) + 1
        for i in range(cols):
            self.button_frame.grid_columnconfigure(i, weight=1)
        for i in range(rows):
            self.button_frame.grid_rowconfigure(i, weight=1)

        for btn_data in buttons:
            text = btn_data[0]
            row = btn_data[1]
            col = btn_data[2]
            style = btn_data[3]
            colspan = btn_data[4] if len(btn_data) > 4 else 1
            state = btn_data[5] if len(btn_data) > 5 else "normal"
            self.create_button(text, row, col, colspan, style, state)

    def create_button(self, text, row, col, colspan, style, state="normal"):
        colors = {
            "danger": ("#c39bd3", "#8e44ad"),
            "action": ("#c39bd3", "#8e44ad"),
            "success": ("#c39bd3", "#8e44ad"),
            "normal": ("#d2b4de", "#9b59b6"),
            "hex":    ("#82e0aa", "#27ae60"),
            "time":   ("#c39bd3", "#8e44ad"),
            "info":   ("#c39bd3", "#8e44ad")
        }
        hover_colors = {
            "danger": "#c39bd3",
            "action": "#c39bd3",
            "success": "#c39bd3",
            "normal": "#d2b4de",
            "hex":    "#82e0aa",
            "time":   "#c39bd3",
            "info":   "#c39bd3"
        }

        display_text = "C" if text == "CLEAR" else "⌫" if text == "Backspace" else text

        btn = ctk.CTkButton(
            self.button_frame,
            text=display_text,
            corner_radius=20,
            font=("Inter", 18, "bold"),
            fg_color=colors.get(style, colors["normal"]),
            hover_color=hover_colors.get(style, hover_colors["normal"]),
            border_width=2,
            border_color=("#9b59b6", "#8e44ad"),
            state=state
        )

        original_color = colors.get(style, colors["normal"])

        def on_click(t=text, b=btn, orig=original_color):
            if self.controller:
                self.controller.handle_button_click(t)
            b.configure(fg_color="#9b59b6")
            b.after(80, lambda: b.configure(fg_color=orig))

        btn.configure(command=on_click)
        btn.grid(row=row, column=col, columnspan=colspan, padx=3, pady=3, sticky="nsew")
        self.buttons[text] = btn
         def on_close(self):
        # 销毁所有背景表情贴纸，释放GUI资源
        for sticker in self.bg_stickers:
            sticker.destroy()
        # 清空列表，彻底释放内存引用
        self.bg_stickers.clear()
        # 真正关闭计算器窗口
        self.destroy()
