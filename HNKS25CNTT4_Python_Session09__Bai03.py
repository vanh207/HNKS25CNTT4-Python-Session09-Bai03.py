""" 
    Phân tích và thiết kế giải pháp:
        Input: 
            + Dữ liệu mẫu
            + Chưc năng 2: Thêm mã đơn hàng mới
            + Chức năng 3: Chọn mã đơn hàng cần phải xóa
        Output:
            + Chức năng 1: in ra danh sách đơn hàng
            + Chức năng 2: in ra đơn hàng sau khi đã thêm vào
            + Chức năng 3: thông báo xóa thành công
            
        + Đề xuất giải pháp:
            Menu + Sẽ sử dụng vòng lặp while để có thể in ra menu
            Đối với chức năng 1: sử dụng enumerate để có thể in ra chỉ số cũng như giá trị
            + Chức năng 2: Sử dụng String Method để định dạng lại và thêm vào mảng
            + Chức năng 3: Nhập mã đơn hàng để tìm bằng index hoặc tìm bằng for rồi xóa mã đó
        + Thiết kế thuật toán:
            + Khi mới vào ta sẽ mở menu co người dùng chọn các chức năng
            + NẾU NGƯỜI DÙNG NHẬP NGOÀI PHẠM VI HOẶC CHỮ CÁI
            => In ra thông báo lựa chọn không hợp lệ và nhập lại
            + Ở chức năng 1 ta sẽ in ra danh sách của mã đơn hàng với
            vòng for enumerate để vừa lấy chỉ osos vừa in ra giá trị cho tiênj
            + Chức năng 2: Người dùng phải nhập Mã đơn hàng mới
            + NẾU NGƯỜI DÙNG NHẬP MÃ ĐƠN HÀNG NHEIEUF CÁCH VÀ VIẾT THUƠBGF
            => Format lại và thêm vào mảng 
            + Chức năng 3: NGƯỜI DÙNG NHẬP MÃ CẦN TÌM TRONG DANH SÁCH
            + NẾU NHƯ NGƯỜI DÙNG NHẬP MÃ KHÔNG CÓ TRONG 
            => IN RA KHÔNG THẤY
            CÒN NẾU CÓ THÌ SẼ XÓA ĐI MÃ ĐƠN HÀNG ĐÓ
"""
order_list = ["GE001", "GE002", "GE003"]
while True:
    try:
        choose = int(input(
            "=== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS === \n"
            "1. Hiển thị đanh sách đơn hàng \n"
            "2. Thêm đơn hàng mới \n"
            "3. xóa đơn hàng theo mã \n"
            "4. Thoát chương trình \n"
            "> Nhập chưa chọn của bạn: "
            ))
    except:
        print("Lỗi, không thể nhập dữ liệu không phù hợp !")
        continue
    match choose:
        case 1:
            print()
            print("Danh sách đơn hàng hiện tại: ")
            for index, value in enumerate(order_list):
                print(f"{index +1}. {value}")
            print()
        case 2:
            print()
            print("Nhập dữ liệu mới !")
            while True:
                new_code_product = input("Vui lòng nhập mã đơn hàng mới: ")
                if(not new_code_product.strip()):
                    print("Mã không được để trống !")
                    continue
                
                break 
            order_list.append(new_code_product.strip().upper())
            print()
        case 3:
            has_del = False
            print()
            
            print("Tìm mã rồi xóa !")
            delete_code = input("Vui lòng nhập mã cần xóa: ")
            for item in order_list:
                if item == delete_code:
                    del order_list[order_list.index(item)]
                    has_del = True                    
            if(not has_del):
                print("Khoogn tìm thấy mã đơn hàng cần phải xóa !")
            else:
                print("Xóa thành công ! có thể về chức năng 1 mà xem")
            print()
        case 4:
            break 
        case _:
            print("Không có chức năng vừa bạn chọn !")
            
            