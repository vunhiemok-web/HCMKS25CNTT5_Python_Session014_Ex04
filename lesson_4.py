# # PHÂN TÍCH THIẾT KẾ HÀM

# ## 1. calculate_average(student)

# ### Input

# * student (dict): Thông tin một sinh viên

# ### Output

# * float: Điểm trung bình

# ### Pseudocode

# 1. Lấy điểm Toán, Lý, Hóa
# 2. Tính tổng điểm
# 3. Chia cho 3
# 4. Trả về kết quả

# ---

# ## 2. get_rank(average_score)

# ### Input

# * average_score (float)

# ### Output

# * str: Học lực

# ### Pseudocode

# 1. Nếu ĐTB >= 8 → Giỏi
# 2. Nếu ĐTB >= 6.5 → Khá
# 3. Nếu ĐTB >= 5 → Trung bình
# 4. Ngược lại → Yếu
# 5. Trả về học lực

# ---

# ## 3. display_grades(records)

# ### Input

# * records (list)

# ### Output

# * None

# ### Pseudocode

# 1. Kiểm tra danh sách rỗng
# 2. Nếu rỗng → thông báo
# 3. Duyệt từng sinh viên
# 4. Tính ĐTB bằng calculate_average()
# 5. Xác định học lực bằng get_rank()
# 6. In thông tin

# ---

# ## 4. update_student_score(records)

# ### Input

# * records (list)

# ### Output

# * None

# ### Pseudocode

# 1. Nhập mã sinh viên
# 2. Chuẩn hóa mã (strip + upper)
# 3. Tìm sinh viên
# 4. Nếu không tồn tại → báo lỗi
# 5. Chọn môn học cần sửa
# 6. Nhập điểm mới
# 7. Kiểm tra điểm hợp lệ
# 8. Cập nhật dữ liệu
# 9. Thông báo thành công

# ---

# ## 5. generate_report(records)

# ### Input

# * records (list)

# ### Output

# * None

# ### Pseudocode

# 1. Kiểm tra danh sách rỗng
# 2. Đếm số sinh viên đỗ
# 3. Đếm số sinh viên trượt
# 4. Tính phần trăm
# 5. In báo cáo

# ---

# ## 6. find_valedictorian(records)

# ### Input

# * records (list)

# ### Output

# * None

# ### Pseudocode

# 1. Kiểm tra danh sách rỗng
# 2. Tìm ĐTB cao nhất
# 3. Tìm sinh viên tương ứng
# 4. In thông tin thủ khoa

# ---

# ## 7. find_student_by_id(records, student_id)

# ### Input

# * records (list)
# * student_id (str)

# ### Output

# * dict hoặc None

# ### Pseudocode

# 1. Duyệt danh sách
# 2. So sánh mã sinh viên
# 3. Nếu tìm thấy → trả về sinh viên
# 4. Nếu không → trả về None

# ---

# ## 8. validate_score(score)

# ### Input

# * score (float)

# ### Output

# * bool

# ### Pseudocode

# 1. Kiểm tra 0 <= score <= 10
# 2. Trả về True hoặc False


student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]
#Validated

#KT HỌC LỰC
def get_rank(average_score):
    rank = ""
    if average_score >= 8:
        rank = "Giỏi"
    elif average_score >= 6.5:
        rank = "Khá"
    elif average_score >= 5:
        rank = "Trung bình"
    else:
        rank = "Yếu"
    return rank

#KT SỐ ID
def find_student_by_id(student_list, student_id):
    for index,std in enumerate(student_list):
        if std["student_id"] == student_id:
            return std
    return None

#KT ĐIỂM 0 - 10
def validate_score(score_input):
    return score_input >= 0 and score_input <= 10

# KT NHẬP ĐIỂM
def up_point():
    while True: 
        try:  
            new_point_std = float(input("Nhập điểm cần cập nhật của hv : "))

            if validate_score(new_point_std):
                break
                
        
            print("Chỉ nhập điểm từ 0 - 10")
        
        except:
            print("Chỉ nhập điểm từ 0 - 10")
    return new_point_std

