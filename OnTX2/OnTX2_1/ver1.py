from abc import ABC, abstractmethod

class Xe(ABC):
    def __init__ (self, ma_xe, hang, nam_sx, gia_xe):
        self.ma_xe = ma_xe
        self.hang = hang
        self.nam_sx = nam_sx
        self.gia_xe = gia_xe

    @abstractmethod
    def HienThi(self):
        pass


class XeMay(Xe):
    def __init__(self, ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe):
        super().__init__(ma_xe, hang, nam_sx, gia_xe)
        self.dung_tich = dung_tich
        self.loai_xe = loai_xe

    def HienThi(self):
        print(f"{self.ma_xe:15} {self.hang:15} {self.nam_sx:<15} {self.gia_xe:<15} {self.dung_tich:<15} {self.loai_xe:15}")


class Gara():
    def __init__(self, ten_gara, dia_chi):
        self.ten_gara = ten_gara
        self.dia_chi = dia_chi
        self.ds_xe = []

    def nhap(self):
        n = int(input("\nNhap so luong xe (n>3): "))
        for i in range(n):
            print (f"\nNhap thong tin cho xe thu {i+1}: ")
            ma_xe = input("Ma xe: ")
            hang = input("Hang: ")
            nam_sx = int(input("Nam san xuat: "))
            gia_xe = float(input("Gia xe: "))
            dung_tich = float(input("Dung tich: "))
            loai_xe = input("Loai xe: ")

            xe = XeMay(ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe)
            self.ds_xe.append(xe)

    def HienThi(self):
        print(f"{'Ma xe':15} {'Hang':15} {'Nam san xuat':15} {'Gia xe':15} {'Dung tich':15} {'Loai xe':15}")
        for xe in self.ds_xe:
            xe.HienThi()

    def GiaMax(self):
        gia_max = max(self.ds_xe, key = lambda xe: xe.gia_xe).gia_xe
        print(f"\n----------DANH SACH XE CO GIA CAO NHAT----------")
        print(f"{'Ma xe':15} {'Hang':15} {'Nam san xuat':15} {'Gia xe':15} {'Dung tich':15} {'Loai xe':15}")
        for xe in self.ds_xe:
            if xe.gia_xe == gia_max:
                xe.HienThi()

    def SapXep(self):
        ds_sort = sorted(self.ds_xe, key = lambda xe: (xe.nam_sx, -xe.gia_xe))
        print("\n----------DANH SACH XE MAY SAU KHI SAP XEP----------")
        print(f"{'Ma xe':15} {'Hang':15} {'Nam san xuat':15} {'Gia xe':15} {'Dung tich':15} {'Loai xe':15}")
        for xe in ds_sort:
            xe.HienThi()

    def GhiFile(self, filename):
        try:
            with open(filename, "w", encoding="utf-8") as f:
                for xe in self.ds_xe:
                    f.write(f"{xe.ma_xe}, {xe.hang}, {xe.nam_sx}, {xe.gia_xe}, {xe.dung_tich}, {xe.loai_xe}\n")
            print("\nGhi file thanh cong")
        except:
            print("\nLoi ghi file")

    def DocFile(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as f:
                self.ds_xe = []
                for line in f:
                    ma_xe, hang, nam_sx, gia_ca, dung_tich, loai_xe = line.strip().split(", ")
                    xe = XeMay(ma_xe, hang, int(nam_sx), float(gia_ca), float(dung_tich), loai_xe)
                    self.ds_xe.append(xe)
            print("\nDoc file thanh cong")
        except:
            print("\nLoi doc file")
        return self.ds_xe


def main():
    # ten_gara = input("Nhap ten gara: ")
    # dia_chi = input("Nhap dia chi gara: ")
    # gara = Gara(ten_gara, dia_chi)

    gara = Gara("", "")

    gara.nhap()

    print("\n----------DANH SACH XE MAY----------")
    gara.HienThi()

    gara.GiaMax()

    gara.SapXep()

    gara.GhiFile("gara1.txt")

    gara_file = Gara("", "")
    gara_file.DocFile("gara1.txt")
    print("\n----------DANH SACH DOC FILE----------")
    gara_file.HienThi()


if __name__ == "__main__":
    main()