import pandas as pd

# def tao_dataframe():
#     data = {
#         "Hang": ["Dell", "Asus", "Apple", "HP", "Lenovo", "Acer"],
#         "Mau": ["Inspiron 15", "VivoBook 14", "Macbook Air M1", "Pavilion 15", 'IdeaPad 5', "Aspire 7"],
#         "Namsx": [2020, 2021, 2020, 2022, 2021, 2022],
#         "Ram": [8, 8, 8, 16, 16, 8],
#         "O_cung": [512, 256, 256, 512, 512, 1024],
#         "Gia": [750, 650, 999, 850, 7800, 720]
#     }
#     df = pd.DataFrame(data)
#     return df

def tim_kiem(df, mau):
    kq = df[df["Mau"] == mau]
    if kq.empty:
        laptop_new = {
            "Hang": "Lenovo",
            "Mau": "ThinkPad X1",
            "Namsx": 2023,
            "Ram": 16,
            "O_cung": 1024,
            "Gia": 1200
        }
        df = pd.concat([df, pd.DataFrame([laptop_new])], ignore_index=True)
        print("\nDa them laptop ThinkPad X1")
        print("DANH SACH SAU KHI THEM")
        print(df)
    else:
        print("\nDa tim thay laptop co mau ThinkPad X1")
        print(kq)
    return df

def sua(df, mau_sua, gia_moi):
    df.loc[df["Mau"] == mau_sua, "Gia"] = gia_moi
    return df

def xoa(df):
    df = df[df["Ram"] >= 8]
    return df

def loc(df):
    kq = df[(df["Ram"] >= 16) & (df["Gia"] <= 1000)]
    if kq.empty:
        print("\nKhong co laptop nao co RAM >= 16GB va gia <= 1000.")
    else:
        print("\nDanh sach laptop có RAM >= 16GB va gia <= 1000:")
        print(kq)

def tinh(df):
    tb = df["Gia"].mean()
    print(f"\nGia trung binh: {tb}")

def sap_xep(df):
    df_sorted = df.sort_values(by=["Namsx", 'Gia'], ascending = [True, False])
    print("\nDANH SACH SAU KHI SAP XEP")
    print(df_sorted)

def ghi_file(df, filename):
    df.to_csv(filename, index= False, encoding='utf-8-sig')
    print("\nGhi file thanh cong")

def doc_file(filename):
    df = pd.read_csv(filename)
    return df

def main():
    data = {
        "Hang": ["Dell", "Asus", "Apple", "HP", "Lenovo", "Acer"],
        "Mau": ["Inspiron 15", "VivoBook 14", "Macbook Air M1", "Pavilion 15", 'IdeaPad 5', "Aspire 7"],
        "Namsx": [2020, 2021, 2020, 2022, 2021, 2022],
        "Ram": [8, 8, 8, 16, 16, 4],
        "O_cung": [512, 256, 256, 512, 512, 1024],
        "Gia": [750, 650, 999, 1050, 780, 720]
    }
    df = pd.DataFrame(data)

    print("\nDANH SACH GOC")
    print(df)

    df = tim_kiem(df, "ThinkPad X1")
    df = sua(df, "Macbook Air M1", 950)
    print("\nDANH SACH SAU KHI SUA")
    print(df)

    df = xoa(df)
    print("\nDANH SACH SAU KHI XOA")
    print(df)

    loc(df)

    tinh(df)

    sap_xep(df)

    ghi_file(df, "laptop.csv")

    df_file = doc_file("laptop.csv")
    print("\nDANH SACH DOC FILE")
    print(df_file)

if __name__ == "__main__":
    main()