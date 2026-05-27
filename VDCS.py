# danh sách ban đầu
order_list = ["GE001", "GE002", "GE003"]

# vòng lặp while hiển thị menu và match case để sử lí lựa chọn
while True:
    print("HỆ THỐNG QUẢN LÝ ĐƠN HÀNG")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")
    
    # xử lí cả khoảng trắng
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    match choice:
        # Hiển thị đơn hàng
        case "1":
            # Check xem list có bị rỗng k
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống")
            else:
                print("Danh sách đơn hàng hiện tại: ")
                # *Dùng enumerate để tự động đánh số thứ tự từ 1 
                for index, order_code in enumerate(order_list, start=1):
                    print(f"{index}. {order_code}")
                    
        # thêm đơn hàng mới
        case "2":
            new_order_input = input("\nNhập mã đơn hàng mới: ")
            
            # clearn khảng trống và viết hoa
            clean_order_code = new_order_input.strip().upper()
            
            # thêm cuối list
            order_list.append(clean_order_code)
            print(f"-> Ngon lành! Đã thêm đơn hàng {clean_order_code} vào hệ thống")
            
        # xóa đơn hàng theo mã
        case "3":
            delete_input = input("\nNhập mã đơn hàng mún xóa: ")
            
            # clean dl nhập vào
            clean_delete_code = delete_input.strip().upper()
            
            # check xem có hoặc k va xử lí
            if clean_delete_code in order_list:
                order_list.remove(clean_delete_code)
                print(f"Đã xóa đơn hàng {clean_delete_code} thành công")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa")
                
        # thoát chưng trình
        case "4":
            print("Thoát chương trình")
            break 
        
        # xử lí các th khác
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")