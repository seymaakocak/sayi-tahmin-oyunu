import random

def sayi_tahmin_oyunu():  
    rakam = random.randint(0,9)   #random değer ürettiriyoruz
    tahmin_sayisi = 0              #tahmin sayısı ve hak belirledik
    hak = 5

    while hak > 0:                  #hak bitene kadar tahminini yaz
        tahmin = int(input("tahmininizi yazın: "))
        tahmin_sayisi += 1     #tahmin sayısını artır

        if tahmin == rakam:                 #doğru tahmin olursa break ile çık
            print("tahmininiz doğru!")
            print(f"{tahmin_sayisi}. denemede bildin")
            break

        elif tahmin > rakam:               #yönlendirme ve hakta azalma 
            print("büyük değer tahmini")
            hak -= 1

        else:   
            print("küçük değer tahmini")
            hak -= 1

    if hak == 0:
        print("hakkınız kalmadı kaybettiniz.")     #bilemesezse hakkı bittiğinde oyunu tekrar oynayıp oynamak istemediğini sorma

    tekrar = input("tekrar oynamak ister misiniz?(e/h): ")

    if tekrar == "e":
        sayi_tahmin_oyunu()     #evet derse direkt fonksiyonu tekrar çağırma
    else:
        print("oyun bitti..")

sayi_tahmin_oyunu()