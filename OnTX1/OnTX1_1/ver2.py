def nhap(x, y, int_val = True):
    n = int(input(f"Nhap so luong {x}: "))
    dict = {}
    i = 1

    while i <= n:
        inp = input(f"Nhap Ma {x} va {y} cua {x} thu {i} (cach nhau ','): ")
        try:
            key, val = inp.split(",")
            if key in dict:
                print(f"Ma {x} {key} da ton tai.")
                continue

            if int_val:
                val = int(val)
                if val < 0:
                    raise ValueError

            dict[key] = val
            i += 1
        except ValueError:
            print("Du lieu khong hop le. Vui long nhap lai.")

    return dict

def ghi_file(dict, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            for key, val in dict.items():
                f.write(f"{key},{val}\n")
        print("Da ghi file thanh cong")
    except:
        print("Loi ghi file!")

def doc_file(filename, int_val = True):
    dict = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                key, val = line.strip().split(",")

                if int_val:
                    val = int(val)

                dict[key] = val
        print("Da doc file thanh cong")
    except:
        print("Loi doc file!")

    return dict

def kiemTra (dict, key):
    if key in dict:
        dict[key] = 100;
        print(f"Da cap nhat so luong ton kho cua {key}")
    else:
        print(f"{key} chua ton tai.")
        while True:
            try:
                val = int(input(f"Nhap so luong ton kho cua {key}: "))
                if val < 0:
                    raise ValueError
                dict[key] = val
                print(f"Da them {key}")
                break
            except:
                print("Du lieu khong hop le. Vui long nhap lai.")

def xoa(dict):
    new_dict = {}
    for key, val in dict.items():
        if val != 0:
            new_dict[key] = val

    return new_dict

def main():
    dict1 = nhap("san pham", "so luong ton kho", True)
    dict2 = nhap("loai san pham", "ten loai san pham", False)
    print(dict2)

    ghi_file(dict1, "sanpham.txt")
    dict1 = doc_file("sanpham.txt", True)

    kiemTra(dict1, "SP01")
    print(dict1)

    dict1 = xoa(dict1)
    print("Da xoa san pham co so luong ton kho = 0")
    print(dict1)

    ds_ma = list(dict1.keys())
    ds_sl = list(dict1.values())
    print("3 ma dau tien: ", ds_ma[:3] if len(ds_ma) > 3 else ds_ma)
    print("3 sl cuoi cung: ", ds_sl[-3:] if len(ds_sl) > 3 else ds_sl)


if __name__ == "__main__":
    main()