print("- EMERGENCY TRIAGE SYSTEM -")

heart_rate = int(input("Enter patient's heart rate (bpm): "))
# đổi 120 lên trc cho nó chạy trc là đc
# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")

elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")

elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")

else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")