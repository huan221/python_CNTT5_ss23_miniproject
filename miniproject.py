import logging
logging.basicConfig(
    filename ="product_manager.log",
    level = logging.INFO,
    format = "%(asctime)s -%(manager)s - %(message)s"
)

products_id = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]
def display_products(products): 
    if not products : 
        print("chua co san pham nao")
        return
    sorted_products = sorted(products, key=lambda x: x["price"], reverse=True)

    print("STT | ID   | TÊN SẢN PHẨM     | GIÁ    | SỐ LƯỢNG")  
    print("-"*50)
    for i, p in enumerate(sorted_products, start=1):
        print(f"{i} | {p['product_id']} | {p['product_name']} | {p['price']} | {p['quantity']}")

    logging.info("User viewed product list.")
def add_products(products): 
    products_id = input("nhap ma san pham:  ").strip()
    for p in products : 
         if p["product_id"].lower() == products_id.lower():
            print("ma san pham da ton tai!")
            logging.warning(f"Duplicate product ID {products_id}")
            return
products_name = input("nhap ma san pham:    ").strip()
try: 
    price = int(input("nhap gia : "))
    if price <= 0 : 
        print("gia phai tra > 0")
        
except ValueError:
    print("gia phai tra la so")
    logging.warning("Invalid price input")
try: 
    quantity = int(input("Nhập số lượng: "))
    if quantity <= 0:
        print("Số lượng phải > 0")
        
except ValueError:
        print("Số lượng phải là số.")
        logging.warning("Invalid quantity input")
        

new_product = {
    "product_id": products_id,
    "product_name": products_name,
    "price": price,
    "quantity": quantity
}

products_id.append(new_product)
print("Thêm sản phẩm thành công!")
logging.info(f"Added new product {products_id}")
def update_product(products):
    product_id = input("Nhập mã sản phẩm cần sửa: ").strip()

    for p in products:
        if p["product_id"].lower() == product_id.lower():

            new_name = input("Nhập tên mới: ").strip()

            try:
                new_price = int(input("Nhập giá mới: "))
                if new_price <= 0:
                    print("Giá phải > 0")
                    return
            except ValueError:
                print("Giá phải là số.")
                return

            try:
                new_quantity = int(input("Nhập số lượng mới: "))
                if new_quantity <= 0:
                    print("Số lượng phải > 0")
                    return
            except ValueError:
                print("Số lượng phải là số.")
                return

            p["product_name"] = new_name
            p["price"] = new_price
            p["quantity"] = new_quantity

            print("Cập nhật thành công!")
            logging.info(f"Updated product {p['product_id']}")
            return

    print("Không tìm thấy sản phẩm.")
    logging.warning(f"Product {product_id} not found")

def main():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
        print("1. Hiển thị danh sách sản phẩm")
        print("2. Thêm sản phẩm")
        print("3. Cập nhật sản phẩm")
        print("4. Thoát")
        print("==============================")

        choice = input("Chọn chức năng: ")

        if choice == "1":
            display_products(products_id)

        elif choice == "2":
            add_products(products_id)

        elif choice == "3":
            update_product(products_id)

        elif choice == "4":
            print("Cảm ơn bạn đã sử dụng chương trình.")
            logging.info("System closed.")
            break

        else:
            print("Lựa chọn không hợp")
if __name__ == "__main__":
    main()
 