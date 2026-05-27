class NCC:
    def __init__(self, ma_ncc, ten_ncc, dia_chi):
        self.ma_ncc = ma_ncc
        self.ten_ncc = ten_ncc
        self.dia_chi = dia_chi


class Hang:
    def __init__(self, ten_hang, don_gia, so_luong):
        self.ten_hang = ten_hang
        self.don_gia = don_gia
        self.so_luong = so_luong

    def thanh_tien(self):
        return self.don_gia * self.so_luong

    def hien_thi(self):
        print(f"{self.ten_hang:10} {self.don_gia:<10} {self.so_luong:<10} {self.thanh_tien():<10.2f}")


class Phieu:
    def __init__(self, ma_phieu, ngay_lap, ma_ncc, ten_ncc, dia_chi):
        self.ma_phieu = ma_phieu
        self.ngay_lap = ngay_lap
        self.ncc = NCC(ma_ncc, ten_ncc, dia_chi)
        self.ds_hang = []

    def them_hang(self, ten_hang, don_gia, so_luong):
        hang = Hang(ten_hang, don_gia, so_luong)
        self.ds_hang.append(hang)

    def xuat_phieu(self):
        print("\n----------PHIEU NHAP HANG----------")
        print(f"Ma phieu: {self.ma_phieu:20} Ngay lap: {self.ngay_lap}")
        print(f"Ma NCC: {self.ncc.ma_ncc:20} Ten NCC: {self.ncc.ten_ncc}")
        print(f"Dia chi: {self.ncc.dia_chi}")

        tong_tien = 0

        print(f"{'Ten hang':10} {'Don gia':10} {'So luong':10} {'Thanh tien':10}")
        for hang in self.ds_hang:
            hang.hien_thi()
            tong_tien += hang.thanh_tien()
        print(f"Cong thanh tien: {tong_tien}")

def main():
    phieu = Phieu("PH001", "1/1/2007", "NCC1", "LG-Electronic", "Khu Cong nghhiep Nhu Quynh A")

    phieu.them_hang("TiVi", 30, 2)
    phieu.them_hang("Quat", 1.2, 3)
    phieu.them_hang("Mobi", 5, 10)

    phieu.xuat_phieu()


if __name__ == "__main__":
    main()

