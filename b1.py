# chương trình chạy từ if heart_rate > 100: sau đó in ra ra và sẽ dừng luôn
# do chương trình đã chốt ngày từ điều kiện đầu tiên nên phần sau sẽ bị bỏ qua
# Trong cấu trúc if - elif - else:
# Python kiểm tra từ trên xuống
# Gặp điều kiện đúng đầu tiên thì thực thi ngay
# Các nhánh phía sau bị bỏ qua hoàn toàn

print("---- EMERGENCY TRIAGE SYSTEM ----")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")

elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")

elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require assessment.")

else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")