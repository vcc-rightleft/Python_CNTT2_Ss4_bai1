
tong_tien_ban_dau = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
if tong_tien_ban_dau >= 500000:
    tien_giam_gia = int(tong_tien_ban_dau * 0.1)
else:
    tien_giam_gia = 0
tong_tien_phai_tra = tong_tien_ban_dau - tien_giam_gia
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {tien_giam_gia} VND")
print(f"Tổng tiền khách phải trả: {tong_tien_phai_tra} VND")