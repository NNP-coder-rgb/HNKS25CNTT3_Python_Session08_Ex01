option = 0

name_account = ""
video_title = ""
description = ""
is_data_loaded = False

while option != 5:
    print('+===============================================+')
    print('|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK       |')
    print('+===============================================+')
    print('| 1. Nhập và phân tích thông tin video          |')
    print('| 2. Chuẩn hóa tên tài khoản                    |')
    print('| 3. Kiểm tra tính hợp lệ của hashtag           |')
    print('| 4. Tìm kiếm và thay thế từ khóa trong mô tả   |')
    print('| 5. Thoát chương trình                         |')
    print('+===============================================+')

    option = int(input('> Mời bạn chọn chức năng (1-5): '))

    match option:
        case 1:
            name_account = input('Nhập vào tên tài khoản người đăng video: ')
            video_title = input('Nhập vào tiêu đề của video: ')
            description = input('Nhập vào mô tả của video: ')
            list_hashtag = input('Nhập vào danh sách hashtag(cách nhau bởi dấu(,)): ')

            if not name_account.strip():
                print("[LỖI] Tên tài khoản không được rỗng!")
                continue
                
            if not description.strip():
                print("[LỖI] Mô tả video không được rỗng!")
                continue

            new_list_hashtag = list_hashtag.split(',')
            list_des = description.split()

            is_data_loaded = True

            print('\n========== BÁO CÁO THỐNG KÊ ==========')
            print(f'- Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối: {name_account.strip()}')
            print(f'- Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {video_title.strip().title()}')
            print(f'- Mô tả sau khi loại bỏ khoảng trắng là: {description.strip()}')
            print(f'- Độ dài mô tả video là: {len(description.strip())}')
            print(f'- Số lượng từ trong mô tả video {len(list_des)}')
            print(f'- Danh sách hashtag sau khi chuẩn hóa khoảng trắng là: ')
            for i in range(len(new_list_hashtag)):
                 print(f'+ {new_list_hashtag[i].strip()}')
            print(f'- Số lượng hashtag: {len(list_hashtag.split(','))}')
            print(f'- Mô tả chuẩn hóa theo chữ thường là: {description.lower()}')
            print(f'- Mô tả chuẩn hóa theo chữ hoa là: {description.upper()}\n')

        case 2:
            if is_data_loaded == False:
                print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu video trước!")
                continue
                
            print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
            print(f"Tên tài khoản ban đầu: \"{name_account}\"")
            name = f"@{name_account.strip().lower().replace('@',"")}"
            print(f"Tên tài khoản sau khi được chuẩn hoá: \"{name}\"")
        case 3:
            if is_data_loaded == False:
                print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu video trước!")
                continue
                
            print("\n--- KIỂM TRA TÍNH HỢP LỆ CỦA HASHTAG ---")
            new_hashtag = input("Nhập một hashtag mới cần kiểm tra: ").strip()
            
            if not new_hashtag:
                print("[THÔNG BÁO] Hashtag không hợp lệ: Không được để rỗng!")
            elif not new_hashtag.startswith('#'):
                print("[THÔNG BÁO] Hashtag không hợp lệ: Phải bắt đầu bằng ký tự #")
            elif " " in new_hashtag:
                print("[THÔNG BÁO] Hashtag không hợp lệ: Không được chứa khoảng trắng!")
            elif len(new_hashtag) < 2:
                print("[THÔNG BÁO] Hashtag không hợp lệ: Phải có ít nhất 2 ký tự (gồm cả #)")
            else:
                content_after_hashtag = new_hashtag[1:]
                is_valid = True

                for char in content_after_hashtag:
                    if not (char.isalnum() or char == '_'):
                        is_valid = False
                        break
                
                if is_valid:
                    print("[THÔNG BÁO] Hashtag hợp lệ!")
                    if not list_hashtag.strip():
                        list_hashtag = new_hashtag
                    else:
                        list_hashtag += "," + new_hashtag

                    new_list_hashtag = list_hashtag.split(',')
                    print("- Danh sách hashtag hiện tại sau khi thêm:")
                    for i in range(len(new_list_hashtag)):
                        print(f"+ {new_list_hashtag[i].strip()}")
                else:
                    print("[THÔNG BÁO] Hashtag không hợp lệ: Chỉ chứa chữ, số hoặc dấu gạch dưới (_)")

        case 4:
            if is_data_loaded == False:
                print("[CẢNH BÁO] Vui lòng chạy Chức năng 1 để nhập dữ liệu video trước!")
                continue
                
            print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ ---")
            search_keyword = input("Nhập từ khóa cần tìm: ")
            replace_keyword = input("Nhập từ khóa thay thế: ")
            
            if search_keyword in description:
                occurrence_count = description.count(search_keyword)
                description = description.replace(search_keyword, replace_keyword)
                
                print("\n[KẾT QUẢ THÀNH CÔNG]")
                print(f"+ Số lần từ khóa \"{search_keyword}\" xuất hiện: {occurrence_count} lần")
                print(f"+ Mô tả video sau khi thay thế: {description}")
                list_des = description.split()
            else:
                print(f"[THÔNG BÁO] Không tìm thấy từ khóa \"{search_keyword}\" trong mô tả video.")

        case 5:
            print("\nThoát chương trình thành công. Tạm biệt!")
            
        case _:
            print("[LỖI] Lựa chọn không hợp lệ! Vui lòng nhập lại số từ 1 đến 5.")