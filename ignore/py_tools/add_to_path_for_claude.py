import os
import winreg
import ctypes

NEW_DIR = os.path.expanduser(r"~\.local\bin")

key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0,
                     winreg.KEY_READ | winreg.KEY_WRITE)
try:
    current, kind = winreg.QueryValueEx(key, "Path")
except FileNotFoundError:
    current, kind = "", winreg.REG_EXPAND_SZ

parts = [p for p in current.split(";") if p]
if any(os.path.normcase(p.rstrip("\\")) == os.path.normcase(NEW_DIR) for p in parts):
    print("Already in PATH:", NEW_DIR)
else:
    parts.append(NEW_DIR)
    winreg.SetValueEx(key, "Path", 0, kind, ";".join(parts))
    print("Added to PATH:", NEW_DIR)
winreg.CloseKey(key)

# Tell Windows the environment changed, so new terminals see it
ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x1A, 0, "Environment", 2, 5000, None)
print("Done. Close and reopen PowerShell.")