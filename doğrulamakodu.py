parola=input("parola:")

if parola=="abc123":
    kod=input("doğrulama kodu:")
    if kod=="5532":
        print("Giriş başarılı.")
    else:
        print("doğrulama kodu hatalı.")
else:
    print("parola hatalı.")
