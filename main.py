product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    print ("""
        ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm mới
    3. Cập nhật thông tin sản phẩm
    4. Xóa sản phẩm theo mã
    5. Thoát chương trình""")

    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            if len(product_list) == 0:
                print ("Danh sách sản phẩm hiện đang trống.")
            else:    
                for i in range (0, len(product_list)):
                    print (f"{i + 1}. Mã sp: {product_list[i].get('product_id')} | Tên: {product_list[i].get('product_name')} | Giá: {product_list[i].get('price')} | Số lượng: {product_list[i].get('quantity')}")


        case "2":
            list_id = []
            # VALIDATE MÃ SẢN PHẨM
            for i in range (0, len(product_list)):
                container = product_list[i].get("product_id")
                list_id.append(container)
            while True:
                new_id = input("Nhập mã sản phẩm: ").strip().upper()
                if new_id in list_id:
                    print ("Mã sản phẩm đã tồn tại!")
                else:
                    break

            new_pro_name = input ("Nhập tên sản phẩm: ")

            # VALIDATE GIÁ SẢN PHẨM
            new_pro_price = int(input ("Nhập giá sản phẩm: "))
            while new_pro_price < 0 or new_pro_price == 0:
                new_pro_price = int(input ("Giá không hợp lệ. Vui lòng nhập lại: "))

            new_quantity_pro_ = int(input("Nhập số lượng sản phẩm: "))
            # VALIDATE SỐ LƯỢNG SẢN PHẨM
            while new_quantity_pro_ < 0 or new_quantity_pro_ == 0:
                new_quantity_pro_ = int(input ("Giá không hợp lệ. Vui lòng nhập lại: "))

            # THÊM SẢN PHẨM THÀNH CÔNG
            new_pro = {
                    "product_id": new_id.strip().upper(),
                    "product_name": new_pro_name.strip(),
                    "price": new_pro_price,
                    "quantity": new_quantity_pro_
            }
            product_list.append(new_pro)
            print ("Thêm sản phẩm thành công!")

        case "3":
            flag = False
            id_update = input("Nhập mã sản phẩm cần cập nhật: ")

            for product in product_list:
                if id_update.strip().upper() == product["product_id"]:
                    product["product_name"] = input ("Cập nhật tên mới: ") 
                    product["price"] = int(input ("Cập nhật giá mới: "))
                    while product["price"] < 0 or product["price"] == 0:
                        product["price"] = int(input ("Giá không hợp lệ. Vui lòng nhập lại: "))
                    product["quantity"] = int(input ("Cập nhật số lượng mới: "))
                    while product["quantity"] < 0 or product["quantity"] == 0:
                        product["quantity"] = int(input ("Số lượng không hợp lệ. Vui lòng nhập lại: "))
                    flag = True
                    break
            if flag == False:
                print ("Không tìm thấy mã sản phẩm cần cập nhật!")
            else:
                print ("Cập nhật thông tin sản phẩm thành công!")

        case "4":
            flag = False
            del_id = input ("Nhập mã sản phẩm cần xóa: ")
            
            for product in product_list:
                if del_id.strip().upper() == product["product_id"]:
                    product_list.remove(product)
                    flag = True
                    break
            if flag == False:
                print ("Không tìm thấy mã sản phẩm cần cập nhật!")
            else:
                print ("Xóa sản phẩm thành công!")


        case "5":
            print ("Thoát chương trình!")

            break
        case _:
            print ("Lựa chọn không hợp lệ!")

