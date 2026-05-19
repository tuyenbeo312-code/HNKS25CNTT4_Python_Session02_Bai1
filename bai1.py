      
print(" -- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate > 60:
    print("Priority: GREEN - Stable. Please wait in the lobby.")
else:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
print("Triage process completed.")

# Với heart_rate = 135, điều kiện đầu tiên if heart_rate > 100 đúng nên python  bỏ qua toàn bộ các elif phía sau.

# điều kiện if–elif–else chạy từ trên xuống dưới, gặp điều kiện đúng đầu tiên thì dừng.

# Vì điều kiện > 100 đặt trước điều kiện  > 120, nên phần RED không bao giờ được kiểm tra.

# phải sửa thành điều kiện > 120 lên trên đầu 