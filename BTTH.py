ds_cau_thu = []

def tinh_diem_hieu_suat(so_tran, ban_thang, kien_tao):
    return (so_tran * 1) + (ban_thang * 3) + (kien_tao * 2)

def xep_loai_phong_do(diem):
    if diem < 15:
        return "Can thanh ly/Cho muon"
    elif diem < 30:
        return "Du bi chien luoc"
    elif diem < 50:
        return "Tru cot doi bong"
    else:
        return "Ngoi sao dang cap"

def tim_theo_ma(ma_ct):
    for ct in ds_cau_thu:
        if ct["ma_ct"].upper() == ma_ct.upper():
            return ct
    return None

def nhap_so_nguyen(thong_bao, min_value=0):
    while True:
        try:
            value = int(input(thong_bao))

            if value < min_value:
                print(f"Gia tri phai >= {min_value}")
                continue

            return value

        except ValueError:
            print("Vui long nhap dung dinh dang so!")

def hien_thi_danh_sach():
    if not ds_cau_thu:
        print("Danh sach cau thu dang trong!")
        return

    for ct in ds_cau_thu:
        print(
            f"{ct['ma_ct'] } | {ct['ho_ten']} | {ct['so_tran']} | {ct['ban_thang']} | {ct['kien_tao']} | {ct['diem_hieu_suat']} | {ct['phong_do']} "
        )    

def them_cau_thu():
    print("\n=== THEM CAU THU MOI ===")

    while True:
        ma_ct = input("Nhap ma cau thu: ").strip()

        if ma_ct == "":
            print("Ma cau thu khong duoc de trong!")
            continue

        if tim_theo_ma(ma_ct):
            print("Ma cau thu da ton tai!")
            continue

        break

    while True:
        ho_ten = input("Nhap ho ten: ").strip()

        if ho_ten == "":
            print("Ho ten khong duoc de trong!")
        else:
            break

    while True:
        so_tran = nhap_so_nguyen("Nhap so tran (0-50): ")

        if 0 <= so_tran <= 50:
            break

        print("So tran phai tu 0 den 50!")

    ban_thang = nhap_so_nguyen("Nhap so ban thang: ")
    kien_tao = nhap_so_nguyen("Nhap so kien tao: ")

    diem = tinh_diem_hieu_suat(
        so_tran,
        ban_thang,
        kien_tao
    )

    phong_do = xep_loai_phong_do(diem)

    cau_thu = {
        "ma_ct": ma_ct,
        "ho_ten": ho_ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_hieu_suat": diem,
        "phong_do": phong_do
    }

    ds_cau_thu.append(cau_thu)

    print("Them cau thu thanh cong!")

def cap_nhat_cau_thu():
    if not ds_cau_thu:
        print("Danh sach rong!")
        return

    ma_ct = input("Nhap ma cau thu can cap nhat: ")

    ct = tim_theo_ma(ma_ct)

    if not ct:
        print("Khong tim thay cau thu!")
        return

    while True:
        so_tran = nhap_so_nguyen("Nhap so tran moi (0-50): ")

        if 0 <= so_tran <= 50:
            break

        print("So tran phai tu 0 den 50!")

    ban_thang = nhap_so_nguyen("Nhap so ban thang moi: ")
    kien_tao = nhap_so_nguyen("Nhap so kien tao moi: ")

    ct["so_tran"] = so_tran
    ct["ban_thang"] = ban_thang
    ct["kien_tao"] = kien_tao

    ct["diem_hieu_suat"] = tinh_diem_hieu_suat(
        so_tran,
        ban_thang,
        kien_tao
    )

    ct["phong_do"] = xep_loai_phong_do(
        ct["diem_hieu_suat"]
    )

    print("Cap nhat thanh cong!")

def xoa_cau_thu():
    if not ds_cau_thu:
        print("Danh sach rong!")
        return

    ma_ct = input("Nhap ma cau thu can xoa: ")

    ct = tim_theo_ma(ma_ct)

    if not ct:
        print("Khong tim thay cau thu!")
        return

    xac_nhan = input(
        f"Ban chac chan muon xoa {ct['ho_ten']}? Y hoac N): "
    ).upper()

    if xac_nhan == "Y":
        ds_cau_thu.remove(ct)
        print("Da xoa thanh cong!")
    else:
        print("Da huy thao tac xoa.")


def menu():
    while True:


        print("QUAN LY CAU THU BONG DA")
    
        print("1. Hien thi danh sach cau thu")
        print("2. Tiep nhan cau thu moi")
        print("3. Cap nhat thong tin va chi so")
        print("4. Xoa cau thu")
        print("5. Tim kiem cau thu")
        print("6. Thong ke phan loai phong do")
        print("7. Danh gia phong do tu dong")
        print("8. Thoat")


        lua_chon = input("Nhap lua chon: ")

        match lua_chon:

            case "1":
                hien_thi_danh_sach()

            case "2":
                them_cau_thu()

            case "3":
                cap_nhat_cau_thu()
            case "4":

                xoa_cau_thu()
                
            case "8":
                print("Cam on da su dung chuong trinh!")
                break

            case _:
                print("Lua chon khong hop le!")

menu()