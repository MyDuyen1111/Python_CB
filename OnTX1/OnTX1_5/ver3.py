def nhap():
    n = int(input("Nhap so luong san pham: "))
    data = {
        'masp': [],
        'tensp': [],
        'gia': [],
        'sl': []
    }
    for i in range(n):
        print(f"\nNhap thong tin san pham thu {i+1}:")
        data['masp'].append(input("Ma san pham: "))
        data['tensp'].append(input("Ten san pham: "))
        data['gia'].append(int(input("Gia san pham: ")))
        data['sl'].append(int(input("So luong san pham: ")))
    return data

def thanh_tien(data, i):
    return data['gia'][i] * data['sl'][i]

def hien_thi(data):
    n = len(data['masp'])
    print(f"{'Ma san pham':25} {'Ten san pham':25} {'Gia san pham':25} {'So luong':25} {'Thanh tien':25}")
    for i in range(n):
        tien = thanh_tien(data, i)
        print(f"{data['masp'][i]:25} {data['tensp'][i]:25} {data['gia'][i]:<25} {data['sl'][i]:<25} {tien:<25}")

def dem(data):
    dem = 0
    for gia in data['gia']:
        if gia > 10000:
            dem += 1
    return dem

def sap_xep(data):
    n = len(data['masp'])
    index = sorted(range(n), key = lambda i: (thanh_tien(data, i), -data['gia'][i]))
    new_data = {
        'masp': [],
        'tensp': [],
        'gia': [],
        'sl': []
    }
    for i in index:
        for k in data:
            new_data[k].append(data[k][i])
    return new_data

def xoa(data):
    ma_xoa = input("Nhap ma san pham can xoa: ")
    if ma_xoa in data['masp']:
        i = data['masp'].index(ma_xoa)
        for k in data:
            data[k].pop(i)
        print("Xoa thanh cong!")
    else:
        print("Khong tim thay san pham can xoa!")

def ghi_file(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            n = len(data['masp'])
            for i in range(n):
                tien = thanh_tien(data, i)
                f.write(f"{data['masp'][i]}, {data['tensp'][i]}, {data['gia'][i]}, {data['sl'][i]}, {tien}\n")
        print("\nGhi file thanh cong")
    except:
        print("\nLoi ghi file")

def doc_file(filename):
    data = {
        'masp': [],
        'tensp': [],
        'gia': [],
        'sl': []
    }
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                masp, tensp, gia, sl, tien = line.strip().split(", ")
                data['masp'].append(masp)
                data['tensp'].append(tensp)
                data['gia'].append(float(gia))
                data['sl'].append(int(sl))
        print("\nDoc file thanh cong")
    except:
        print("\nLoi doc file")
    return data

def main():
    data = nhap()
    print("\nDANH SACH SAN PHAM")
    hien_thi(data)

    print(f"\nSo luong san pham co gia > 10000: {dem(data)}")

    data_sx = sap_xep(data)
    print("\nDANH SACH SAU KHI SAP XEP:")
    hien_thi(data_sx)

    xoa(data)
    print("\nDANH SACH SAU KHI XOA:")
    hien_thi(data)

    ghi_file(data, "sanpham3.txt")
    data_docfile = doc_file("sanpham3.txt")
    print("DANH SACH DOC FILE")
    hien_thi(data_docfile)

if __name__ == "__main__":
    main()