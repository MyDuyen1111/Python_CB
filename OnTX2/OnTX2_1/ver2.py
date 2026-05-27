from abc import ABC, abstractmethod

class Xe(ABC):
    def __init__(self, ma_xe, hang, nam_sx, gia_xe):
        self.ma_xe = ma_xe
        self.hang = hang
        self.nam_sx = nam_sx
        self.gia_xe = gia_xe

    @abstractmethod
    def hien_thi(self):
        pass


class XeMay(Xe):
    def __init__(self, ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe):
        super().__init__(ma_xe, hang, nam_sx, gia_xe)
        self.dung_tich = dung_tich
        self.loai_xe = loai_xe

    def hien_thi(self):
        print(f"{self.ma_xe:20} {self.hang:20} {self.nam_sx:<20} {self.gia_xe:<20} {self.dung_tich:<20} {self.loai_xe:20}")


class Gara():
    def __init__(self, ten_gara, dia_chi):
        self.ten_gara = ten_gara
        self.dia_chi = dia_chi
        self.ds_xe = []

    def nhap(self):
        n = int(input("Nhap so luong xe may: "))
        for i in range(n):
            print(f"\nNhap thong tin xe thu {i+1}: ")
            ma_xe = input("Ma xe: ")
            hang = input("Hang xe: ")
            nam_sx = int(input("Nam sx: "))
            gia_xe = float(input("Gia xe: "))
            dung_tich = float(input("Dung tich: "))
            loai_xe = input("Loai xe: ")

            xe = XeMay(ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe)
            self.ds_xe.append(xe)

    def hien_thi(self):
        print(f"{'Ma xe':20} {'Hang':20} {'Nam san xuat':20} {'Gia xe':20} {'Dung tich':20} {'Loai xe':20}")
        for xe in self.ds_xe:
            xe.hien_thi()

    def gia_max(self):
        max_gia = max(self.ds_xe, key = lambda xe: xe.gia_xe).gia_xe
        print("\nDANH SACH XE CO GIA CAO NHAT")
        print(f"{'Ma xe':20} {'Hang':20} {'Nam san xuat':20} {'Gia xe':20} {'Dung tich':20} {'Loai xe':20}")
        for xe in self.ds_xe:
            if xe.gia_xe == max_gia:
                xe.hien_thi()

    def sap_xep(self):
        ds_sort = sorted(self.ds_xe, key = lambda xe: (xe.nam_sx, -xe.gia_xe))
        print("\nDANH SACH SAU KHI SAP XEP")
        print(f"{'Ma xe':20} {'Hang':20} {'Nam san xuat':20} {'Gia xe':20} {'Dung tich':20} {'Loai xe':20}")
        for xe in ds_sort:
            xe.hien_thi()

    def ghi_file(self, filename):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for xe in self.ds_xe:
                    f.write(f"{xe.ma_xe}, {xe.hang}, {xe.nam_sx}, {xe.gia_xe}, {xe.dung_tich}, {xe.loai_xe}\n")
            print("\nGhi file thanh cong")
        except:
            print("\nLoi ghi file")

    def doc_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.ds_xe = []
                for line in f:
                    ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe = line.strip().split(', ')
                    xe = XeMay(ma_xe, hang, nam_sx, gia_xe, dung_tich, loai_xe)
                    self.ds_xe.append(xe)
            print("\nGhi file thanh cong")
        except:
            print("\nLoi ghi file")
        return self.ds_xe


def main():
    gara = Gara("", "")
    gara.nhap()

    print("\nDANH SACH XE MAY")
    gara.hien_thi()

    gara.gia_max()

    gara.sap_xep()

    gara.ghi_file("gara2.txt")
    gara_file = Gara("","")
    gara_file.doc_file("gara2.txt")
    print("DANH SACH DOC FILE")
    gara_file.hien_thi()

if __name__ == '__main__':
    main()