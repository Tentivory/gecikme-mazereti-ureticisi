#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Gecikme Mazereti Üreticisi v1.0
Bu program, toplantılara, derslere veya randevulara geç kaldığınızda kullanabileceğiniz
son derece profesyonel ve bilimsel mazeretler üretir.
"""

import random
import time

def mazeret_uret(gecikme_dakika=15):
    baslangiclar = [
        "Trafik o kadar yoğundu ki araba kendini bıraktı ve yürümeye başladı",
        "Metroda bir filozof beni durdurdu ve 'zaman nedir?' diye sordu, 45 dakika tartıştık",
        "Kedim bilgisayarımın üstüne oturdu ve 'bugün çalışmak yasak' diye miyavladı",
        "Evden çıkarken ayakkabımın bağcığı evrenin iplerine dolandı",
        "Kahve makinesi varoluşsal kriz geçirdi, ben de ona eşlik ettim",
        "Komşunun papağanı bana 'bugün işe gitme' diye tavsiye verdi, dinledim"
    ]
    
    ortalar = [
        "bu yüzden tam {dakika} dakika geciktim",
        "sonuç olarak {dakika} dakikalık bir gecikme yaşandı (bilimsel olarak ölçüldü)",
        "ve bu olay tam olarak {dakika} dakika sürdü, kronometreyle kanıtlayabilirim"
    ]
    
    sonlar = [
        "Ama şimdi buradayım ve bu toplantının kaderini değiştireceğim.",
        "Özür dilerim ama bu mazeret o kadar iyi ki bence ödül verilmeli.",
        "Gelecek sefere erken gelirim. Belki. Muhtemelen hayır.",
        "Bu arada, zaman görecelidir der Einstein. Ben de öyle yapıyorum."
    ]
    
    mazeret = f"{random.choice(baslangiclar)}. {random.choice(ortalar).format(dakika=gecikme_dakika)} {random.choice(sonlar)}"
    return mazeret

def main():
    print("=" * 60)
    print("   GECİKME MAZERETİ ÜRETİCİSİ v1.0 - Profesyonel Sürüm")
    print("=" * 60)
    print("Bu program, geç kalma sanatını bir üst seviyeye taşır.\n")
    
    try:
        dakika = int(input("Kaç dakika geç kaldınız? (varsayılan 15): ") or 15)
    except:
        dakika = 15
    
    print("\nMazeret üretiliyor... Lütfen bekleyin (gerçekçi gecikme simülasyonu)...")
    time.sleep(random.uniform(1.5, 3.5))  # Gerçekçi bekleme
    
    print("\n🎯 İŞTE SİZİN PROFESYONEL MAZERETİNİZ:")
    print("-" * 60)
    print(mazeret_uret(dakika))
    print("-" * 60)
    print("\nBu mazereti kullanmadan önce ayna karşısında 3 kez prova edin.")
    print("Başarılar dileriz. (Gerçekten.)\n")

if __name__ == "__main__":
    main()

# Gizli not: Bu program aslında zamanın göreceli olduğunu ve bazen sistemlerin
# de gecikebileceğini hatırlatır. #herşeyçokgüzelolacak