def nhap(x, y, int_val = True):
    n = int(input(f"Nhap so luong {x}: "))
    dict = {}
    i = 1

    while i <= n:
        inp = input(f"Nhap Ma {x} va {y} cua {x} thu {i} (cach nhau dau ','): ")

        try:
            key, val = inp.split(',')

            if key in dict:
                print(f"Ma {x} {key} da ton tai. Vui long nhap lai.")
                continue

            if int_val:
                val = int(val)
                if val < 0:
                    raise ValueError

            dict[key] = val
            i += 1
        except:
            print("Du lieu khong hop le. Vui long nhap lai.")
            continue

    return dict


def kiemTra(key, dict):
    if key in dict:
        dict[key] = 100
        print(f"Da cap nhat So luong ton kho cua {key}")
    else:
        print(f"{key} chua ton tai!")
        while True:
            try:
                val = int(input(f"Nhap so luong ton kho cho {key}: "))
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
    dict1 = nhap("san pham", "So luong ton kho", True)
#    dict2 = nhap("loai san pham", "Ten loai san pham", False)
#    print(dict2)

    print("-" * 50)

    kiemTra("SP01", dict1)
    print(dict1)

    print("-" * 50)

    dict1 = xoa(dict1)
    print("Da xoa san pham co so luong ton kho = 0")
    print(dict1)

    print("-" * 50)

    ds_ma = list(dict1.keys())
    ds_sl =  list(dict1.values())
    print("3 ma dau tien: ", ds_ma[:3] if len(ds_ma) >= 3 else ds_ma)
    print("3 so luong cuoi: ", ds_ma[-3:] if len(ds_sl) >= 3 else ds_sl)

if __name__ == "__main__":
    main()


