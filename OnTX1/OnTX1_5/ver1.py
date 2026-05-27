def nhap():
    n = int(input("Nhap so luong san pham: "))
    data = {
        "masp": [],
        "tensp": [],
        "gia": [],
        "sl": []
    }
    for i in range(n):
        print(f"\nNhap thong tin san pham thu {i+1}:")
        data["masp"].append(input("Ma san pham: "))
        data["tensp"].append(input("Ten san pham: "))
        data["gia"].append(float(input("Gia san pham: ")))
        data["sl"].append(int(input("So luong san pham: ")))
    return data

def thanhTien(data, i):
    return data["gia"][i] * data["sl"][i]

def hien_thi(data):
    n = len(data["masp"])
    print(f"{'Ma san pham':25} {'Ten san pham':25} {'Gia san pham':25} {'So luong':25} {'Thanh tien':25}")
    for i in range(n):
        tien = thanhTien(data, i)
        print(f"{data['masp'][i]:25} {data['tensp'][i]:25} {data['gia'][i]:<25} {data['sl'][i]:<25} {tien:<25}")

def dem(data):
    dem = 0
    for gia in data["gia"]:
        if gia > 10000:
            dem += 1
    return dem

def sapxep(data):
    n = len(data["masp"])
    index = sorted(range(n), key = lambda i: (thanhTien(data, i), -data["gia"][i]))
    new_data = {
        "masp": [],
        "tensp": [],
        "gia": [],
        "sl": []
    }
    for i in index:
        for k in data:
            new_data[k].append(data[k][i])
    return new_data

def xoa(data):
    ma_xoa = input("\nNhap ma sp can xoa: ")
    if ma_xoa in data["masp"]:
        i = data["masp"].index(ma_xoa)
        for k in data:
            data[k].pop(i)
        print("Xoa thanh cong")
    else:
        print("Khong tim thay ma sp can xoa")

def ghi_file(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            n = len(data["masp"])
            for i in range(n):
                f.write(f"{data['masp'][i]}, {data['tensp'][i]}, {data['gia'][i]}, {data['sl'][i]}\n")
            print("\nGhi file thanh cong")
    except:
        print("\nLoi ghi file")

def doc_file(filename):
    data = {
        "masp": [],
        "tensp": [],
        "gia": [],
        "sl": []
    }
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                masp, tensp, gia, sl = line.strip().split(", ")
                data["masp"].append(masp)
                data["tensp"].append(tensp)
                data["gia"].append(float(gia))
                data["sl"].append(int(sl))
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

    ghi_file(data, "sanpham1.txt")

    data_docfile = doc_file("sanpham1.txt")
    print("DANH SACH DOC FILE:")
    hien_thi(data_docfile)

if __name__ == "__main__":
    main()