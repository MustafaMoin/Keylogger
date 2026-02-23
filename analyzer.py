
import re, os

print("🔍 KEYLOG RISK ANALYZER")
print("=" * 50)

logs = [f for f in os.listdir(".") if f.endswith((".log", ".txt"))]
if not logs:
    print("❌ No log files - run keyloggers first!")
    exit()

for log in logs:
    print(f"\n📊 ANALYZING: {log}")
    with open(log) as f:
        data = f.read()
    
    keys = len(data)
    pwds = re.findall(r"[a-zA-Z0-9!@#$]{6,}", data)
    size = os.path.getsize(log)
    
    print(f"   📈 Total keystrokes: {keys}")
    print(f"   💾 File size: {size} bytes")
    if pwds:
        print(f"   🚨 POTENTIAL PASSWORDS: {pwds[:3]}")
    else:
        print("   ✅ No obvious passwords")

print("\n✅ ANALYSIS COMPLETE")
