# HỆ THỐNG KIỂM DUYỆT NỘI DUNG VIDEO TIKTOK

# Khởi tạo dữ liệu ban đầu
account_name = ""
video_title = ""
video_description = ""
hashtag_list = []

# MENU CHÍNH
while True:
 
print("\n================ MENU ================")
print("1. Nhập dữ liệu và xem báo cáo")
print("2. Chuẩn hóa tên tài khoản TikTok")
print("3. Kiểm tra hashtag hợp lệ")
print("4. Tìm kiếm và thay thế từ khóa")
print("5. Thoát chương trình")
print("======================================")

choice = input("Nhập lựa chọn của bạn: ")

# Kiểm tra lựa chọn có phải số hay không
if not choice.isdigit():
    print("Lựa chọn không hợp lệ. Vui lòng nhập số từ 1 đến 5.")
    continue

choice = int(choice)

match choice:

    # CHỨC NĂNG 1
    # Nhập dữ liệu và xem báo cáo thống kê
    case 1:

        print("\n===== NHẬP DỮ LIỆU VIDEO =====")

        account_name = input("Tên tài khoản: ")
        video_title = input("Tiêu đề video: ")
        video_description = input("Mô tả video: ")
        hashtag_input = input(
            "Danh sách hashtag (cách nhau bằng dấu phẩy): "
        )

        # Kiểm tra tài khoản rỗng
        if account_name.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        # Kiểm tra mô tả rỗng
        if video_description.strip() == "":
            print("Mô tả video không được rỗng")
            continue

        # Chuẩn hóa dữ liệu
        account_name = account_name.strip()

        video_title = video_title.strip().title()

        video_description = video_description.strip()

        # Xử lý hashtag

        raw_hashtag_list = hashtag_input.split(",")

        hashtag_list = []

        for hashtag in raw_hashtag_list:

            clean_hashtag = hashtag.strip()

            if clean_hashtag != "":
                hashtag_list.append(clean_hashtag)

        # Thống kê mô tả

        description_length = len(video_description)

        word_count = len(video_description.split())

        # Hiển thị báo cáo

        print("\n========== BÁO CÁO ==========")

        print("Tên tài khoản:", account_name)

        print("Tiêu đề video:", video_title)

        print("Mô tả video:", video_description)

        print("Độ dài mô tả:", description_length)

        print("Số lượng từ:", word_count)

        print("Danh sách hashtag:", hashtag_list)

        print("Số lượng hashtag:", len(hashtag_list))

        print("Mô tả chữ thường:")
        print(video_description.lower())

        print("Mô tả chữ hoa:")
        print(video_description.upper())

    # CHỨC NĂNG 2 Chuẩn hóa tên tài khoản TikTok
    case 2:
        print("\n===== CHUẨN HÓA TÀI KHOẢN =====")

        raw_account = input("Nhập tên tài khoản: ")

        # ---------------------------------------------
        # Kiểm tra rỗng
        # ---------------------------------------------

        if raw_account.strip() == "":
            print("Tên tài khoản không được rỗng")
            continue

        normalized_account = raw_account.strip().lower()

        # Thêm @ nếu chưa có
        if not normalized_account.startswith("@"):
            normalized_account = "@" + normalized_account

        print("Tên tài khoản ban đầu:", raw_account)

        print("Tên tài khoản sau chuẩn hóa:")
        print(normalized_account)

    # CHỨC NĂNG 3 Kiểm tra hashtag hợp lệ
    case 3:

        print("\n===== KIỂM TRA HASHTAG =====")

        hashtag = input("Nhập hashtag: ")

        hashtag = hashtag.strip()

        # Kiểm tra hashtag rỗng
        if hashtag == "":
            print("Hashtag không được rỗng")

        # Kiểm tra ký tự #
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")

        # Kiểm tra khoảng trắng
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")

        # Kiểm tra độ dài
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự")

        else:
            # Kiểm tra ký tự hợp lệ
            is_valid = True

            for char in hashtag[1:]:

                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    break

            if is_valid:

                print("Hashtag hợp lệ")

                hashtag_list.append(hashtag)

                print("Đã thêm hashtag vào danh sách")

            else:
                print(
                    "Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới"
                )

    # CHỨC NĂNG 4 Tìm kiếm và thay thế từ khóa

    case 4:

        print("\n===== TÌM KIẾM VÀ THAY THẾ =====")
        # Kiểm tra mô tả tồn tại chưa

        if video_description.strip() == "":
            print("Chưa có mô tả video để tìm kiếm")
            continue

        keyword = input("Nhập từ khóa cần tìm: ")

        replace_word = input("Nhập từ khóa thay thế: ")

        keyword = keyword.strip()

        replace_word = replace_word.strip()

        # Kiểm tra từ khóa tồn tại
        if keyword in video_description:

            count_keyword = video_description.count(keyword)

            new_description = video_description.replace(
                keyword,
                replace_word
            )

            print("\nMô tả sau khi thay thế:")
            print(new_description)

            print("Số lần xuất hiện:", count_keyword)

        else:
            print("Không tìm thấy từ khóa trong mô tả video")

    # CHỨC NĂNG 5 Thoát chương trình

    case 5:

        print("Thoát chương trình")

        break

    case _:

        print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")
```
