def nhap():
    data = []
    n = int(input("Nhap so san pham: "))

    for i in range(n):
        print(f"Nhap thong tin san pham thu {i+1}: ")
        sp = {
            'masp': input("Ma san pham: "),
            'tensp': input("Ten san pham: "),
            'gia': float(input("Gia san pham: ")),
            'sl': int(input("So luong san pham: ")),
        }
        data.append(sp)
    return data


def thanhTien(sp):
    return sp['gia'] * sp['sl']


def hienThi(data):
    print("{:<10}  |  {:<20}  |  {:<10}  |  {:<10}  |  {:<10}".format(
        'Ma san pham', 'Ten san pham', 'Gia', 'So luong', 'Thanh tien'))
    for sp in data:
        tien = thanhTien(sp)
        print("{:<10} | {:<20} | {:<10} | {:<10} | {:<10}".format(
            sp['masp'], sp['tensp'], sp['gia'], sp['sl'], tien))


def dem(data):
    dem = 0
    for sp in data:
        if sp['gia'] > 10000:
            dem += 1
    return dem


def sapXep(data):
    return sorted(data, key=lambda sp: (thanhTien(sp), -sp['sl']))


def xoa(data):
    ma_xoa = input("Nhap ma san pham can xoa: ")
    for i in range(len(data)):
        if data[i]['masp'] == ma_xoa:
            data.pop(i)
            print("Xoa san pham thanh cong!")
            return
    print("Khong tim thay san pham can xoa!")


def ghi_file(data, filename):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            for sp in data:
                f.write(f"{sp['masp']},{sp['tensp']},{sp['gia']},{sp['sl']}\n")
        print("Ghi file thanh cong")
    except:
        print("Loi ghi file")


def doc_file(filename):
    data = []
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            for line in f:
                masp, tensp, gia, sl = line.strip().split(',')
                data.append({
                    'masp': masp,
                    'tensp': tensp,
                    'gia': float(gia),
                    'sl': int(sl),
                })
        print("Ghi file thanh cong")
    except:
        print("Loi ghi file")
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
    ghi_file(data, 'sanpham2.txt')
    data2 = doc_file('sanpham2.txt')
    hienThi(data2)


if __name__ == '__main__':
    main()
