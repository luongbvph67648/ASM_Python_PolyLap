import json

# 1. Đọc dữ liệu
def load_data():
    try:
        with open("products.json", "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

# 2. Lưu dữ liệu
def save_data(products):
    with open("products.json", "w", encoding="utf-8") as f:
        json.dump(products, f, ensure_ascii=False, indent=4)

# 3. Thêm sản phẩm
def add_product(products):
    ma = f"LT{len(products) + 1}"
    ten = input("Nhập tên laptop: ")
    hang = input("Nhập thương hiệu: ")
    gia = int(input("Nhập giá: "))
    so_luong = int(input("Nhập số lượng tồn: "))
    
    sp = {"id": ma, "name": ten, "brand": hang, "price": gia, "quantity": so_luong}
    products.append(sp)
    save_data(products)
    print("Thêm thành công")
    return products

# 4. Cập nhật sản phẩm
def update_product(products):
    ma = input("Nhập mã sản phẩm cần sửa: ")
    for sp in products:
        if sp['id'] == ma:
            sp['name'] = input("Tên mới: ")
            sp['brand'] = input("Thương hiệu mới: ")
            sp['price'] = int(input("Giá mới: "))
            sp['quantity'] = int(input("Số lượng mới: "))
            save_data(products)
            print("Cập nhật xong!")
            return
    print("Không tìm thấy mã này!")

# 5. Xóa sản phẩm
def delete_product(products):
    ma = input("Nhập mã cần xóa: ")
    for sp in products:
        if sp['id'] == ma:
            products.remove(sp)
            save_data(products)
            print("Đã xóa!")
            return
    print("Không tìm thấy!")

# 6. Tìm kiếm theo tên
def search_product_by_name(products):
    tu_khoa = input("Nhập tên cần tìm: ").lower()
    found = False
    for sp in products:
        if tu_khoa in sp['name'].lower():
            print(f"Tìm thấy: {sp['id']} - {sp['name']} - {sp['price']}đ")
            found = True
    if not found:
        print("Không có sản phẩm nào khớp!")

# 7. Hiển thị tất cả

def display_all_products(products):
    if not products:
        print("Kho hàng trống.")
        return
    for sp in products:
        print(f"[{sp['id']}] {sp['name']} | Hãng: {sp['brand']} | Giá: {sp['price']} | Kho: {sp['quantity']}")