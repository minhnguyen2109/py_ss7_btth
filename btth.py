raw_input = "   nGuyen vaN aN  ;  2004   "
current_year = 2026  

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")
    
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if choice == "1":
        print(f"\nChuỗi dữ liệu gốc hiện tại: {raw_input}")
    elif choice == "2":
        parts = raw_input.split(";")
        if len(parts) != 2:
            print("Dữ liệu không đúng định dạng!")
            continue
        
        name_raw = parts[0].strip()
        year_raw = parts[1].strip()
        
        name_norm = name_raw.title()
        
        birth_year = int(year_raw)
        age = current_year - birth_year
        
        print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
        print(f"- Họ và tên: {name_norm}")
        print(f"- Tuổi hiện tại: {age} tuổi")
    elif choice == "3":
        parts = raw_input.split(";")
        if len(parts) != 2:
            print("Dữ liệu không đúng định dạng!")
            continue
        
        name_raw = parts[0].strip()
        year_raw = parts[1].strip()

        words = name_norm.split() 
        if len(words) < 2:
            print("Họ tên không hợp lệ!")
            continue
        
        last_name = words[0]        
        first_name = words[-1]      
        middle_names = words[1:-1] 
        
        email_prefix = last_name[0].lower()  
        for m in middle_names:
            email_prefix += m[0].lower()     
        email_prefix += first_name.lower()   
        email = f"{email_prefix}@company.com"
        
        year_last_two = year_raw[-2:]  # "04"
        member_id = f"{first_name.upper()}{year_last_two}" 

        print("\n--- THẺ THÀNH VIÊN MỚI ---")
        print(f"Họ và tên : {name_norm}")
        print(f"Mã ID     : {member_id}")
        print(f"Email     : {email}")
    elif choice == "4":
        print("Chương trình đã dừng!")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")