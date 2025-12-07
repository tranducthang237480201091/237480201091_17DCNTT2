so_tien=int(input("mhap so tien:"))
menh_gia=(500000,200000,100000,5000,1000)
for m in menh_gia:
    so_to=so_tien//m
    if so_to>0:
        print(so_to,"to",m)
        so_tien=so_tien % m
        if so_tien > 0:
            print("so tien ko chia ht cho 1000",so_tien)


