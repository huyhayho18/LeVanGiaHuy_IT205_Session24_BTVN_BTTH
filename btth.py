class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True
    
    @property
    def price(self):
        return self.__price
    
    def toggle_available(self):
        self.is_available = not self.is_available
    
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def seach_code(code, menu):
    for drink in menu:
        if drink.code == code:
            return drink
    return None

def display(menu):
    print("DANH SÁCH ĐỒ UỐNG")
    print(f"{'Mã món'} | {'Tên món'} | {'Giá bán'} | Trạng thái")
    
    for drink in menu:
        if drink.is_available:
            status_str = "Còn hàng" 
        else:
            status_str = "Hết hàng"
        print(f"{drink.code} | {drink.name} | {drink.price} | {status_str}")
    
def add_drink(menu):
    while True:
        new_code = input("Nhập mã món: ").strip().upper()
        if not new_code:
            print(" Mã món không được để trống!")
            continue 
        if seach_code(new_code, menu) is not None:
            print("Mã món đã tồn tại trong hệ thống!")
            continue
        new_name = input("Nhập tên món: ").strip()
        if not new_name:
            print("Tên món không được để trống!")
            continue
        try:
            new_price = float(input("Nhập giá bán: ").strip())
            if new_price <= 0:
                print("Giá bán không hợp lệ! ")
                continue
        except ValueError:
            print("Giá bán không hợp lệ")
            continue

        new_drink = Drink(new_code, new_name, new_price)
        menu.append(new_drink)
        print(f" Đã thêm món {new_name} vào thực đơn")
        break

def update_drink(menu):
    new_code = input("Nhập mã món cần cập nhật: ").strip()
    
    drink = seach_code(new_code, menu)
    if drink is None:
        print("Không tìm thấy món có mã này!")
    else:
        drink.toggle_available()
        if drink.is_available:
            status_str = "Đang bán"
        else:
            status_str = "Ngừng bán"
        print(f"Đã cập nhật trạng thái món {drink.code}")
        print(f"Trạng thái hiện tại: {status_str}")



if __name__ == "__main__":
    while True:
        choice = int(input("""=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===
1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình
==============================================
Chọn chức năng (1-4):"""))
        match choice:
            case 1:
                display(menu)
            case 2:
                add_drink(menu)
            case 3:
                update_drink(menu)
            case 4:
                print("Thoát chương trình")
                break
            case _:
                print("Lỗi vui lòng nhập lại(1-4)")