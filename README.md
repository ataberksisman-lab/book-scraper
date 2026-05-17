#  Book Scrape - Web Scraping Bot

Bu proje, Python programlama dili kullanılarak `books.toscrape.com` sandbox web sitesinden otomatik olarak veri çekmek (web scraping) amacıyla geliştirilmiştir. Çoklu sayfa (pagination) desteği sayesinde sitedeki verileri tarar, temizler ve yapılandırılmış bir veri seti haline getirir.

##  Özellikler
* **Çoklu Sayfa Desteği:** Belirlenen sayfa aralığındaki tüm ürünleri otomatik olarak gezer.
* **Veri Temizleme:** HTML mimarisinden kaynaklanan hatalı karakterleri (`Â` gibi) temizler.
* **Kalıcı Depolama:** Toplanan verileri Excel ve Google E-Tablolar ile uyumlu `kitaplar.csv` formatında kaydeder.
* **Modüler Yapı:** Fonksiyonel programlama mantığına uygun, tekrar kullanılabilir kod mimarisi.

##  Kullanılan Teknolojiler
* **Python 3**
* **Requests:** HTTP isteklerini yönetmek ve web sayfasının kaynak kodunu indirmek için.
* **BeautifulSoup4:** HTML kaynak kodunu ayrıştırmak (parsing) ve veri cımbızlamak için.
* **CSV Modülü:** Verileri tablo formatında diske kaydetmek için.

##  Kurulum ve Çalıştırma

1. Projeyi bilgisayarınıza indirin veya klonlayın.
2. Gerekli kütüphaneleri yüklemek için terminalde şu komutu çalıştırın:
```bash
pip install -r requirements.txt