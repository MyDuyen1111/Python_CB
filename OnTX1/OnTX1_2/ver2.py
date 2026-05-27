def nhap():
    ds = []
    n = int(input("Nhap so luong sinh vien: "))
    for i in range(n):
        print(f"Nhap thong tin cua sinh vien thu {i+1}: ")
        masv = input("Ma sinh vien: ")
        hoten = input("Ho ten: ")
        py = float(input("Diem python: "))
        csdl = float(input("Diem csdl: "))

        sv = {
            "masv": masv,
            "hoten": hoten,
            "py": py,
            "csdl": csdl,
        }

        ds.append(sv)
    return ds

def diemtb(sv):
    return (sv["py"] + sv["csdl"]) / 2

def hienthi(ds):
    if len(ds) == 0:
        print("Danh sach trong!")
        return

    print("{:<10}  |  {:<25}  |  {:<12}  |  {:<15}  |  {:<20}".format(
        "Ma sinh vien", "Ho ten", "Diem python", "Diem csdl", "Diem trung binh"))

    for sv in ds:
        dtb = diemtb(sv)
        print("{:<10}  |  {:<25}  |  {:<12}  |  {:<15}  |  {:<20}".format(
            sv["masv"], sv["hoten"], sv["py"], sv["csdl"], dtb ))

def ghi_file(ds, filename):
    try:
        with open(filename, "w", encoding = "utf-8") as f:
            for sv in ds:
                f.write(f"{sv["masv"]}, {sv['hoten']}, {sv['py']}, {sv['csdl']}\n")
        print("Ghi file thanh cong")
    except:
        print("Loi ghi file")

def doc_file(filename):
    ds = []
    try:
        with open(filename, "r", encoding = "utf-8") as f:
            for line in f:
                line = line.strip().split(",")
                sv = {
                    "masv": line[0],
                    "hoten": line[1],
                    "py": float(line[2]),
                    "csdl": float(line[3]),
                }
                ds.append(sv)
        print("Doc file thanh cong")
    except:
        print("Loi doc file ")

    return ds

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

    ghi_file(ds, "sinhvien.txt")
    ds = doc_file("sinhvien.txt")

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

