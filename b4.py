""" 
1. Input/Output
Input:
    "product_id":str
    "product_name":str
    "price":int
    "quantity":int
    "sold":int
    Thông tin giao dịch nhập từ bàn phím:
Mã sản phẩm (raw_id):str.
Output:
    Các câu thông báo trạng thái hoặc thông báo lỗi tương ứng với từng bẫy dữ liệu (Edge Cases).
    Danh sách sản phẩm in ra màn hình dạng chuỗi kết hợp biến, có kèm theo trạng thái tồn kho ("Hết hàng", "Sắp hết hàng", "Còn hàng").

2. Đề xuất giải pháp thực hiện
    Bẫy 1: Sử dụng kết hợp hai phương thức xử lý chuỗi: .strip() để cắt bỏ khoảng trắng thừa ở hai đầu và .upper() để đưa toàn bộ ký tự về dạng chữ hoa trước khi thực hiện tìm kiếm.
    Bẫy 3 & Bẫy 5: Trước khi ép kiểu dữ liệu từ chuỗi sang số nguyên, sử dụng phương thức .isdigit() để kiểm tra chuỗi đó có hoàn toàn là số hay không.
        Nếu chứa chữ cái, khoảng trắng hoặc số âm, hệ thống sẽ chặn lại bằng thông báo lỗi và dùng từ khóa continue để quay lại Menu ban đầu mà không làm sập chương trình.
    Bẫy 2 & Bẫy 4:Dùng vòng lặp for duyệt qua danh sách để tìm mã sản phẩm. Sử dụng một biến cờ hiệu (found_product = None) để xác định xem sản phẩm có tồn tại hay không.
    Sử dụng các câu lệnh so sánh toán học cơ bản (<= 0 hoặc > found_product["quantity"]) để chặn các trường hợp mua quá số lượng tồn kho hiện tại.
"""
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n====== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY ======")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    
    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                index = 1
                for product in product_list:
                    status = ""
                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] < 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Trạng thái: {status}")
                    index += 1
                    
        case 2:
            raw_id = input("Nhập mã sản phẩm khách muốn mua: ")
            product_id = raw_id.strip().upper()
            
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
                    
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần bán")
                continue
                
            buy_quantity = int(input("Nhập số lượng khách mua: "))
            
            if buy_quantity <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
                
            if buy_quantity > found_product["quantity"]:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            found_product["quantity"] -= buy_quantity
            found_product["sold"] += buy_quantity
            total_pay = buy_quantity * found_product["price"]
            print(f"Bán hàng thành công! Số tiền khách cần thanh toán: {total_pay}")
            
        case 3:
            raw_id = input("Nhập mã sản phẩm cần nhập thêm: ")
            product_id = raw_id.strip().upper()
            
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
                    
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần bán/Nhập kho")
                continue
                
            import_quantity = int(input("Nhập số lượng nhập thêm: "))
            
            if import_quantity <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
                
            found_product["quantity"] += import_quantity
            print("Nhập hàng vào kho thành công!")
            
        case 4:
            has_revenue = False
            for product in product_list:
                if product["sold"] > 0:
                    has_revenue = True
                    break
                    
            if not has_revenue:
                print("Chưa có doanh thu phát sinh.")
            else:
                print("\n====== BÁO CÁO DOANH THU CỬA HÀNG YODY ======")
                index = 1
                total_store_revenue = 0
                max_sold = -1
                best_seller_name = ""
                
                for product in product_list:
                    product_revenue = product["price"] * product["sold"]
                    total_store_revenue += product_revenue
                    
                    print(f"{index}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}")
                    index += 1
                    
                    if product["sold"] > max_sold:
                        max_sold = product["sold"]
                        best_seller_name = product["product_name"]
                        
                print(f"\nTổng doanh thu: {total_store_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
                
        case 5:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")