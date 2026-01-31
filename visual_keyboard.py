import tkinter as tk
from tkinter import ttk

class VisualKeyboard:
    def __init__(self, parent, on_key_click):
        self.parent = parent
        self.on_key_click = on_key_click

    def show(self):
        vk = tk.Toplevel(self.parent)
        vk.title("Visual Keyboard")
        vk.geometry("800x300")
        vk.grab_set()
        
        keys = [
            ["Esc", "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8", "F9", "F10", "F11", "F12", "Del"],
            ["`", "1", "2", "3", "4", "5", "6", "7", "8", "9", "0", "-", "=", "Back"],
            ["Tab", "q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "[", "]", "\\"],
            ["Caps", "a", "s", "d", "f", "g", "h", "j", "k", "l", ";", "'", "Enter"],
            ["Shift", "z", "x", "c", "v", "b", "n", "m", ",", ".", "/", "Shift"],
            ["Ctrl", "Win", "Alt", "Space", "Alt", "Win", "Menu", "Ctrl"]
        ]

        for row in keys:
            rf = ttk.Frame(vk)
            rf.pack(pady=2)
            for k in row:
                w = 4
                if k == "Space": w = 30
                elif k in ["Enter", "Shift", "Back", "Tab", "Caps"]: w = 8
                ttk.Button(rf, text=k, width=w, 
                           command=lambda key=k: self.on_key_click(key)).pack(side="left", padx=1)
