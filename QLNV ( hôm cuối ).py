from datetime import date

class NhanVien:
    def __init__(self, hoten, nam_vao_lam):
        self.hoten = hoten
        self.nam_vao_lam = nam_vao_lam

    def tinh_tham_nien(self):
        nam_hien_tai = date.today().year
        return nam_hien_tai - self.nam_vao_lam

    def hien_thi(self):
        print(self.hoten, self.nam_vao_lam,  self.tinh_tham_nien())

class NhanVienBanHang(NhanVien):
    def __init__(self, manv, hoten, nam_vao_lam, doanh_so):
        super().__init__(hoten, nam_vao_lam)
        self.manv = manv
        self.doanh_so = doanh_so  

    def tinh_thuong(self):
        if self.doanh_so >= 500:
            return self.doanh_so * 0.10   # Doanh số >= 500: thưởng 10%
        elif self.doanh_so >= 300:
            return self.doanh_so * 0.07   # 300 <= Doanh số < 500: thưởng 7%
        elif self.doanh_so >= 100:
            return self.doanh_so * 0.05   # 100 <= Doanh số < 300: thưởng 5%
        else:
            return 0.0                    # Doanh số < 100: không thưởng



    def hien_thi(self):
        print(f"Mã NV: {self.manv}")
        super().hien_thi() 
        print(f"Doanh số: {self.doanh_so} triệu")
        print(f"Tiền thưởng: {self.tinh_thuong():.2f} triệu")






def nhap_nv():
    manv = input("Nhập mã nhân viên: ")
    hoten = input("Nhập họ tên: ")
    
    nam_hien_tai = date.today().year
    nam_vao_lam = int(input("Nhập năm vào làm: "))
    while nam_vao_lam > nam_hien_tai or nam_vao_lam < 1900:
        print(f"Năm vào làm không hợp lệ (phải từ 1900 đến {nam_hien_tai}), vui lòng nhập lại!")
        nam_vao_lam = int(input("Nhập năm vào làm: "))

    doanh_so = float(input("Nhập doanh số (triệu đồng): "))
    while doanh_so < 0:
        print("Doanh số phải >= 0, vui lòng nhập lại!")
        doanh_so = float(input("Nhập doanh số (triệu đồng): "))

    return NhanVienBanHang(manv, hoten, nam_vao_lam, doanh_so)



def main():
    n = int(input("Nhập số lượng nhân viên bán hàng: "))
    ds = [nhap_nv() for _ in range(n)]
    ds.sort(key=lambda x:x.tinhluong())
    print("DANH SÁCH NHÂN VIÊN BÁN HÀNG ")
    for nv in ds:
        nv.hien_thi()
    main()
