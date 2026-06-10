inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def add_item(inventory_list):
    new_id = input("Nhập id: ")
    if not new_id:
        print("ID Hàng hóa không được để trống")
        return

    new_name = input("Nhập tên hàng hóa: ")
    if not new_name:
        print("Tên hàng hóa không được để trống")
        return

    new_quantity = input("Nhập số lượng: ")
    new_quantity = int(new_quantity)
    if new_quantity <= 0:
        print("Số lượng phải là số nguyên lớn hơn không")
        return

    new_product = {'id': new_id, 'name': new_name, 'quantity': new_quantity}

    inventory.append(new_product)

add_item(inventory)
