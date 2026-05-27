def nhap():
    ds = []
    n = int(input("Nhap so luong sinh vien: "))
    for i in range(n):
        print(f"Nhap thong tin cua sinh vien thu {i+1}")
        ma = input("Ma sinh vien: ")
        hoten = input("Ho ten: ")
        py = int(input("Diem python: "))
        csdl = int(input("Diem csdl: "))

        sv = {
            "masv": ma,
            "hoten": hoten,
            "py": py,
            "csdl": csdl
        }

        ds.append(sv)

    return ds

def diemtb(sv):
    return (sv["py"] + sv["csdl"])/2

def hienthi(ds):
    print("{:<10}  |  {:<25}  |  {:<12}  |  {:<10}  |  {:<14}".format(
        "Ma sinh vien", "Ho ten", "Diem python", "Diem CSDL", "Diem trung binh"))

    for sv in ds:
        dtb = diemtb(sv)
        print("{:<10}  |  {:<25}  |  {:<12.2f}  |  {:<12.2f}  |  {:<12.2f}".format(
            sv["masv"], sv["hoten"], sv["py"], sv["csdl"], dtb ))

def dtb_max(ds):
    diem_max = 0
    for sv in ds:
        dtb = diemtb(sv)
        if dtb > diem_max:
            diem_max = dtb
    return diem_max

def ht_max(ds):
    for sv in ds:
        dtb = diemtb(sv)
        if dtb == dtb_max(ds):
            print("{:<10}  |  {:<25}  |  {:<12.2f}  |  {:<12.2f}  |  {:<12.2f}".format(
                sv["masv"], sv["hoten"], sv["py"], sv["csdl"], dtb))

def dem(ds):
    dem = 0
    for sv in ds:
        dtb = diemtb(sv)
        if sv["py"] >= 5 and sv["csdl"] >= 5 and dtb >= 7:
            dem += 1
    return dem

def main():
    ds = nhap()

    print("-" * 50)
    print("---DANH SACH SINH VIEN---")
    hienthi(ds)

    print("-" * 50)
    print("Diem trung binh lon nhat: ", dtb_max(ds))

    print("-" * 50)
    print("---DANH SACH SINH VIEN CO DIEM TRUNG BINH LON NHAT---")
    ht_max(ds)

    print("-" * 50)
    print("So luong sinh vien khong co diem duoi 5 va diem trung binh tren 7: ", dem(ds))

if __name__ == "__main__":
    main()