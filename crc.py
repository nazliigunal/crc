
# crc 8 odevi

#crc hesaplama
def crc_hesapla(veri):
    crc = 0x00 #baslangic crc degeri

    for bayt in veri:
        crc = crc ^ bayt #xor islemi yapiyoruz
        #iki bit ayniysa 0 farkliysa 1 olcak 

        for i in range(8): #8 bit lsb first yapiyoruz
            if crc & 1: #en sağındaki bitin 1 olup olmadığını anlamamızı sağlar
                #bunu and islemioyle anlariz
                crc = (crc >> 1) ^ 0x8C #bit saga kaydirma ve xor
            else:
                crc = crc >> 1 

    return crc


#paket
def paket_kontrol(paket):
    sonuc = crc_hesapla(paket)

    if sonuc == 0: #istenildigi gibiyse calissin
        print("paket gecerli")
    else:
        print("paket gecersiz")

    print(f"crc sonucu: 0x{sonuc:02X}")


# Test verileri
veri1 = [0x01, 0x23, 0x45, 0x67, 0x89, 0xAB, 0xCD, 0xEF]
veri2 = [0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF]
veri3 = [0x28, 0xFF, 0x6C, 0x92, 0x91, 0x16, 0x04] #crc degeriyle toplam sekiz olcak 

veriler = [veri1, veri2, veri3]
beklenenler = [0xDD, 0xC9, 0x3A]


#testler
for i in range(3):
    print("\ntest", i + 1)

    veri = veriler[i]
    beklenen = beklenenler[i]

    crc = crc_hesapla(veri)

    print(f"hesaplanan crc: 0x{crc:02X}")
    print(f"beklenen crc:   0x{beklenen:02X}")

    if crc == beklenen:
        print("crc testi basarili")
    else:
        print("crc testi basarisiz")

    # crcyi pakete ekleme
    paket = veri.copy()#orijinalini degistirmemek icin
    paket.append(crc)

    print("normal paket:")
    paket_kontrol(paket)

    #hata olusturuyoruz
    bozuk_paket = paket.copy()
    bozuk_paket[0] = bozuk_paket[0] ^ 1

    print("bozuk paket:")
    paket_kontrol(bozuk_paket)
    #hata algilamak icin yapiyoruz
