# Khởi tạo dự án
import product_manager as pm

def main():
    products = pm.load_data()
    
    while True:
        print("\n=-=-=-==HỆ THỐNG QUẢN LÝ POLY LAPTOP==-=-=-=")
        print("CHÀO MỪNG ĐẾN VỚI LƯỢNG TORO")
        print("1. Mời xem danh sách")
        print("2. Thêm sản phẩm")
        print("3. Cập nhật sản phẩm")
        print("4. Xóa sản phẩm")
        print("5. Tìm kiếm sản phẩm")
        print("0. Thoát")
        
        chon = input("Chọn chức năng: ")
        
        if chon == "1":
            pm.display_all_products(products)
        elif chon == "2":
            products = pm.add_product(products)
        elif chon == "3":
            pm.update_product(products)
        elif chon == "4":
            pm.delete_product(products)
        elif chon == "5":
            pm.search_product_by_name(products)
        elif chon == "0":
            break
        else:
            print("Chọn sai rồi!")

if __name__ == "__main__":
    main()

# PHIEN BAN 0.1