# Aday_BirgulGokturk – İKA Yazılım Aday Görevi Kodları

İnsansız Kara Aracı (İKA) yazılım aday görevi için yazılan iki Python programı ve görev dosyasıyla paylaşılan veri dosyaları:

| Program | Ne yapar | Veri dosyası |
|---|---|---|
| `Kod/enkoder.py` | Her ölçüm aralığı için tekerin kat ettiği mesafeyi ve hızı hesaplar, toplam mesafeyi ve en yüksek hızı yazdırır, hız-zaman grafiğini çizer. | `Kod/enkoder_verisi.csv` |
| `Kod/lidar.py` | Geçersiz (0 m) ölçümleri ayıklar, her taramada en yakın engeli bulur, DUR / YAVAŞLA / DEVAM kararını yazdırır, bir taramanın x-y grafiğini çizer. | `Kod/lidar_verisi.csv` |

CSV dosyaları `.py` dosyalarıyla aynı klasörde (`Kod/`) hazırdır; ayrıca dosya yüklemek veya kopyalamak gerekmez.

## Çalıştırma

### Google Colab (en kolay yol)

[![Colab'da aç](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/BirgulGokturk/Aday_BirgulGokturk/blob/main/Colab_Calistir.ipynb)

Bağlantıdan açılan defterde **Çalışma zamanı → Tümünü çalıştır** yeterlidir. Defter depoyu indirir, `Kod/` klasörüne geçer, iki programı çalıştırır ve grafikleri defterin içinde gösterir.

### Kendi bilgisayarında

```bash
git clone https://github.com/BirgulGokturk/Aday_BirgulGokturk.git
cd Aday_BirgulGokturk
pip install -r requirements.txt
cd Kod
python enkoder.py
python lidar.py
```

> **Önemli:** Programlar CSV dosyalarını **çalıştırıldıkları klasörden** okur. Komutlar `Kod/` klasörünün içinde verilmelidir. Depo kökünden `python Kod/enkoder.py` biçiminde çalıştırmak `FileNotFoundError` hatası verir.

Gereksinimler: Python 3.9 veya üzeri, `pandas`, `numpy`, `matplotlib`. Windows'ta `python` komutu tanınmazsa `py` kullanılabilir.

Her program grafiği PNG olarak `Kod/` klasörüne kaydeder ve grafik penceresini açar; program, pencere kapatılınca sonlanır.

## Beklenen çıktılar

**enkoder.py**

```
Satır sayısı      : 121
Toplam mesafe     : 53.908 m
En yüksek hız     : 1.230 m/s  (t = 10.5 s)
Öz kontrol        : 53.908 m -> EŞİT
```

Kaydedilen grafik: `Kod/hiz_zaman_grafigi.png`

**lidar.py**

```
Toplam satır sayısı    : 540
Geçersiz ölçüm (0 m)   : 28
Geçerli ölçüm sayısı   : 512
Öz kontrol             : 540 satır -> EŞİT

 tarama_no  gecerli_olcum  en_yakin_mesafe_m  aci_derece   karar
         1            171               2.61          26   DEVAM
         2            168               1.51         352 YAVAŞLA
         3            173               0.72           4     DUR
```

Kaydedilen grafik: `Kod/lidar_tarama_grafigi.png` (çizilen tarama, `lidar.py` başındaki `GRAFIK_TARAMA_NO` sabitiyle seçilir; varsayılan 3).

## Klasör yapısı

```
Aday_BirgulGokturk/
├── Kod/
│   ├── enkoder.py
│   ├── lidar.py
│   ├── enkoder_verisi.csv
│   ├── lidar_verisi.csv
│   └── README.txt            (kodların nasıl çalıştırılacağı)
├── Grafikler/                (rapordaki grafikler ve ekran çıktıları)
├── Yapay_Zeka_Beyani.pdf
├── Colab_Calistir.ipynb      (Colab'da tek tıkla çalıştırma defteri)
└── requirements.txt
```

## Notlar

- `Kod/enkoder.py` ve `Kod/lidar.py`, teslim edilen zip dosyasındakiyle birebir aynıdır. Bu depoya teslim paketine ek olarak yalnızca veri dosyaları (`*.csv`), `Colab_Calistir.ipynb`, `requirements.txt` ve bu `README.md` eklenmiş, `Kod/README.txt` de bu eklemelere göre güncellenmiştir.
- Kodda yapay zekâ desteğiyle yazılan satırlar `# [YZ]` yorumuyla işaretlenmiştir; ayrıntılar `Yapay_Zeka_Beyani.pdf` dosyasındadır.
- `README.md` ve `Colab_Calistir.ipynb` yalnızca çalıştırma kolaylığı için yapay zekâ (Claude) desteğiyle hazırlanmıştır; değerlendirilen programlar değildir.
