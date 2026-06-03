grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{"Mã SV":^10} | {"Tên Học Sinh":^20} | {"Điểm Toán":^10} | {"Điểm Anh":^10} | {"ĐTB":^10}")
    print("-" * 70)
    for i in book:
        print(f"{i["id"]:^10} | {i["name"]:^20} | {i["info"][0]:^10} | {i["info"][1]:^10} | {((i["info"][0] + i["info"][1])/2):^10}")
    print("-" * 70)
    
def add_student(book):
    while True:
        id = input("Nhap ma hoc sinh: ").strip().upper()
        flag = False
        for i in book:
            if i["id"] == id:
                print("Ma hsinh da ton tai vui long nhap ma khac")
                flag = True
                break
        if not flag:
            name = input("Nhap ten hoc sinh: ").title()
            math = float(input("Nhap diem toan: "))
            eng = float(input("Nhap diem tieng anh: "))
            book.append({
                "id": id,
                "name": name,
                "info": (math, eng)
            })
            print(f"Nhap thanh cong ID: {id}")
            break
def update_scores(book):
    while True:
        id = input("Nhap ma hoc sinh: ").strip().upper()
        flag = None
        for i in book:
            if i["id"] == id:
                flag = i
                break
        if flag is None:
            print("Yeu cau nhap lai ma: ")
            continue
        else:
            math = float(input("Nhap diem toan: "))
            eng = float(input("Nhap lai diem tieng anh: "))
            flag["info"] = (math, eng)
            print(f"Da cap nhat thanh cong sinh vien {id}")
            break

def delete_student(book):
    while True:
        id = input("Nhap ma hoc sinh can xoa: ").strip().upper()
        flag = None
        for i in book:
            if i["id"] == id:
                flag = i
                break
                
        if flag is None:
            print("Khong tim thay ma hoc sinh nay. Vui long nhap lai!")
            continue
        else:
            book.remove(flag)
            print(f"Da xoa thanh cong hoc sinh co ma ID: {id}")
            break
    
    
if __name__ =="__main__":
    while True:
        print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================0
              """)
        choice = int(input("Nhap lua chon cua ban: "))
        match choice:
            case 1:
                display_grades(grade_book)
            case 2:
                add_student(grade_book)
            case 3:
                update_scores(grade_book)
            case 4:
                delete_student(grade_book)
            case 5:
                print("Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!")
                break
            case _:
                print("Lua chon khong hop le. Vui long nhap lai")