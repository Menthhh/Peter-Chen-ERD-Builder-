import tkinter as tk
from packages.toolsbar import ToolBar

class ERDApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Peter Chen ERD Builder")
        self.left_frame = tk.Frame(root)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)

        size = 5000
        self.size = size
        self.canvas = tk.Canvas(root, bg="white",
                                scrollregion=(-size, -size, size, size),
                                cursor="arrow")
        self.canvas.pack(side=tk.LEFT, expand=True, fill=tk.BOTH)

        # เส้นแกน
        self.canvas.create_line(-size, 0, size, 0, fill="lightgray")
        self.canvas.create_line(0, -size, 0, size, fill="lightgray")

        # Label view
        self.status_label = tk.Label(root, text="View (x=0, y=0)", anchor="e", bg="white")
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X)

        # Toolbar + toggle
        self.toggle_btn = tk.Button(self.left_frame, text="⏪", command=self.toggle_toolbar)
        self.toggle_btn.pack(side=tk.LEFT, fill=tk.Y)
        self.toolbar = ToolBar(self.left_frame, ["Entity", "Attribute", "Relationship"], self.select_tool)
        self.toolbar.pack(side=tk.LEFT, fill=tk.Y)

        # Pan
        self.canvas.bind("<ButtonPress-1>", self.start_pan)
        self.canvas.bind("<B1-Motion>", self.do_pan)
        self.canvas.bind("<ButtonRelease-1>", self.end_pan)

        # อัปเดตพิกัดทุกครั้งที่ resize / เลื่อน
        self.canvas.bind("<Configure>", self.update_view)
        self.canvas.bind("<B1-Motion>", self.update_view, add="+")

        self.current_tool = None
        self.is_toolbar_open = True

        # บังคับให้ view เริ่มที่ 0,0
        self.root.after(100, self.center_view)

    def center_view(self):
        """จัด viewport ให้อยู่ที่ (0,0) ตอนเริ่ม"""
        self.canvas.xview_moveto(0.5)
        self.canvas.yview_moveto(0.5)
        self.update_view()

    def toggle_toolbar(self):
        if self.is_toolbar_open:
            self.toolbar.pack_forget()
            self.toggle_btn.config(text="⏩")
            self.is_toolbar_open = False
        else:
            self.toolbar.pack(side=tk.LEFT, fill=tk.Y)
            self.toggle_btn.config(text="⏪")
            self.is_toolbar_open = True

    def start_pan(self, event):
        self.canvas.scan_mark(event.x, event.y)
        self.canvas.config(cursor="fleur")

    def do_pan(self, event):
        self.canvas.scan_dragto(event.x, event.y, gain=1)
        self.update_view()

    def end_pan(self, event):
        self.canvas.config(cursor="arrow")
        self.update_view()

    def update_view(self, event=None):
        """อัปเดตพิกัด viewport โดยใช้กึ่งกลางจอ"""
        x0 = self.canvas.canvasx(0)
        y0 = self.canvas.canvasy(0)

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        center_x = int(x0 + width/2)
        center_y = int(y0 + height/2)

        self.status_label.config(text=f"View (x={center_x}, y={center_y})")

    def select_tool(self, tool):
        self.current_tool = tool


if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("1000x700")
    app = ERDApp(root)
    root.mainloop()
