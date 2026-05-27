from abc import ABC, abstractmethod

class SinhVien(ABC):
    def __init__(self, ma_sv, ho_ten, ngay_sinh, diem_tb):
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.ngay_sinh = ngay_sinh
        self.diem_tb = diem_tb

    @abstractmethod
    def hien_thi(self):
        pass


class SinhVienChinhQuy(SinhVien):
    def __init__(self, ma_sv, ho_ten, ngay_sinh, diem_tb, nganh_hoc, hoc_bong):
        super().__init__(ma_sv, ho_ten, ngay_sinh, diem_tb)
        self.nganh_hoc = nganh_hoc
        self.hoc_bong = hoc_bong

    def hien_thi(self):
        print(f"{self.ma_sv:20} {self.ho_ten:20} {self.ngay_sinh:20} {self.diem_tb:<20} {self.nganh_hoc:20} {self.hoc_bong:20}")


class TruongDaiHoc():
    def __init__(self, ten_truong):
        self.ten_truong = ten_truong
        self.ds_sv = []

    def nhap(self):
        n = int(input("Nhap so luong sinh vien: "))
        for i in range(n):
            print(f"\nNhap thong tin cho sinh vien thu {i+1}: ")
            ma_sv = input("Ma sinh vien: ")
            ho_ten = input("Ho ten: ")
            ngay_sinh = input("Ngay sinh: ")
            diem_tb = float(input("Diem trung binh: "))
            nganh_hoc = input("Nganh hoc: ")
            hoc_bong = input("Hoc bong (co/khong): ")
            sv = SinhVienChinhQuy(ma_sv, ho_ten, ngay_sinh, diem_tb, nganh_hoc, hoc_bong.lower())
            self.ds_sv.append(sv)

    def hien_thi(self):
        print(f"{'Ma sinh vien':20} {'Ho ten':20} {'Ngay sinh':20} {'Diem trung binh':20} {'Nganh hoc':20} {'Hoc bong':20}")
        for sv in self.ds_sv:
            sv.hien_thi()

    def tim(self):
        masv = input("\nNhap ma sinh vien can tim: ")
        kt = False
        for sv in self.ds_sv:
            if sv.ma_sv == masv:
                print("Thong tin sinh vien can tim:")
                print(f"{'Ma sinh vien':20} {'Ho ten':20} {'Ngay sinh':20} {'Diem trung binh':20} {'Nganh hoc':20} {'Hoc bong':20}")
                sv.hien_thi()
                kt = True
                break
        if kt == False:
            print("Khong tim thay sinh vien can tim")

    def thong_ke(self):
        self.ds_hb = []
        dem = 0
        for sv in self.ds_sv:
            if sv.hoc_bong == 'co':
                self.ds_hb.append(sv)
                dem += 1
        if dem == 0:
            print("\nKhong co sinh vien nao co hoc bong")
        else:
            print(f"\nSo sinh vien co hoc bong la: {dem}")
            print("DANH SACH SINH VIEN CO HOC BONG")
            print(f"{'Ma sinh vien':20} {'Ho ten':20} {'Ngay sinh':20} {'Diem trung binh':20} {'Nganh hoc':20} {'Hoc bong':20}")
            for sv in self.ds_hb:
                sv.hien_thi()

    def sap_xep(self):
        ds_sorted = sorted(self.ds_sv, key = lambda sv: (-sv.diem_tb, sv.ma_sv))
        print("\nDANH SACH SINH VIEN SAU KHI SAP XEP")
        print(f"{'Ma sinh vien':20} {'Ho ten':20} {'Ngay sinh':20} {'Diem trung binh':20} {'Nganh hoc':20} {'Hoc bong':20}")
        for sv in ds_sorted:
            sv.hien_thi()

    def ghi_file(self, filename):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for sv in self.ds_sv:
                    f.write(f"{sv.ma_sv}, {sv.ho_ten}, {sv.ngay_sinh}, {sv.diem_tb}, {sv.nganh_hoc}, {sv.hoc_bong:}\n")
            print("\nGhi file thanh cong")
        except:
            print("\nLoi ghi file")

    def doc_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.ds_sv = []
                for line in f:
                    ma_sv, ho_ten, ngay_sinh, diem_tb, nganh_hoc, hoc_bong = line.strip().split(", ")
                    sv = SinhVienChinhQuy(ma_sv, ho_ten, ngay_sinh, float(diem_tb), nganh_hoc, hoc_bong)
                    self.ds_sv.append(sv)
            print("\nDoc file thanh cong")
        except:
            print("\nLoi doc file")
        return self.ds_sv


def main():
    truong = TruongDaiHoc("HaUI")
    truong.nhap()

    print("\nDANH SACH SINH VIEN")
    truong.hien_thi()

    truong.tim()

    truong.thong_ke()

    truong.sap_xep()

    truong.ghi_file("sinhvien1.txt")

    truong_file = TruongDaiHoc("")
    truong_file.doc_file("sinhvien1.txt")
    print("DANH SACH DOC FILE")
    truong_file.hien_thi()


if __name__ == "__main__":
    main()