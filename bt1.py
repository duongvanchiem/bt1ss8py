while True:
    print("\n" + "=" * 50)
    print("      HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK")
    print("=" * 50)
    print("1. Nhập và phân tích thông tin video")
    print("2. Chuẩn hóa tên tài khoản")
    print("3. Kiểm tra tính hợp lệ của hashtag")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    choice = input("\nMời bạn chọn chức năng (1-5): ")
    # kiểm tra menu
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
        continue
    choice = int(choice)
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
        continue
    if choice == 1:
        username = input("Nhập tên tài khoản: ")
        title = input("Nhập tiêu đề video: ")
        description = input("Nhập mô tả video: ")
        hashtag_input = input("Nhập danh sách hashtag (cách nhau bằng dấu phẩy): ")
     # Kiểm tra tên tài khoản rỗng
        if username.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        # Kiểm tra mô tả rỗng
        if description.strip() == "":
            print("Mô tả video không được rỗng")
            continue
        # Chuẩn hóa dữ liệu
        username = username.strip()
        title = title.strip().title()
        description = description.strip()
        hashtags = hashtag_input.split(",")
        # Xóa khoảng trắng hashtag
        clean_hashtags = []
        for tag in hashtags:
            clean_hashtags.append(tag.strip())
        hashtags = clean_hashtags
        # THỐNG KÊ
        print("\n===== BÁO CÁO THỐNG KÊ =====")
        print("Tên tài khoản:", username)
        print("Tiêu đề video:", title)
        print("Mô tả video:", description)
        print("Độ dài mô tả:", len(description))
        print("Số lượng từ:", len(description.split()))
        print("Danh sách hashtag:", hashtags)
        print("Số lượng hashtag:", len(hashtags))
        print("Mô tả chữ thường:")
        print(description.lower())
        print("Mô tả chữ hoa:")
        print(description.upper())
    elif choice == 2:
        account = input("Nhập tên tài khoản: ")
        if account.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue
        print("Tên tài khoản ban đầu:", account)
        normalized = normalize_username(account)
        print("Tên tài khoản chuẩn hóa:", normalized)
    elif choice == 3:
        tag = input("Nhập hashtag cần kiểm tra: ")
        is_valid, message = validate_hashtag(tag)
        print(message)
        # Nếu hợp lệ thì thêm vào danh sách
        if is_valid:
            hashtags.append(tag)
            print("Đã thêm hashtag vào danh sách hiện tại.")
    elif choice == 4:
        # Kiểm tra đã có mô tả chưa
        if description == "":
            print("Chưa có mô tả video để tìm kiếm.")
            continue
        old_word = input("Nhập từ khóa cần tìm: ")
        new_word = input("Nhập từ khóa thay thế: ")
        if old_word in description:
            count = description.count(old_word)
            description = description.replace(old_word, new_word)
            print("\nMô tả sau khi thay thế:")
            print(description)
            print("Số lần xuất hiện:", count)
        else:
            print("Không tìm thấy từ khóa trong mô tả.")
    elif choice == 5:

        print("Thoát chương trình")
        break