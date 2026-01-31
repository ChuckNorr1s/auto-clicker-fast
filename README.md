# 🖱️ Auto Clicker Fast

![Windows](https://img.shields.io/badge/Platform-Windows-0078D6?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

A high-performance, low-latency Auto Clicker and Key Presser. Built for speed and precision using the Windows API.

---

## 🚀 Features

- **⚡ Ultra-Fast**: optimized for high speed (1ms intervals) using `ctypes` and `time.perf_counter` busy-waiting.
- **🎮 Game Ready**: Uses hardware scan codes via `SendInput` to ensure compatibility with games and anti-cheat.
- **⌨️ Key Sequences**: Automate complex sequences like `a,b,enter` or `ctrl,c`.
- **🎹 Visual Keyboard**: Easy-to-use GUI selector for special keys.
- **👻 Background Hotkeys**: Toggle the clicker on/off even when the window is minimized.

## ⚠️ Requirements

- **Windows OS Only**: This application uses `user32.dll` and `ctypes.windll` for ultra-fast input simulation. It **will not run** on Linux or macOS.
    - *Multi-OS support (Linux/macOS) is planned for future releases.*
- Python 3.x

## 📥 Installation

### Run from Source
1. **Clone the repo**
   ```bash
   git clone https://github.com/ChuckNorr1s/auto-clicker-fast.git
   cd auto-clicker-fast
   ```
2. **Install requirements**
   ```bash
   pip install pynput pyinstaller
   ```
   *(Note: `pyinstaller` is only needed if you want to build the exe)*
3. **Run**
   ```bash
   python main.py
   ```

## 📖 Usage Guide

![App Screenshot](placeholder.png)

1. **Click Interval**: Defines how fast the clicks happen.
   - For max speed, set all to 0 (uses `pass` loop).
   - For precision, set milliseconds (e.g., 100).
2. **Click Action**:
   - **Mouse**: Left or Right click.
   - **Keyboard**: Type keys. Click the **⌨** button to open the Visual Selector.
3. **Click Repeat**:
   - **Until Stopped**: Runs forever until you press the hotkey.
   - **Times**: Runs for exactly N times.
4. **Start / Stop**:
   - Press **F6** (default) to toggle.
   - You can change this hotkey by clicking **Change Hotkey**.

> [!CAUTION]
> **High Speed Warning**: Setting the interval to 0ms can make the clicker extremely fast. Ensure you remember your Stop Hotkey (F6) before starting!

## 🛠️ For Developers

The codebase follows **SOLID principles** and Clean Architecture for maintainability.

### Structure
- **`main.py`**: Entry point. Wires the dependencies.
- **`ui.py`**: Handles the Tkinter GUI.
- **`engine.py`**: Core automation loop. Contains the high-performance logic.
- **`input_driver.py`**: Low-level Windows API wrapper (`SendInput`).
- **`ui_components.py`**: Reusable UI widgets.
- **`win_structs.py`**: Ctypes structure definitions.

### Building
To build a standalone `.exe`:
```bash
python build.py
```
*Note: You must run this build script on Windows. Cross-compilation from Linux is not supported due to the OS-specific code.*
Find the output in `dist/AutoClickerFast.exe`.

## 📄 License
[MIT License](LICENSE).
