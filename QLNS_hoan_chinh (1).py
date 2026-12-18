import sqlite3

db = "QLNS.db"


def ket_noi():
    conn = sqlite3.connect(db)

    conn.execute("""CREATE TABLE IF NOT EXISTS PhongBan (
        MaPB INTEGER PRIMARY KEY,
        TenPB TEXT NOT NULL)""")

    conn.execute("""CREATE TABLE IF NOT EXISTS NhanVien (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        HoTen TEXT NOT NULL,
        NgaySinh TEXT,
        GioiTinh TEXT,
        Luong REAL,
        MaPB INTEGER)""")

    # Du lieu mau: chi them neu bang dang rong
    rows = conn.execute("SELECT * FROM PhongBan").fetchall()
    if len(rows) == 0:
        conn.execute("INSERT INTO PhongBan VALUES (?, ?)", (1, "Kế toán"))
        conn.execute("INSERT INTO PhongBan VALUES (?, ?)", (2, "Nhân sự"))
        conn.execute("INSERT INTO PhongBan VALUES (?, ?)", (3, "Kinh doanh"))

    rows = conn.execute("SELECT * FROM NhanVien").fetchall()
    if len(rows) == 0:
        conn.execute(
            "INSERT INTO NhanVien (HoTen, NgaySinh, GioiTinh, Luong, MaPB) VALUES (?, ?, ?, ?, ?)",
            ("Nguyễn Văn Hùng", "1998-05-20", "Nam", 12000000, 1))
        conn.execute(
            "INSERT INTO NhanVien (HoTen, NgaySinh, GioiTinh, Luong, MaPB) VALUES (?, ?, ?, ?, ?)",
            ("Trần Thị Lan", "1997-10-10", "Nữ", 11000000, 2))
        conn.execute(
            "INSERT INTO NhanVien (HoTen, NgaySinh, GioiTinh, Luong, MaPB) VALUES (?, ?, ?, ?, ?)",
            ("Lê Minh Tâm", "2000-01-15", "Nam", 13000000, 3))
        conn.execute(
            "INSERT INTO NhanVien (HoTen, NgaySinh, GioiTinh, Luong, MaPB) VALUES (?, ?, ?, ?, ?)",
            ("Phạm Thu Hà", "1999-08-08", "Nữ", 10000000, 1))

    conn.commit()
    return conn


def them_nhan_vien(conn):
    ten = input("Họ tên: ")
    ngay_sinh = input("Ngày sinh (YYYY-MM-DD): ")
    gioi_tinh = input("Giới tính: ")
    luong = float(input("Lương: "))
    ma_pb = int(input("Mã phòng ban (1: Kế toán, 2: Nhân sự, 3: Kinh doanh): "))

    conn.execute(
        "INSERT INTO NhanVien (HoTen, NgaySinh, GioiTinh, Luong, MaPB) VALUES (?, ?, ?, ?, ?)",
        (ten, ngay_sinh, gioi_tinh, luong, ma_pb))
    conn.commit()
    print("-> Đã thêm nhân viên!")


def hien_thi_nhan_vien(conn):
    sql = """SELECT NhanVien.ID, NhanVien.HoTen, NhanVien.NgaySinh,
                    NhanVien.GioiTinh, NhanVien.Luong, PhongBan.TenPB
             FROM NhanVien
             JOIN PhongBan ON NhanVien.MaPB = PhongBan.MaPB
             ORDER BY NhanVien.ID"""
    rows = conn.execute(sql).fetchall()

    print("\nID   Họ tên               Ngày sinh    Giới tính  Lương       Phòng ban")
    print("-" * 85)
    for row in rows:
        print(row)


