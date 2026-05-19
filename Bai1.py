print("--- EMERGENCY TRIAGE SYSTEM ---")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate >= 100 and heart_rate < 120:
    print("Priority: YELLOW Abnormal. Monitor closely.")
elif heart_rate >= 120:
    print("Priority: RED Critical conditiont Immediate action required.")
elif heart_rate < 60:
    print("Priority: BLUE Bradycardia, Require ultrasound.")
else:
    print("Priority: GREEN Stable. Please wait in the lobby.")

print("Triage process completed.")