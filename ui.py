import tkinter as tk
from tkinter import ttk, messagebox
from pynput import keyboard
from pynput.keyboard import Key
from engine import AutoClickerEngine
from visual_keyboard import VisualKeyboard
from ui_components import IntervalFrame, ActionFrame, RepeatFrame, StatusFrame

class AutoClickerUI:
    def __init__(self, root, engine: AutoClickerEngine):
        self.root = root
        self.engine = engine
        self.root.title("Auto Clicker Fast")
        self.root.geometry("450x570")
        self.root.resizable(False, False)

        self.hotkey = Key.f6
        self.is_setting_hotkey = False
        self.hotkey_text = tk.StringVar(value="F6")

        self.interval_frm = IntervalFrame(self.root)
        self.action_frm = ActionFrame(self.root, self.open_visual_keyboard)
        self.repeat_frm = RepeatFrame(self.root)
        self.create_hotkey_ui()
        self.create_controls()
        self.status_frm = StatusFrame(self.root)

        self.listener = keyboard.Listener(on_press=self.on_hotkey_press)
        self.listener.start()

    def create_hotkey_ui(self):
        hf = ttk.Frame(self.root)
        hf.pack(fill="x", padx=10, pady=10)
        ttk.Label(hf, text="Start/Stop Hotkey:").pack(side="left")
        ttk.Label(hf, textvariable=self.hotkey_text, font=("Arial", 10, "bold")).pack(side="left", padx=10)
        self.change_btn = ttk.Button(hf, text="Change Hotkey", command=self.start_setting_hotkey)
        self.change_btn.pack(side="right")

    def create_controls(self):
        cf = ttk.Frame(self.root)
        cf.pack(fill="x", padx=10, pady=20)
        self.start_btn = ttk.Button(cf, text="START", command=self.start_action)
        self.start_btn.pack(side="left", fill="x", expand=True, padx=5)
        self.stop_btn = ttk.Button(cf, text="STOP", command=self.stop_action, state="disabled")
        self.stop_btn.pack(side="right", fill="x", expand=True, padx=5)

    def open_visual_keyboard(self):
        VisualKeyboard(self.root, self.add_key).show()

    def add_key(self, k):
        curr = self.action_frm.key_entry.get()
        new = f"{curr},{k}" if curr else k
        self.action_frm.key_entry.delete(0, tk.END)
        self.action_frm.key_entry.insert(0, new)

    def start_setting_hotkey(self):
        self.is_setting_hotkey = True
        self.hotkey_text.set("Press any key...")
        self.change_btn.config(state="disabled")

    def on_hotkey_press(self, key):
        if self.is_setting_hotkey:
            self.hotkey = key
            name = key.char if hasattr(key, 'char') and key.char else str(key).replace("Key.", "").upper()
            self.root.after(0, lambda: self.update_hotkey_ui(name))
            return
        if key == self.hotkey:
            self.root.after(0, self.stop_action if self.engine.is_running else self.start_action)

    def update_hotkey_ui(self, name):
        self.hotkey_text.set(name)
        self.is_setting_hotkey = False
        self.change_btn.config(state="normal")

    def start_action(self):
        if self.engine.is_running: return
        try:
            interval = self.interval_frm.get_total_seconds()
        except ValueError:
            messagebox.showerror("Error", "Invalid Interval")
            return
        
        try: max_r = int(self.repeat_frm.count.get())
        except: max_r = 0
            
        self.engine.set_config(
            interval, self.action_frm.action_var.get(),
            self.action_frm.key_entry.get(),
            self.repeat_frm.repeat_var.get(), max_r
        )
        self.engine.start(lambda: self.root.after(0, self.on_stop))
        self.update_ui_state(True)

    def stop_action(self):
        self.engine.stop()
        self.update_ui_state(False)

    def on_stop(self):
        self.update_ui_state(False)

    def update_ui_state(self, running):
        self.status_frm.set_running(running)
        self.start_btn.config(state="disabled" if running else "normal")
        self.stop_btn.config(state="normal" if running else "disabled")
        self.change_btn.config(state="disabled" if running else "normal")
