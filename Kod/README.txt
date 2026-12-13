KODLARIN ÇALIŞTIRILMASI - enkoder.py ve lidar.py
================================================

1) GEREKSİNİMLER
   - Python 3.9 veya üzeri
   - Kütüphaneler: pandas, numpy, matplotlib
     Kurulum:
        pip install pandas numpy matplotlib

2) VERİ DOSYALARI
   Görev dosyasıyla paylaşılan enkoder_verisi.csv ve lidar_verisi.csv
   dosyaları bu klasörde (Kod/) hazır bulunur; ayrıca kopyalanmaları
   gerekmez. Programlar CSV dosyalarını çalıştırıldıkları klasörden
   okur. Bu nedenle komutlar Kod/ klasörünün içinde verilmelidir;
   başka bir klasörden "python Kod/enkoder.py" biçiminde çalıştırmak
   FileNotFoundError hatasına yol açar.

3) ÇALIŞTIRMA (komutlar Kod/ klasörünün içinde verilir)
        cd Kod
        python enkoder.py
        python lidar.py
   Not: Windows'ta "python" komutu tanınmazsa "py" kullanılabilir.
   Google Colab'da çalıştırmak için depo kökündeki
   Colab_Calistir.ipynb defteri kullanılabilir; defter depoyu indirip
   Kod/ klasörüne geçer ve iki programı çalıştırır.

4) enkoder.py
   - Ekrana satır sayısı, toplam mesafe (m), en yüksek hız (m/s) ve
     görüldüğü zaman, öz kontrol sonucu ve ilk 6 satırın hesap tablosu
     yazdırılır.
   - hiz_zaman_grafigi.png aynı klasöre kaydedilir ve grafik penceresi
     açılır.
   - Beklenen sonuç: Toplam mesafe 53.908 m,
     En yüksek hız 1.230 m/s (t = 10.5 s).

5) lidar.py
   - Ekrana toplam, geçersiz (0 m) ve geçerli ölçüm sayıları, öz kontrol
     sonucu ve her tarama için en yakın engelin mesafesi, açısı ve kararı
     (DUR / YAVAŞLA / DEVAM) yazdırılır.
   - lidar_tarama_grafigi.png aynı klasöre kaydedilir ve grafik penceresi
     açılır.
   - Grafiği çizilecek tarama, dosyanın başındaki GRAFIK_TARAMA_NO
     sabitiyle (1, 2 veya 3) seçilir. Varsayılan değer 3'tür.
   - Beklenen sonuç:
        Tarama 1 -> 2.61 m, 26°,  DEVAM
        Tarama 2 -> 1.51 m, 352°, YAVAŞLA
        Tarama 3 -> 0.72 m, 4°,   DUR

6) NOTLAR
   - Program, grafik penceresi kapatıldığında sonlanır.
   - Raporda kullanılan grafikler ve ekran görüntüleri Grafikler/
     klasöründedir.
   - Kodda yapay zekâ desteğiyle yazılan satırlar "# [YZ]" yorumuyla
     işaretlenmiştir (ayrıntı: Yapay_Zeka_Beyani.pdf).
