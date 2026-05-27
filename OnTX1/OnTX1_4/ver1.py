def nhap():
    n = int(input("Nhap so san pham: "))
    data = {
        'masp': [],
        'tensp': [],
        'gia': [],
        'sl': []
    }
    for i in range(n):
        print(f"Nhap thong tin san pham thu {i+1}: ")
        data['masp'].append((input("Ma san pham: ")))
        data['tensp'].append((input("Ten san pham: ")))
        data['gia'].append(float(input("Gia san pham: ")))
        data['sl'].append(int(input("So luong san pham: ")))
    return data


def thanhTien(data, i):
    return data['gia'][i] * data['sl'][i]


def hienThi(data):
    n = len(data['masp'])
    print("{:<10}  |  {:<20}  |  {:<10}  |  {:<10}  |  {:<10}".format(
        'Ma san pham', 'Ten san pham', 'Gia', 'So luong', 'Thanh tien'))
    for i in range(n):
        tien = thanhTien(data, i)
        print("{:<10}  |  {:<20}  |  {:<10}  |  {:<10}  |  {:<10}".format(
            data['masp'][i], data['tensp'][i], data['gia'][i], data['sl'][i], tien))


def dem(data):
    dem = 0
    for g in data['gia']:
        if g > 10000:
            dem += 1
    return dem


def sapXep(data):
    n = len(data['masp'])
    index = sorted(range(n), key=lambda i: (thanhTien(data, i), -data['sl'][i]))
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
        print("Xoa san pham thanh cong!")
    else:
        print("Khong tim thay san pham can xoa!")


def ghi_file(data, filename):
    try:
        with open(filename, 'w', encoding="utf-8") as f:
            n = len(data['masp'])
            for i in range(n):
                f.write(f"{data['masp'][i]},{data['tensp'][i]},{data['gia'][i]},{data['sl'][i]}\n")
        print("Ghi file thanh cong!")
    except:
        print("Loi ghi file!")


def doc_file(filename):
    data = {
        'masp': [],
        'tensp': [],
        'gia': [],
        'sl': []
    }
    try:
        with open(filename, 'r', encoding="utf-8") as f:
            n = len(data['masp'])
            for line in f:
                masp, tensp, gia, sl = line.strip().split(',')
                data['masp'].append((masp))
                data['tensp'].append((tensp))
                data['gia'].append(float(gia))
                data['sl'].append(int(sl))
        print("Doc file thanh cong!")
    except:
        print("Loi doc file!")
    return data

def main():
    data = nhap()

    print("*" * 100)
    print("DANH SACH SAN PHAM")
    hienThi(data)

    print("*" * 100)
    print("So luong san pham co gia > 10000: ", dem(data))

    print("*" * 100)
    data = sapXep(data)
    print("DANH SACH SAN PHAM SAU KHI SAP XEP:")
    hienThi(data)

    print("*" * 100)
    xoa(data)
    print("DANH SACH SAN PHAM SAU KHI XOA: ")
    hienThi(data)

    print("*" * 100)
    ghi_file(data, 'sanpham.txt')
    data2 = doc_file('sanpham.txt')
    hienThi(data2)


if __name__ == '__main__':
    main()

