branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====")
    print("1. Hiển thị báo cáo doanh thu tổng hợp")
    print("2. Thống kê chi nhánh Cao nhất / Thấp nhất")
    print("3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)")
    print("4. Thoát chương trình")
    print("================================================")
    
    choice_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if not choice_input.isdigit():
        print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")
        continue
        
    choice = int(choice_input)
    
    if choice < 1 or choice > 4:
        print("[Loi] Lua chon khong hop le, vui long nhap lai so tu 1 den 4!")
        continue
        
    if choice == 1:
        print("\n------------------------------------------------------------")
        print(f"{'STT':<5}{'Tên Chi Nhánh':<25}{'Doanh Thu (VNĐ)':<20}{'Trạng Thái':<10}")
        print("------------------------------------------------------------")
        
        for i in range(len(branch_names)):
            status_str = "Đạt" if target_achieved[i] else "Không Đạt"
            print(f"{i + 1:<5}{branch_names[i]:<25}{daily_revenues[i]:<20,}{status_str:<10}")
            
        print("------------------------------------------------------------")
        total_revenue = sum(daily_revenues)
        print(f"Tổng doanh thu toàn hệ thống: {total_revenue:,} VNĐ")
        
    elif choice == 2:
        max_revenue = max(daily_revenues)
        min_revenue = min(daily_revenues)
        
        max_index = daily_revenues.index(max_revenue)
        min_index = daily_revenues.index(min_revenue)
        
        print("\n===== THỐNG KÊ CHI NHÁNH CAO NHẤT / THẤP NHẤT =====")
        print(f"Chi nhánh có doanh thu CAO NHẤT: {branch_names[max_index]} ({max_revenue:,} VNĐ)")
        print(f"Chi nhánh có doanh thu THẤP NHẤT: {branch_names[min_index]} ({min_revenue:,} VNĐ)")
        
    elif choice == 3:
        failed_branches = []
        
        for i in range(len(target_achieved)):
            if not target_achieved[i]:
                failed_branches.append(branch_names[i])
                
        print("\n===== DANH SÁCH CƠ SỞ KÉM (KHÔNG ĐẠT CHỈ TIÊU) =====")
        print(failed_branches)
        
    elif choice == 4:
        print("Hệ thống ghi nhận dữ liệu hoàn tất. Tạm biệt!")
        break