"""
Chức năngInputOutput1 – Thống kêTên TK, tiêu đề, mô tả, hashtag (str)Báo cáo chuẩn hóa + thống kê2 – Chuẩn hóa TKTên tài khoản (str)@ + lowercase3 – Kiểm tra hashtagMột hashtag (str)Hợp lệ/lý do lỗi4 – Tìm/Thay thếTừ tìm, từ thay thế (str)Mô tả mới + số lần xuất hiện5 – Thoát—Thông báo thoát
1.2 Đề xuất Giải pháp

Lưu trữ trạng thái: Dùng dict toàn cục video_data chứa tên TK, tiêu đề, mô tả, danh sách hashtag.
Phương thức Python dùng: strip(), title(), lower(), upper(), split(), join(), startswith(), replace(), count(), isalnum(), isdigit().
Kiểm tra dữ liệu: Validate trước khi xử lý; thông báo lỗi rõ ràng.
"""

ten_tai_khoan = ""
tieu_de = ""
mo_ta = ""
hashtags_str = ""  # Lưu hashtag dưới dạng chuỗi, cách nhau bởi dấu phẩy
 
# ============================================================
# VÒNG LẶP CHÍNH - HIỂN THỊ MENU VÀ XỬ LÝ LỰA CHỌN
# ============================================================
while True:
    print("\n" + "=" * 50)
    print("   HỆ THỐNG KIỂM DUYỆT NỘI DUNG VIDEO TIKTOK")
    print("=" * 50)
    print("  1. Nhập dữ liệu và xem báo cáo thống kê")
    print("  2. Chuẩn hóa tên tài khoản TikTok")
    print("  3. Kiểm tra hashtag hợp lệ")
    print("  4. Tìm kiếm và thay thế từ khóa trong mô tả")
    print("  5. Thoát chương trình")
    print("=" * 50)
 
    lua_chon_str = input("Nhập lựa chọn của bạn (1-5): ").strip()
 
    # --- Bẫy 4: Lựa chọn không phải số ---
    if not lua_chon_str.isdigit():
        print("⚠️  Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
        continue
 
    lua_chon = int(lua_chon_str)
 
    # --- Bẫy 3: Lựa chọn ngoài khoảng 1-5 ---
    if lua_chon < 1 or lua_chon > 5:
        print("⚠️  Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")
        continue
 
    # ============================================================
    # CHỨC NĂNG 1: NHẬP DỮ LIỆU VÀ XEM BÁO CÁO THỐNG KÊ
    # ============================================================
    if lua_chon == 1:
        print("\n--- NHẬP DỮ LIỆU VIDEO ---")
 
        # Nhập tên tài khoản
        ten_nhap = input("Nhập tên tài khoản: ")
 
        # Bẫy 1: Tên tài khoản rỗng
        if ten_nhap.strip() == "":
            print("❌ Tên tài khoản không được rỗng!")
            continue
 
        # Nhập tiêu đề video
        tieu_de_nhap = input("Nhập tiêu đề video: ")
 
        # Nhập mô tả video
        mo_ta_nhap = input("Nhập mô tả video: ")
 
        # Bẫy 2: Mô tả video rỗng
        if mo_ta_nhap.strip() == "":
            print("❌ Mô tả video không được rỗng!")
            continue
 
        # Nhập danh sách hashtag
        hashtags_nhap = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
 
        # --- Lưu dữ liệu vào biến toàn cục ---
        ten_tai_khoan = ten_nhap.strip()
        tieu_de = tieu_de_nhap.strip().title()
        mo_ta = mo_ta_nhap.strip()
        hashtags_str = hashtags_nhap
 
        # --- Chuẩn hóa hashtags: strip từng hashtag ---
        # Tách chuỗi hashtag bằng dấu phẩy, strip từng phần
        hashtags_chuan_hoa = ""
        dem_hashtag = 0
 
        # Dùng split để tách (cho phép dùng split theo yêu cầu xử lý chuỗi)
        for tag in hashtags_str.split(","):
            tag_sach = tag.strip()
            if tag_sach != "":
                dem_hashtag += 1
                if hashtags_chuan_hoa == "":
                    hashtags_chuan_hoa = tag_sach
                else:
                    hashtags_chuan_hoa = hashtags_chuan_hoa + ", " + tag_sach
 
        # --- Tính độ dài mô tả ---
        do_dai_mo_ta = len(mo_ta)
 
        # --- Đếm số từ trong mô tả ---
        so_tu_mo_ta = 0
        for tu in mo_ta.split():
            so_tu_mo_ta += 1
 
        # --- Chuyển mô tả sang chữ thường và chữ hoa ---
        mo_ta_thuong = mo_ta.lower()
        mo_ta_hoa = mo_ta.upper()
 
        # --- Hiển thị báo cáo thống kê ---
        print("\n" + "=" * 50)
        print("          BÁO CÁO THỐNG KÊ VIDEO")
        print("=" * 50)
        print(f"  Tên tài khoản (sau chuẩn hóa) : {ten_tai_khoan}")
        print(f"  Tiêu đề (sau chuẩn hóa)       : {tieu_de}")
        print(f"  Mô tả (sau chuẩn hóa)          : {mo_ta}")
        print(f"  Độ dài mô tả                   : {do_dai_mo_ta} ký tự")
        print(f"  Số từ trong mô tả              : {so_tu_mo_ta} từ")
        print(f"  Danh sách hashtag (chuẩn hóa)  : {hashtags_chuan_hoa}")
        print(f"  Số lượng hashtag               : {dem_hashtag}")
        print(f"  Mô tả chữ thường               : {mo_ta_thuong}")
        print(f"  Mô tả chữ hoa                  : {mo_ta_hoa}")
        print("=" * 50)
 
    # ============================================================
    # CHỨC NĂNG 2: CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK
    # ============================================================
    elif lua_chon == 2:
        print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
 
        # Kiểm tra đã có dữ liệu chưa
        if ten_tai_khoan == "":
            print("⚠️  Chưa có dữ liệu! Vui lòng nhập dữ liệu ở chức năng 1 trước.")
            continue
 
        # Chuẩn hóa: thêm @ ở đầu, chuyển thành chữ thường
        ten_chuan_hoa = "@" + ten_tai_khoan.lower()
 
        print(f"  Tên tài khoản ban đầu  : {ten_tai_khoan}")
        print(f"  Tên tài khoản chuẩn hóa: {ten_chuan_hoa}")
 
    # ============================================================
    # CHỨC NĂNG 3: KIỂM TRA HASHTAG HỢP LỆ
    # ============================================================
    elif lua_chon == 3:
        print("\n--- KIỂM TRA HASHTAG HỢP LỆ ---")
 
        hashtag_kiem_tra = input("Nhập hashtag cần kiểm tra: ")
 
        # Biến cờ để theo dõi tính hợp lệ
        hop_le = True
        ly_do_loi = ""
 
        # Quy tắc 1: Hashtag không được rỗng
        if hashtag_kiem_tra.strip() == "":
            hop_le = False
            ly_do_loi = "Hashtag không được rỗng."
 
        # Quy tắc 2: Phải bắt đầu bằng ký tự #
        elif not hashtag_kiem_tra.startswith("#"):
            hop_le = False
            ly_do_loi = "Hashtag phải bắt đầu bằng ký tự '#'."
 
        # Quy tắc 3: Không được chứa khoảng trắng
        elif " " in hashtag_kiem_tra:
            hop_le = False
            ly_do_loi = "Hashtag không được chứa khoảng trắng."
 
        # Quy tắc 4: Phải có ít nhất 2 ký tự (bao gồm #)
        elif len(hashtag_kiem_tra) < 2:
            hop_le = False
            ly_do_loi = "Hashtag phải có ít nhất 2 ký tự (bao gồm '#')."
 
        # Quy tắc 5: Ký tự sau # chỉ là chữ cái, số hoặc dấu gạch dưới
        else:
            phan_sau = hashtag_kiem_tra[1:]  # Bỏ ký tự # ở đầu
            ky_tu_khong_hop_le = ""
            for ky_tu in phan_sau:
                if not (ky_tu.isalnum() or ky_tu == "_"):
                    ky_tu_khong_hop_le = ky_tu
                    break
 
            if ky_tu_khong_hop_le != "":
                hop_le = False
                ly_do_loi = f"Hashtag chứa ký tự không hợp lệ: '{ky_tu_khong_hop_le}'. Chỉ dùng chữ cái, số hoặc dấu gạch dưới sau '#'."
 
        # --- Hiển thị kết quả kiểm tra ---
        if hop_le:
            print(f"✅ Hashtag hợp lệ: {hashtag_kiem_tra}")
 
            # Thêm hashtag vào danh sách hiện tại
            if hashtags_str.strip() == "":
                hashtags_str = hashtag_kiem_tra
            else:
                hashtags_str = hashtags_str + ", " + hashtag_kiem_tra
 
            print(f"   Đã thêm vào danh sách hashtag hiện tại.")
            print(f"   Danh sách hashtag hiện tại: {hashtags_str}")
        else:
            print(f"❌ Hashtag không hợp lệ!")
            print(f"   Lý do: {ly_do_loi}")
 
    # ============================================================
    # CHỨC NĂNG 4: TÌM KIẾM VÀ THAY THẾ TỪ KHÓA TRONG MÔ TẢ
    # ============================================================
    elif lua_chon == 4:
        print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
 
        # Kiểm tra đã có dữ liệu mô tả chưa
        if mo_ta == "":
            print("⚠️  Chưa có dữ liệu mô tả! Vui lòng nhập dữ liệu ở chức năng 1 trước.")
            continue
 
        print(f"  Mô tả hiện tại: {mo_ta}")
 
        tu_can_tim = input("Nhập từ khóa cần tìm: ")
        tu_thay_the = input("Nhập từ khóa thay thế: ")
 
        # Đếm số lần từ khóa xuất hiện trong mô tả
        so_lan_xuat_hien = mo_ta.count(tu_can_tim)
 
        if so_lan_xuat_hien == 0:
            print(f"⚠️  Không tìm thấy từ khóa '{tu_can_tim}' trong mô tả video.")
        else:
            # Thực hiện thay thế
            mo_ta_sau_thay_the = mo_ta.replace(tu_can_tim, tu_thay_the)
 
            # Cập nhật lại mô tả
            mo_ta = mo_ta_sau_thay_the
 
            print(f"✅ Tìm thấy '{tu_can_tim}' xuất hiện {so_lan_xuat_hien} lần.")
            print(f"   Mô tả sau khi thay thế: {mo_ta}")
 
    # ============================================================
    # CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH
    # ============================================================
    elif lua_chon == 5:
        print("\n👋 Thoát chương trình. Tạm biệt!")
        break