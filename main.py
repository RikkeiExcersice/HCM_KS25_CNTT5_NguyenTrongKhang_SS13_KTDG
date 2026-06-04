employees = [
    {'id': 101, 'name': 'Nguyen Van A', 'salary': 10.0},
    {'id': 102, 'name': 'Le Thi B', 'salary': 15.5}
]
while True:
    print("""
===============================
        STAFF-MANAGER
===============================
    1. Thêm nhân viên mới
    2. Danh sách nhân viên 
    3. Xóa nhân viên khỏi hệ thống
    4. Thoát chương trình
""")
    choice = int(input('Mời bạn nhập lựa chọn (1-4): '))

    match choice:
        case 1:
            new_id =  101 + len(employees)
            new_name = input('Nhập tên nhân viên mới: ')
            new_salary = float(input('Nhập mức lương cho nhân viên mới: '))
            if new_salary <= 0 or new_salary == '' or new_name == '':
                print('Vui lòng nhập lại !')
            else:
                employees.append({
                    "id": new_id,
                    "name": new_name,
                    "salary": new_salary
                })
                print('Đã thêm thành công !')

        case 2:
            if len(employees) == 0:
                print('Danh sách trống !')
            else:
                print(f'{"ID":<10} | {"Tên nhân viên":<20} | {"Mức lương":<15}')
                print('-' * 50)
                for em in employees:
                    print(f'{em["id"]:<10} | {em["name"]:<20} | {em["salary"]:<15}')
                print('-' * 50)

        case 3:
            id_del = int(input('Nhập id nhân viên cần xóa: '))
            for em in employees:
                if em['id'] == id_del:
                    employees.remove(em)
                    break
            else:
                print('Không tìm thấy nhân viên !')
        
        case 4: 
            print('Đẫ thoát !')
            break
        case _:
            print('Nhập lại lựa chọn !')
