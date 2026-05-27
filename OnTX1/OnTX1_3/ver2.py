def nhap(x,y, num_val = True):
    dict = {}
    n = int(input(f"Nhap so {x}: "))
    i = 1

    while i <= n:
        inp = input(f"Nhap ma {x} va {y} cua sinh vien thu {i} (cach nhau ','): ")

        try:
            key, val = inp.split(",")

            if key in dict:
                print(f"Ma {x} {key} da ton tai.")
                continue

            if num_val:
                val = float(val)
                if val < 0 or val > 10:
                    raise ValueError

            dict[key] = val
            i += 1
        except:
            print("Du lieu khong hop le. Vui long nhap lai.")

    return dict

def ghi_file(dict, filename):
    try:
        with open(filename, "w", encoding = "utf-8") as f:
            for key, val in dict.items():
                f.write(f"{key},{val}\n")
        print("Ghi file thanh cong")
    except:
        print("Loi ghi file")

def doc_file(filename, num_val = True):
    dict = {}
    try:
        with open(filename, "r", encoding = "utf-8") as f:
            for line in f:
                key, val = line.strip().split(",")
                if num_val:
                    val = float(val)
                dict[key] = val
        print("Doc file thanh cong")
    except:
        print("Loi doc file")
    return dict

def kiemtra(key, dict):
    key = key.lower()
    for k in dict:
        if key == k.lower():
            print(f"Ma sinh vien {key} da ton tai.")
            dict[key] = 8.5
            print(f"Da cap nhat diem cua {key}.")
            return

    print(f"Ma sinh vien {key} chua ton tai.")
    while True:
        try:
            diem = float(input(f"Nhap diem cho ma sinh vien {key}: "))
            if diem < 0:
                 raise ValueError
            dict[key] = diem
            print(f"Da them ma sinh vien {key}")
            break
        except:
            print("Du lieu khong hop le. Vui long nhap lai.")

def xoa(dict):
    new_dict = {}
    for key, val in dict.items():
        if val >= 4:
            new_dict[key] = val
    return new_dict

def main():
    dict1 = nhap("sinh vien", "diem trung binh", True)
    dict2 = nhap("khoa", "ten khoa", False)

    ghi_file(dict1, "sinhvien.txt")
    dict1 = doc_file("sinhvien.txt", True)

    print("*" * 50)
    print("---DANH SACH SINH VIEN---")
    print(dict1)

    print("*" * 50)
    print("---DANH SACH KHOA---")
    print(dict2)

    print("*" * 50)
    kiemtra("SV01", dict1)
    print(dict1)

    print("*" * 50)
    print("---DANH SACH SINH VIEN CO DIEM TRUNG BINH >= 4.0---")
    dict1_1 = xoa(dict1)
    print(dict1_1)


    print("*" * 50)
    ds_ma = list(dict1.keys())
    ds_dtb = list(dict1.values())
    print("3 ma sinh vien dau tien: ", ds_ma[:3] if len(ds_ma) > 3 else ds_ma)
    print("3 diem trung binh cuoi cung: ", ds_dtb[-3:] if len(ds_dtb) > 3 else ds_dtb)

if __name__ == "__main__":
    main()