# KT NHẬP CHỌN
def validate_menu():
    while True:
        try:
            choice = int(input("Nhập lựa chọn của bạn: "))
            
            if choice >= 1 and choice <= 5:
                break
            else:
                print("Chỉ nhập từ 1 - 5")
        except ValueError:
            print("Chỉ nhập từ 1 - 5")
    return choice


# CHỨC NĂNG TÍNH ĐIỂM TB
def calculate_average(student):
    return (student["math"] + student["physics"] + student["chemistry"]) / 3
#Chức năng 1
def display_grades():
    if student_records == []:
        print("Danh sách học viên hiện đang trống.")
    else:
        print("--- BẢNG ĐIỂM SINH VIÊN ---")
        for index,std in enumerate(student_records):
            avg = calculate_average(std)
            rank = get_rank(avg)
            print(f"{index + 1}. [{std["student_id"]}] {std["name"]} | Toán: {std["math"]} | Lý: {std["physics"]} | Hóa: {std["chemistry"]} | ĐTB: {avg:.2f}    - {rank}")
        print("---------------------------")

#CHỨC NĂNG 2
def update_student_score():
    id_std = input("Mã học viên cần cập nhật: ").upper().strip()
    student = find_student_by_id(student_records, id_std)
    if not student:
        print(f"Không tìm thấy học viên mang mã [{id_std}]!")
    else:
        while True:
            choose_update_subject = int(input("Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "))
            if choose_update_subject in [1, 2, 3]:
                new_point = up_point()
                if choose_update_subject == 1:
                    student["math"] = new_point
                elif choose_update_subject == 2:
                    student["physics"] = new_point
                elif choose_update_subject == 3:
                    student["chemistry"] = new_point
                print("Cập nhật thành công!")
                break
            else:
                print("Môn học không đúng. Nhập lại!")

#CHỨC NĂNG 3
def generate_report():
    pass_subject = 0
    fail_subject = 0
    if student_records == []:
        print("Danh sách học viên hiện đang trống.")
    else:
        print("--- BÁO CÁO HỌC VỤ ---")
        print(f"Tổng số sinh viên : {len(student_records)}")
        for index,std in enumerate(student_records):
            avg = calculate_average(std)
            rank = get_rank(avg)
            if rank == "Giỏi" or rank == "Khá" or rank == "Trung bình":
                pass_subject += 1
            else:
                fail_subject += 1
        percent_pass = pass_subject / len(student_records) * 100
        percent_fail = 100 - percent_pass
        print(f"Số lượng qua môn (ĐTB >= 5.0): {pass_subject} sinh viên (Chiếm {percent_pass:.2f}%)")
        print(f"Số lượng trượt (ĐTB < 5.0): {fail_subject} sinh viên (Chiếm {percent_fail:.2f}%)")

# Chức năng 4
def find_valedictorian():
    if student_records == []:
        print("Danh sách học viên hiện đang trống.")
    else:
        print("--- VINH DANH THỦ KHOA ---")
        max_avg_point = 0
        for index,std in enumerate(student_records):
            avg = calculate_average(std)
            if avg > max_avg_point:
                max_avg_point = avg
        for std in student_records:
            avg = (std["math"] + std["physics"] + std["chemistry"]) / 3
            if avg == max_avg_point:
                print(f"Sinh viên: {std["name"]} (Mã: {std["student_id"]})")
                print(f"Điểm Trung Bình: {avg:.2f}")
                print("Chúc mừng sinh viên đã đạt thành tích xuất sắc nhất khóa!")
def main():
    while True:
        print("===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
        print("1. Xem bảng điểm và học lực")
        print("2. Cập nhật điểm thi sinh viên")
        print("3. Báo cáo thống kê (Đỗ/Trượt)")
        print("4. Tìm sinh viên Thủ khoa")
        print("5. Thoát chương trình")
        
        choice = validate_menu()
            
        match choice:
            case 1:
                display_grades()
            case 2:
                update_student_score()
            case 3:
                generate_report()
            case 4:
                find_valedictorian()
            case 5:
                print("Thoát chương trình!")
                break
            case _:
                print("Hãy nhập từ 1 - 5")
        
if __name__ == "__main__":
    main()
