import ctypes
from abc import ABC, abstractmethod
from pynput.keyboard import Key
from win_structs import Input, Input_I, KeyBdInput, MouseInput

class IInputDriver(ABC):
    @abstractmethod
    def press_key(self, key_code): pass

    @abstractmethod
    def release_key(self, key_code): pass

    @abstractmethod
    def click_mouse(self, button_code): pass
    
    @abstractmethod
    def get_key_code(self, key_val): pass

class WindowsInputDriver(IInputDriver):
    def press_key(self, hexKeyCode):
        extra = ctypes.c_ulong(0)
        ii_ = Input_I()
        scan_code = ctypes.windll.user32.MapVirtualKeyW(hexKeyCode, 0)
        ii_.ki = KeyBdInput(hexKeyCode, scan_code, 0, 0, ctypes.pointer(extra))
        x = Input(ctypes.c_ulong(1), ii_)
        ctypes.windll.user32.SendInput(1, ctypes.pointer(x), ctypes.sizeof(x))

    def release_key(self, hexKeyCode):
        extra = ctypes.c_ulong(0)
        ii_ = Input_I()
        scan_code = ctypes.windll.user32.MapVirtualKeyW(hexKeyCode, 0)
        ii_.ki = KeyBdInput(hexKeyCode, scan_code, 0x0002, 0, ctypes.pointer(extra))
        x = Input(ctypes.c_ulong(1), ii_)
        ctypes.windll.user32.SendInput(1, ctypes.pointer(x), ctypes.sizeof(x))

    def click_mouse(self, button_code):
        extra = ctypes.c_ulong(0)
        ii_ = Input_I()
        flags = (0x0002 | 0x0004) if button_code == 0 else (0x0008 | 0x0010)
        ii_.mi = MouseInput(0, 0, 0, flags, 0, ctypes.pointer(extra))
        x = Input(ctypes.c_ulong(0), ii_)
        ctypes.windll.user32.SendInput(1, ctypes.pointer(x), ctypes.sizeof(x))

    def get_key_code(self, key_val):
        if isinstance(key_val, int): return key_val
        if isinstance(key_val, str):
            p = key_val.strip()
            if not p: return 0
            low = p.lower()
            vk = None
            if hasattr(Key, low):
                k_obj = getattr(Key, low)
                if hasattr(k_obj, 'value') and hasattr(k_obj.value, 'vk'):
                        vk = k_obj.value.vk
            if vk is None and len(p) == 1:
                vk = ord(p.upper())
            return vk if vk else 0
        return 0
