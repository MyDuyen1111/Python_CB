def nhap():
    n = int(input("Nhap so luong san pham: "))
    data = []
    for i in range(n):
        print(f"\nNhap thong tin san pham thu {i+1}: ")
        sp = {
            "masp": input("Ma san pham: "),
            "tensp": input("Ten san pham: "),
            "gia": float(input("Gia san pham: ")),
            "sl": int(input("So luong san pham: "))
        }
        data.append(sp)
    return data

def thanh_tien(sp):
    return sp["gia"] * sp["sl"]

def hien_thi(data):
    print(f"{'Ma san pham':25} {'Ten san pham':25} {'Gia san pham':25} {'So luong':25} {'Thanh tien':25}")
    for sp in data:
        print(f"{sp['masp']:25} {sp['tensp']:25} {sp['gia']:<25} {sp['sl']:<25} {thanh_tien(sp):<25}")

def dem(data):
    dem  = 0
    for sp in data:
        if sp["gia"] > 10000:
            dem += 1
    return dem

def sapxep(data):
    return sorted(data, key = lambda sp: (thanh_tien(sp), -sp["gia"]))

def xoa(data):
    ma_xoa = input("\nNhap ma san pham can xoa: ")
    check = False

    for sp in data:
        if sp['masp'] == ma_xoa:
            data.remove(sp)
            check = True
            print("Xoa thanh cong")
            break
    if not check:
        print("Khong tim thay san pham can xoa!")

def ghi_file(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for sp in data:
                f.write(f"{sp['masp']}, {sp['tensp']}, {sp['gia']}, {sp['sl']}, {thanh_tien(sp)}\n")
        print("\nGhi file thanh cong")
    except:
        print("\nLoi ghi file")

def doc_file(filename):
    data = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip().split(", ")
                sp = {
                    "masp": line[0],
                    "tensp": line[1],
                    "gia": float(line[2]),
                    "sl": int(line[3]),
                }
                data.append(sp)
        print("\nDoc file thanh cong")
    except:
        print("\nLoi doc file")
    return data

def main():
    data = nhap()
    print("\nDANH SACH SAN PHAM:")
    hien_thi(data)

    print(f"\nSo san pham co gia > 10000: {dem(data)}")

    data_sx = sapxep(data)
    print("\nDANH SACH SAU KHI SAP XEP:")
    hien_thi(data_sx)

    xoa(data)
    print("DANH SACH SAU KHI XOA:")
    hien_thi(data)

    ghi_file(data, "sanpham2.txt")

    data_docfile = doc_file("sanpham2.txt")
    print("DANH SACH DOC FILE:")
    hien_thi(data_docfile)

if __name__ == "__main__":
    main()
