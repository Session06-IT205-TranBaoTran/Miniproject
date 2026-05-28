total_of_laptop = 14
total_of_phone = 25
total_of_tablet = 17

while True:
    print('\n--- MENU STORE ---')
    print('1.Xem báo cáo tồn kho.')
    print('2. Nhập kho.')
    print('3. Xuất kho.')
    print('4. Cảnh báo hàng tồn kho thấp.')
    print('5. Thoát chương trình.')

    user_enter = int(input('Nhập vào lựa chọn của bạn: '))

    if user_enter == 1:
        print('--- SỐ LƯỢNG TỒN KHO ---\n')
        print(f'1.Laptop: {total_of_laptop}')
        print(f'2.Phone: {total_of_phone}')
        print(f'3.Tablet: {total_of_tablet}')
    elif user_enter == 2:
        print('\n--- BẠN HÃY CHỌN SẢN PHẨM MUỐN NHẬP ---\n')
        print('1. Laptop')
        print('2. Phone')
        print('3. Tablet')

        user = int(input('Nhập lựa chọn của bạn: '))

        if user == 1:
            user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            while user_input_quantity < 0:
                print('Số lượng không hợp lệ, vui lòng nhập lại!')
                user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            total_of_laptop += user_input_quantity
        elif user == 2:
            user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            while user_input_quantity < 0:
                print('Số lượng không hợp lệ, vui lòng nhập lại!')
                user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            total_of_phone += user_input_quantity
        elif user == 3:
            user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            while user_input_quantity < 0:
                print('Số lượng không hợp lệ, vui lòng nhập lại!')
                user_input_quantity = int(input('Nhập số lượng cần thêm: '))
            total_of_tablet += user_input_quantity
        else:
            print('Lựa chọn không hợp lệ!')

    elif user_enter == 3:
        print('\n--- BẠN HÃY CHỌN SẢN PHẨM MUỐN XUẤT ---')
        print('1. Laptop')
        print('2. Phone')
        print('3. Tablet')

        user = int(input('Nhập lựa chọn của bạn: '))

        if user == 1:
            user_input_quantity = int(input('Nhập số lượng muốn lấy: '))
            if total_of_laptop < user_input_quantity :
                print(f'Không đủ hàng! Số lượng hiện tại là {total_of_laptop}')
            else:
                total_of_laptop -= user_input_quantity
        elif user == 2:
            user_input_quantity = int(input('Nhập số lượng muốn lấy: '))
            if total_of_phone < user_input_quantity :
                print(f'Không đủ hàng! Số lượng hiện tại là {total_of_phone}')
            else:
                total_of_phone -= user_input_quantity
        elif user == 3:
            user_input_quantity = int(input('Nhập số lượng muốn lấy: '))
            if total_of_tablet  < user_input_quantity :
                print(f'Không đủ hàng! Số lượng hiện tại là {total_of_tablet}')
            else:
                total_of_tablet -= user_input_quantity
        else:
            print('Lựa chọn không hợp lệ!')

    elif user_enter == 4:
        if total_of_laptop < 10:
            print(f'[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {total_of_laptop} sản phẩm)')
        if total_of_phone < 10:
            print(f'[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {total_of_phone} sản phẩm)')  
        if total_of_tablet < 10:
            print(f'[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {total_of_tablet} sản phẩm)')
    elif user_enter == 5:
        print('Thoát chương trình !')
        break
    else:
        print('Lựa chọn không hợp lệ !')
        continue