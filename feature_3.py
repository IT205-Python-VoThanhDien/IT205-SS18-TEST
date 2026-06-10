inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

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
        else:
            print(f"Không tìm thấy hàng hóa có mã {update_id}")
        
update_quantity(inventory)