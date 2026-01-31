import tkinter as tk
from input_driver import WindowsInputDriver
from engine import AutoClickerEngine
from ui import AutoClickerUI

def main():
    # Composition Root
    root = tk.Tk()
    
    # Dependency Injection
    driver = WindowsInputDriver()
    engine = AutoClickerEngine(driver)
    app = AutoClickerUI(root, engine)
    
    root.mainloop()

if __name__ == "__main__":
    main()
