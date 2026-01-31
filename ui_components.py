import tkinter as tk
from tkinter import ttk

class IntervalFrame(ttk.LabelFrame):
    def __init__(self, parent):
        super().__init__(parent, text="Click Interval")
        self.pack(fill="x", padx=10, pady=10)
        self.hours = self._create_input("Hours", 0)
        self.minutes = self._create_input("Mins", 0)
        self.seconds = self._create_input("Secs", 0)
        self.milliseconds = self._create_input("Milliseconds", 100)

    def _create_input(self, label, default):
        f = ttk.Frame(self)
        f.pack(side="left", padx=5, pady=5)
        ttk.Label(f, text=label).pack()
        e = ttk.Entry(f, width=5)
        e.insert(0, str(default))
        e.pack()
        return e
    
    def get_total_seconds(self):
        h = int(self.hours.get())
        m = int(self.minutes.get())
        s = int(self.seconds.get())
        ms = int(self.milliseconds.get())
        return h * 3600 + m * 60 + s + ms / 1000

class ActionFrame(ttk.LabelFrame):
    def __init__(self, parent, on_open_vk):
        super().__init__(parent, text="Click Action")
        self.pack(fill="x", padx=10, pady=10)
        self.action_var = tk.StringVar(value="Left")
        
        ttk.Radiobutton(self, text="Mouse Left Click", variable=self.action_var, value="Left").pack(anchor="w", padx=5)
        ttk.Radiobutton(self, text="Mouse Right Click", variable=self.action_var, value="Right").pack(anchor="w", padx=5)
        
        kf = ttk.Frame(self)
        kf.pack(anchor="w", padx=5)
        ttk.Radiobutton(kf, text="Keyboard Sequence:", variable=self.action_var, value="Key").pack(side="left")
        self.key_entry = ttk.Entry(kf, width=15)
        self.key_entry.pack(side="left", padx=5)
        self.key_entry.insert(0, "a,b,enter")
        
        ttk.Button(kf, text="⌨", width=3, command=on_open_vk).pack(side="left", padx=2)

class RepeatFrame(ttk.LabelFrame):
    def __init__(self, parent):
        super().__init__(parent, text="Click Repeat")
        self.pack(fill="x", padx=10, pady=10)
        self.repeat_var = tk.StringVar(value="UntilStopped")
        
        ttk.Radiobutton(self, text="Repeat until stopped", variable=self.repeat_var, value="UntilStopped").pack(anchor="w", padx=5)
        
        tf = ttk.Frame(self)
        tf.pack(anchor="w", padx=5)
        ttk.Radiobutton(tf, text="Repeat", variable=self.repeat_var, value="Times").pack(side="left")
        self.count = ttk.Entry(tf, width=5)
        self.count.pack(side="left", padx=5)
        self.count.insert(0, "100")
        ttk.Label(tf, text="times").pack(side="left")

class StatusFrame(ttk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.pack(pady=5)
        self.label = ttk.Label(self, text="Status: Stopped", foreground="red")
        self.label.pack()

    def set_running(self, running):
        if running:
            self.label.config(text="Status: Running", foreground="green")
        else:
            self.label.config(text="Status: Stopped", foreground="red")
