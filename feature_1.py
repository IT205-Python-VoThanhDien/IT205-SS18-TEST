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
        print("-"*len(header))
        for item in inventory:
            print(f"{item['id']:<10} | {item['name']:<10} | {item['quantity']:<10}")
        print("-"*len(header))



show_inventory(inventory)