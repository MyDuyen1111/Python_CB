class XeHoi:
    def __init__(self, ma_xe, ten_xe, hang_xe, loai_xe, nam_sx, gia_ban, cong_suat):
        self.ma_xe = ma_xe
        self.ten_xe = ten_xe
        self.hang_xe = hang_xe
        self.loai_xe = loai_xe
        self.nam_sx = nam_sx
        self.gia_ban = gia_ban
        self.cong_suat = cong_suat

    def nhap(self):
            self.ma_xe = input("Nhap ma xe: ")
            self.ten_xe = input("Nhap ten xe: ")
            self.hang_xe = input("Nhap hang xe: ")
            self.loai_xe = input("Nhap loai xe: ")
            self.nam_sx = int(input("Nhap nam san xuat: "))
            self.gia_ban = float(input("Nhap gia ban: "))
            self.cong_suat = float(input("Nhap cong suat: "))

    def __str__(self):
        return (f"Ma xe: {self.ma_xe}, Ten xe: {self.ten_xe}, Hang xe: {self.hang_xe}, Loai xe: {self.loai_xe}, Nam SX: {self.nam_sx}, Gia ban: {self.gia_ban}, Cong suat: {self.cong_suat}")

    def __eq__(self, other):
        return ((self.loai_xe == other.loai_xe) and abs(self.cong_suat - other.cong_suat) <= 50)

    def __add__(self, other):
        if self.loai_xe != other.loai_xe:
            raise ValueError ("Khong the cong hai xe khac loai")

        ma_moi = "GOP" + self.ma_xe + " " + other.ma_xe
        ten_moi = "Xe gop"
        hang_moi = "Mixed"
        loai_moi = self.loai_xe
        nam_moi = max(self.nam_sx, other.nam_sx)
        gia_moi = self.gia_ban + other.gia_ban
        cong_suat_moi = self.cong_suat + other.cong_suat

        return XeHoi(ma_moi, ten_moi, hang_moi, loai_moi, nam_moi, gia_moi, cong_suat_moi)

    def __lt__(self, other):
        return self.gia_ban < other.gia_ban

    def __gt__(self, other):
        return self.cong_suat > other.cong_suat

def ghi_file(ds_xe, filename):
    try:
        with open(filename, 'w', encoding="utf-8") as f:
            for xe in ds_xe:
                f.write(str(xe) + "\n")
    except:
        print("Loi ghi file")

def doc_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        noi_dung = f.read()
        print(noi_dung)

def main():
    ds_xe = []
    n = int(input("Nhap so luong xe: "))
    for i in range(n):
        print(f"\nNhap thong tin xe thu {i + 1}: ")
        xe = XeHoi("", "", "", "", 0, 0, 0)
        xe.nhap()
        ds_xe.append(xe)

    print("\n=== DANH SACH XE ===")
    for xe in ds_xe:
        print(xe)

    if n >= 2:
        print("\n=== MINH HOA TOAN TU == ===")
        if ds_xe[0] == ds_xe[1]:
            print("Hai xe duoc coi la giong nhau")
        else:
            print("Hai xe khong giong nhau")

        print("\n=== MINH HOA TOAN TU + ===")
        try:
            xe_moi = ds_xe[0] + ds_xe[1]
            print("Cong hai xe thanh cong. Xe moi la:")
            print(xe_moi)
        except ValueError as e:
            print(e)

        print("\n=== MINH HOA TOAN TU < ===")
        if ds_xe[0] < ds_xe[1]:
            print("Xe thu nhat co gia ban nho hon xe thu hai")
        else:
            print("Xe thu nhat khong co gia ban nho hon xe thu hai")

        print("\n=== MINH HOA TOAN TU > ===")
        if ds_xe[0] > ds_xe[1]:
            print("Xe thu nhat co cong suat lon hon xe thu hai")
        else:
            print("Xe thu nhat khong co cong suat lon hon xe thu hai")

    print("\n=== DANH SACH SAU KHI SAP XEP ===")
    ds_xe.sort(key=lambda x: (x.gia_ban, -x.cong_suat))

    for xe in ds_xe:
        print(xe)

    ghi_file(ds_xe, "xehoi.txt")

    print("\n=== NOI DUNG DOC TU FILE ===")
    doc_file("xehoi.txt")


if __name__ == "__main__":
    main()