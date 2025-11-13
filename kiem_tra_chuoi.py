while True:
    chuoi=input("Nhap chuoi: ")
    if chuoi==chuoi[::-1]:
        print(f"{chuoi[::-1]} khong phai la chuoi doi xung")
    else:
        print(f"{chuoi[::-1]} la chuoi doi xung")