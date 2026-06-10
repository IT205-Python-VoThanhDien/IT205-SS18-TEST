inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    if len(inventory) == 0:
        print("Kho hàng hiện đang trống")
        return
    else:
        print("---- DANH SÁCH HÀNG TỒN KHO ----")
        header = f"{"ID":<10} | {"Tên hàng hóa":<10} | {"Số lượng tồn kho":<10}"
        print(header)
        print("-"*len(header))
        for item in inventory:
            print(f"{item['id']:<10} | {item['name']:<10} | {item['quantity']:<10}")
        print("-"*len(header))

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

def update_quantity(inventory_list):
    update_id = input("Nhập ID cần thay đổi số lượng:")

    for item in inventory:
        if update_id == item['id']:
            update_quantity = input("Nhập số lượng mới")
            update_quantity = int(update_quantity)
            if update_quantity <= 0:
                print("số lượng phải lớn hơn 0")
                return
            else:
                item['quantity'] = update_quantity
                print("Cập nhật số lượng thành công")
                return
    else:
        print(f"Không tìm thấy hàng hóa có mã {update_id}")


while True:
    print("="*40)
    print("1. Xem danh sách hàng tồn kho")
    print("2. Nhập thêm hàng hóa mới")
    print("3. Cập nhật số lượng tồn kho theo ID")
    print("4. Thoát chương trình")
    print("="*40)
    choice = input("Nhập lựa chọn: ")
    
    match choice:
        case '1':
            show_inventory(inventory)
        case '2':
            add_item(inventory)
        case '3':
            update_quantity(inventory)
        case '4':
            break
        case _:
            print("Lựa chọn không hợp lệ")
            break

