def nhap():
    n = int(input("Nhap so luong sinh vien: "))

    data = {
        "masv": [],
        "hoten": [],
        "py": [],
        "csdl": []
    }

    for i in range(n):
        print(f"Nhap thong tin sinh vien thu {i+1}: ")
        data["masv"].append(input("Ma sinh vien: "))
        data["hoten"].append(input("Ho ten: "))
        data["py"].append(float(input("Diem python: ")))
        data["csdl"].append(float(input("Diem csdl: ")))

    return data

def diemtb(data, i):
    return (data["py"][i] + data["csdl"][i]) / 2

def hienthi(data):
    n = len(data["masv"])
    print("{:<10}  |  {:<25}  |  {:<15}  |  {:<15}  |{:<15}".format(
        "Ma sinh vien", "Ho ten", "Diem python", "Diem csdl", "Diem trung binh"))
    for i in range(n):
        dtb = diemtb(data, i)
        print("{:<10}  |  {:<25}  |  {:<15}  |  {:<15}  |{:<15}".format(
            data["masv"][i], data["hoten"][i], data["py"][i], data["csdl"][i], dtb))

def diemtb_max(data):
    n = len(data["masv"])
    return max(diemtb(data, i) for i in range(n))

def ht_max(data):
    n = len(data["masv"])
    dtb_max = diemtb_max(data)

    for i in range(n):
        if diemtb(data, i) == dtb_max:
            print("{:<10}  |  {:<25}  |  {:<15}  |  {:<15}  |{:<15}".format(
                data["masv"][i], data["hoten"][i], data["py"][i], data["csdl"][i], diemtb(data, i)))

def dem(data):
    n = len(data["masv"])
    dem = 0

    for i in range(n):
        dtb = diemtb(data, i)
        if data["py"][i] >= 5 and data["csdl"][i] >= 5 and dtb >= 7:
            dem += 1
    return dem

def ghi_file(data, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            n = len(data["masv"])
            for i in range(n):
                line = f"{data["masv"][i]},{data["hoten"][i]},{data["py"][i]},{data["csdl"][i]}\n"
                f.write(line)
        print("Ghi file thanh cong")
    except:
        print("Loi ghi file")

def doc_file(filename):
    data = {
        "masv": [],
        "hoten": [],
        "py" : [],
        "csdl": []
    }
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                masv, hoten, py, csdl = line.strip().split(",")
                data["masv"].append(masv)
                data["hoten"].append(hoten)
                data["py"].append(float(py))
                data["csdl"].append(float(csdl))
        print("Doc file thanh cong")
    except:
        print("Loi doc file")

    return data


def main():
    data = nhap()

    print("-" * 50)
    print("---DANH SACH SINH VIEN---")
    hienthi(data)

    print("-" * 50)
    print("Diem trung binh lon nhat: ", diemtb_max(data))

    print("-" * 50)
    print("---DANH SACH SINH VIEN CO DIEM TRUNG BINH LON NHAT---")
    ht_max(data)

    print("-" * 50)
    print("So luong sinh vien khong co diem duoi 5 va diem trung binh tren 7: ", dem(data))

    ghi_file(data, "sinhvien2.txt")
    data2 = doc_file("sinhvien2.txt")
    hienthi(data2)

if __name__ == "__main__":
    main()