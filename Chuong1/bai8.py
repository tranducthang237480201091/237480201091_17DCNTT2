n=int(input("nhap so nguyen cos 4 chu so :"))
a=n//1000
b=(n//100)%10
c=(n//10)%10
d=n%10
tong=a + b + c + d
print("tong cua cac  so",n,"la",tong)