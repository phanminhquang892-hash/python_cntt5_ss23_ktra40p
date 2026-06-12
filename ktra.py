import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)


product_db = [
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
    if len(products) == 0:
        print("Chưa có sản phẩm nào.")
        return
    sorted_products = sorted(products,key=lambda product: product["price"],reverse=True)

    print("\nSTT | ID | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")
    print("-" * 50)

    for index, product in enumerate(sorted_products, start=1):
        print(
            f"{index} | "
            f"{product['product_id']} | "
            f"{product['product_name']} | "
            f"{product['price']} | "
            f"{product['quantity']}"
        )
    logging.info("User viewed product list.")

def add_product(products):
    product_id = input("Nhập mã sản phẩm: ").strip().upper()

    for product in products:
        if product["product_id"].upper() == product_id:
            print("Mã sản phẩm đã tồn tại.")
            logging.warning(f"Duplicate product ID {product_id}")
            return
    product_name = input("Nhập tên sản phẩm: ").strip().title()
    while True:
        try:
            price = int(input("Nhập giá: "))
            if price <= 0:
                print("Giá phải lớn hơn 0.")
                continue
            break
        except :
            print("Giá phải là số! Vui lòng nhập lại..")
            logging.warning("Invalid price input")

    while True:
        try:
            quantity = int(input("Nhập số lượng: "))
            if quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue
            break
        except:
            print("Số lượng phải là số! Vui lòng nhập lại..")
            logging.warning("Invalid quantity input")

    new_product = {
        "product_id": product_id,
        "product_name": product_name,
        "price": price,
        "quantity": quantity
    }
    products.append(new_product)
    print("Thêm sản phẩm thành công.")
    logging.info(f"Added new product {product_id}")

def update_product(products):
    product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
    for product in products:
        if product["product_id"].upper() == product_id:
            new_name = input("Nhập tên mới: ").strip().title()
            
            while True:
                try:
                    new_price = int(input("Nhập giá mới: "))
                    if new_price <= 0:
                        print("Giá phải lớn hơn 0.")
                        continue
                    product["price"] = new_price
                    break
                except ValueError:
                    print("Giá không hợp lệ.")
                    logging.warning("Invalid price input")
            
            while True:
                try:
                    quantity = int(input("Nhập số lượng: "))
                    if quantity <= 0:
                        print("Số lượng phải lớn hơn 0.")
                        continue
                    break
                except:
                    print("Số lượng phải là số! Vui lòng nhập lại..")
                    logging.warning("Invalid quantity input")
            product["product_name"] = new_name
            product["price"] = new_price
            product["quantity"] = quantity
            print("Cập nhật sản phẩm thành công.")
            logging.info(f"Updated product {product_id}")
            return
        print("Không tìm thấy sản phẩm ")
        logging.warning(f"Product not found: {product_id}")


def show_menu():
    print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật sản phẩm")
    print("4. Thoát")
print("===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")



def main():
    while True:
        show_menu()
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                display_products(product_db)
            case "2":
                add_product(product_db)
            case "3":
                update_product(product_db)
            case "4":
                print("Thoát thành công!")
                break
            case _:
                print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
main()