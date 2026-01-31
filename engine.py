import time
import threading
from input_driver import IInputDriver

class AutoClickerEngine:
    """Core domain logic for the Auto Clicker. Handles timing and execution loop."""
    
    def __init__(self, driver: IInputDriver):
        self.driver = driver
        self.is_running = False
        self.thread = None
        
        # Configuration state
        self.interval = 1.0
        self.action_type = "Left" # Left, Right, Key
        self.key_sequence = [] # List of VK codes
        self.repeat_mode = "UntilStopped" # UntilStopped, Times
        self.max_repeats = 0

    def set_config(self, interval, action_type, key_sequence_str, repeat_mode, max_repeats):
        """Updates configuration. Parses key sequence string to VK codes immediately (O(N) setup)."""
        self.interval = interval
        self.action_type = action_type
        self.repeat_mode = repeat_mode
        self.max_repeats = max_repeats
        
        # Parse keys once here to avoid overhead in the loop
        self.key_sequence = []
        if action_type == "Key" and key_sequence_str:
            parts = key_sequence_str.split(',') if ',' in key_sequence_str else [key_sequence_str]
            for part in parts:
                vk = self.driver.get_key_code(part)
                if vk:
                    self.key_sequence.append(vk)

    def start(self, on_stop_callback=None):
        if self.is_running: return
        self.is_running = True
        self.on_stop_callback = on_stop_callback
        
        self.thread = threading.Thread(target=self._run_loop)
        self.thread.daemon = True
        self.thread.start()

    def stop(self):
        self.is_running = False

    def _run_loop(self):
        count = 0
        target_interval = self.interval
        next_click_time = time.perf_counter()

        while self.is_running:
            if self.repeat_mode == "Times" and count >= self.max_repeats:
                self.is_running = False
                if self.on_stop_callback:
                    self.on_stop_callback()
                break

            # Execute Action (O(1) relative to loop logic)
            if self.action_type == "Left":
                self.driver.click_mouse(0)
            elif self.action_type == "Right":
                self.driver.click_mouse(1)
            elif self.action_type == "Key":
                # Iterating over sequence is O(K) where K is sequence length (usually small const)
                for vk in self.key_sequence:
                    if not self.is_running: break
                    self.driver.press_key(vk)
                    self.driver.release_key(vk)

            count += 1

            # Precision Timing (Busy Wait)
            if target_interval > 0:
                next_click_time += target_interval
                while time.perf_counter() < next_click_time:
                    remaining = next_click_time - time.perf_counter()
                    if remaining > 0.015:
                        time.sleep(0.001)
                    else:
                        pass # Busy wait
            else:
                pass # Max speed
