# input : tuổi, Huyết áp tâm thu, Đường huyết

# Tiêu chí so sánh                          |   Giải pháp 1: Gộp điều kiện      |   Giải pháp 2: Điều kiện lồng nhau
# Độ ngắn gọn của code                      |   ngắn gọn                        |   Dài hơn
# Độ phức tạp khi đọc code                  |   Thấp                            |   tb
# Trải nghiệm người dùng & Giá trị y khoa   |   thấp                            |   cao

# em dùng cách 2

patient_age = int(input("nhập tuổi bệnh nhân ( < 75 tuổi): "))
if(patient_age < 0):
    print("tuổi không được âm")
    exit()

systolic_blood_pressure = int(input("nhập Huyết áp tâm thu ( 90 -> 140 mmHg): "))
if(systolic_blood_pressure < 0):
    print("Huyết áp không được âm")
    exit()

blood_sugar = int(input("nhập đường huyết ( < 150 mg/dL ): "))
if(blood_sugar < 0):
    print("đường huyết không được âm")
    exit()

if(patient_age < 75):
    if(systolic_blood_pressure >= 90 and systolic_blood_pressure <= 140):
        if(blood_sugar < 150):
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            print("TỪ CHỐI PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
else:
    print("TỪ CHỐI PHẪU THUẬT")
    
    
