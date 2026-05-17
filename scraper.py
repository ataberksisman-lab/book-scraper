from bs4 import BeautifulSoup
import requests
import csv

def kitaplari_cek(baslangic_sayfasi, bitis_sayfasi):
    
    # 1. EN DIŞ KATMAN: Dosyayı döngüler başlamadan önce SADECE BİR KERE açıyoruz.
    with open('kitaplar.csv', 'w', encoding='utf-8', newline='') as dosya:
        yazici = csv.writer(dosya)
        yazici.writerow(['Kitap İsmi', 'Fiyat', 'Para Birimi'])
        
        # 2. SAYFA DÖNGÜSÜ: 1'den başlayıp 5'e kadar (5 dahil) sayfaları geziyoruz.
        for sayfa_no in range(baslangic_sayfasi, bitis_sayfasi + 1):
            
            # URL her döngüde güncelleniyor (page-1.html, page-2.html...)
            hedef_url = f"http://books.toscrape.com/catalogue/page-{sayfa_no}.html"
            
            # 3. İSTEK: Her yeni oluşan URL'ye taze bir istek atıyoruz.
            cevap = requests.get(hedef_url)

            if cevap.status_code == 200:
                soup = BeautifulSoup(cevap.text, "html.parser")
                kitaplar = soup.find_all("article", class_="product_pod")
                
                # 4. İÇ DÖNGÜ: O anki sayfada bulunan kitapları tek tek dönüyoruz.
                for kitap in kitaplar:
                    baslik = kitap.h3.a["title"]
                    ham_fiyat = kitap.find("p", class_="price_color").text
                    temiz_fiyat = ham_fiyat.replace("Â", "")
                    para_birimi = "sterlin"
                    
                    # Veriyi dosyaya kaydediyoruz
                    yazici.writerow([baslik, temiz_fiyat, para_birimi])
                    
                print(f"--- Sayfa {sayfa_no} Başarıyla Çekildi ---")
            
            else:
                print(f"Hata! Sayfa {sayfa_no} anlaşılamadı. Kod: {cevap.status_code}")

# Fonksiyonu çalıştırıp 1. sayfadan 5. sayfaya kadar veri çekmesini emrediyoruz
kitaplari_cek(1, 5)