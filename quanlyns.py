from datetime import date

class nhanvien:
    def __init__(self, manv, hoten, lcb):
        self.manv = manv
        self.hoten = hoten
        self.lcb = lcb
    def tinhluong(self):
        return self.lcb
    def hien_thi(self):
         print(self.manv, self.hoten, self.lcb, self.tinhluong())
    def __str__(self):
        return f"{self.manv} - {self.hoten} - lcb: {self.lcb}"
class nhanvienvp(nhanvien):
    def __init__(self, manv, hoten, lcb, songaylv, phucap):
        super().__init__(manv, hoten, lcb)
        self.songaylv = songaylv
        self.phucap = phucap
    def tinhluong(self):
        return super().tinhluong()/26 * self.songaylv + self.phucap
    def hien_thi(self):
        super().hien_thi()
        print(f"Phụ cấp: {self.phucap} vnd")
        print(f"Số ngày làm việc: {self.songaylv} day")
def nhap_nv():
        mnv = input("Mã nhân viên")
        ht = input("Họ tên")
        
        lcb = float(input("Lương cơ bản: "))
        while lcb <= 0:
            print("Lương cơ bản phải > 0, nhập lại!")
            lcb = float(input("Lương cơ bản: "))

        snlv = int(input("Số ngày làm việc: "))
        while snlv < 0 or snlv > 26:
            print("Số ngày làm việc chỉ từ 0 đến 26, nhập lại!")
            snlv = int(input("Số ngày làm việc: "))
        phucap = float(input("phụ cấp"))
        return nhanvienvp(mnv, ht, lcb, snlv, phucap)
def main():
        n = int(input("Nhập số lượng nhân viên"))
        ds = [nhap_nv() for _ in range(n)]
        ds.sort(key=lambda x:x.tinhluong())
        print("Danh sách nhân viên sắp xếp theo lương tăng dần")
        for nv in ds:
            nv.hien_thi()
main()



    