def tim_kiem(conn):
    tu_khoa = input("Nhập tên nhân viên hoặc tên phòng ban cần tìm: ")
    sql = """SELECT NhanVien.ID, NhanVien.HoTen, NhanVien.NgaySinh,
                    NhanVien.GioiTinh, NhanVien.Luong, PhongBan.TenPB
             FROM NhanVien
             JOIN PhongBan ON NhanVien.MaPB = PhongBan.MaPB
             WHERE NhanVien.HoTen LIKE ? OR PhongBan.TenPB LIKE ?
             ORDER BY NhanVien.HoTen"""
    rows = conn.execute(sql, ("%" + tu_khoa + "%", "%" + tu_khoa + "%")).fetchall()

    if len(rows) == 0:
        print("-> Không tìm thấy nhân viên!")
    else:
        for row in rows:
            print(row)


def cap_nhat_nhan_vien(conn):
    ma = input("Nhập ID nhân viên cần cập nhật: ")
    print("1. Cập nhật lương")
    print("2. Cập nhật phòng ban")
    chon = input("Chọn: ")

    if chon == "1":
        luong = float(input("Nhập lương mới: "))
        cur = conn.execute("UPDATE NhanVien SET Luong = ? WHERE ID = ?", (luong, ma))
        conn.commit()
        print("-> Đã cập nhật!" if cur.rowcount else "-> Không tìm thấy nhân viên!")
    elif chon == "2":
        ma_pb = int(input("Nhập mã phòng ban mới (1: Kế toán, 2: Nhân sự, 3: Kinh doanh): "))
        cur = conn.execute("UPDATE NhanVien SET MaPB = ? WHERE ID = ?", (ma_pb, ma))
        conn.commit()
        print("-> Đã cập nhật!" if cur.rowcount else "-> Không tìm thấy nhân viên!")
    else:
        print("-> Lựa chọn không hợp lệ!")


def xoa_nhan_vien(conn):
    ma = input("Nhập ID nhân viên cần xóa: ")
    cur = conn.execute("DELETE FROM NhanVien WHERE ID = ?", (ma,))
    conn.commit()
    print("-> Đã xóa!" if cur.rowcount else "-> Không tìm thấy nhân viên!")


def thong_ke_luong(conn):
    print("1. Tổng quỹ lương theo phòng ban")
    print("2. Lương trung bình theo phòng ban")
    chon = input("Chọn: ")

    if chon == "1":
        sql = """SELECT PhongBan.TenPB, SUM(NhanVien.Luong)
                 FROM PhongBan
                 JOIN NhanVien ON PhongBan.MaPB = NhanVien.MaPB
                 GROUP BY PhongBan.TenPB"""
    elif chon == "2":
        sql = """SELECT PhongBan.TenPB, AVG(NhanVien.Luong)
                 FROM PhongBan
                 JOIN NhanVien ON PhongBan.MaPB = NhanVien.MaPB
                 GROUP BY PhongBan.TenPB"""
    else:
        print("-> Lựa chọn không hợp lệ!")
        return

    rows = conn.execute(sql).fetchall()
    for ten_pb, luong in rows:
        print(ten_pb, luong)


def main():
    conn = ket_noi()

    chuc_nang = {
        "1": them_nhan_vien,
        "2": hien_thi_nhan_vien,
        "3": tim_kiem,
        "4": cap_nhat_nhan_vien,
        "5": xoa_nhan_vien,
        "6": thong_ke_luong
    }

    while True:
        print("\n===== QUAN LY NHAN SU =====")
        print("1. Thêm nhân viên")
        print("2. Hiển thị nhân viên kèm phòng ban")
        print("3. Tìm theo tên hoặc phòng ban")
        print("4. Cập nhật lương hoặc phòng ban theo ID")
        print("5. Xóa nhân viên theo ID")
        print("6. Thống kê tổng quỹ lương / lương trung bình theo phòng ban")
        print("0. Thoát")

        chon = input("Chọn chức năng: ")

        if chon == "0":
            break
        elif chon in chuc_nang:
            chuc_nang[chon](conn)
        else:
            print("-> Chọn sai, nhập lại!")

    conn.close()


main()
