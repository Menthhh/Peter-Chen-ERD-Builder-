import tkinter as tk

class ToolBar(tk.Frame):
    def __init__(self, parent, tools, select_callback):
        super().__init__(parent, bg="#f0f0f0", width=200)
        self.pack_propagate(False) 

        self.select_callback = select_callback

        tk.Label(self, text="Tools", bg="#d9d9d9", font=("Arial", 12, "bold")).pack(fill=tk.X)

        for tool in tools:
            btn = tk.Button(self, text=tool, command=lambda t=tool: self.select_callback(t))
            btn.pack(fill=tk.X, pady=2, padx=5)
