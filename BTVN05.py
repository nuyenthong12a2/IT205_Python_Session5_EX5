while True:
   
    print("\n================ RIKKEI EDUCATION MANAGEMENT SYSTEM ================")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")
    print("====================================================================")
    
    menu_choice = int(input("Vui lòng chọn chức năng (1-3): "))
    
    
    if menu_choice == 3:
        print("\nThoát chương trình. Hẹn gặp lại!")
        break
        
   
    elif menu_choice == 2:
        print("\n--- HƯỚNG DẪN SỬ DỤNG ---")
        print("1. Chọn chức năng 1 để tiến hành thống kê học viên.")
        print("2. Nhập số lượng chi nhánh, số lớp và sĩ số từng lớp (phải là số >= 0).")
        print("3. Hệ thống sẽ tự động lọc ra các lớp dưới 10 học viên và tìm chi nhánh lớn nhất.")
        print("-------------------------")
        
   
    elif menu_choice == 1:
        total_branches = int(input("\nNhập số lượng chi nhánh: "))
        
       
        max_students = -1
        best_branch = 0
        
       
        for i in range(total_branches):
            print(f"\n--- NHẬP DỮ LIỆU CHI NHÁNH {i + 1} ---")
            total_classes = int(input(f"Nhập số lớp học của Chi nhánh {i + 1}: "))
            
            branch_total = 0  
            has_low_attendance_class = False 
            
            print(f"\n>> Đang xử lý dữ liệu Chi nhánh {i + 1}:")
            
            
            for j in range(total_classes):
                
               
                while True:
                    students_count = int(input(f"  Nhập số học viên của lớp {j + 1}: "))
                    if students_count >= 0:
                        break 
                    print("  [Lỗi] Số học viên không thể là số âm. Vui lòng nhập lại.")
                
                
                branch_total += students_count
                
               
                if students_count < 10:
                    print(f"  -> Cảnh báo: Lớp {j + 1} có sĩ số thấp ({students_count} học viên)")
                    has_low_attendance_class = True
            
            
            if not has_low_attendance_class:
                print("  -> Thông báo: Chi nhánh này không có lớp nào dưới 10 học viên.")
                
           
            print(f"==> Tổng số học viên của Chi nhánh {i + 1}: {branch_total} học viên")
            
            # Max tracking algorithm
            if branch_total > max_students:
                max_students = branch_total
                best_branch = i + 1
                
        
        print("\n---------------- REPORT SUMMARY ----------------")
        print(f"Chi nhánh có tổng số học viên cao nhất: Chi nhánh {best_branch} ({max_students} học viên)")
        print("------------------------------------------------")

  
    else:
        print("\n[Lỗi] Lựa chọn không hợp lệ. Vui lòng nhập lại các lựa chọn từ 1 đến 3.")