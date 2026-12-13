# lidar.py
# LiDAR verisinden geçersiz (0 m) ölçümleri ayıklar, her taramadaki en yakın engeli
# ve uyarı durumunu (DUR / YAVAŞLA / DEVAM) belirler, seçilen taramanın x-y grafiğini çizer.

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# --- 1) Sabitler ---
DUR_SINIRI_M = 1.0  # 1,0 m'den yakın engeller için DUR sınırı (m)
YAVASLA_SINIRI_M = 2.0  # 1,0 - 2,0 m arası engeller için YAVAŞLA sınırı (m)
GRAFIK_TARAMA_NO = (
    3  # x-y düzleminde çizdirilecek tarama numarası (1, 2 veya 3)
)

# --- 2) Uyarı karar fonksiyonu ---
def uyari(mesafe):  # [YZ]
    """En yakın engel mesafesine (m) göre DUR / YAVAŞLA / DEVAM kararı döndürür."""  # [YZ]
    if mesafe < DUR_SINIRI_M:  # [YZ] 1,0 m'den yakın: dur
        return "DUR"  # [YZ]
    if mesafe <= YAVASLA_SINIRI_M:  # [YZ] 1,0 - 2,0 m arası (sınırlar dahil): yavaşla
        return "YAVAŞLA"  # [YZ]
    return "DEVAM"  # [YZ] 2,0 m'den uzak: devam

# --- 3) CSV dosyasını oku ve geçersiz ölçümleri ayıkla ---
df = pd.read_csv("lidar_verisi.csv")  # [YZ] sütunlar: tarama_no, aci_derece, mesafe_m
gecersiz_maske = df["mesafe_m"] <= 0  # [YZ] 0 m ölçümler geçersiz kabul edilir
gecersiz_sayisi = int(gecersiz_maske.sum())  # [YZ]

# Önce 0 m ölçümlerini ayıklıyoruz; aksi halde her taramada en küçük mesafe 0,0 m çıkar
gecerli_df = df.loc[~gecersiz_maske].copy()  # [YZ] yalnızca geçerli ölçümler

# --- 4) Her taramada en yakın engeli ve uyarı durumunu bul ---
# Birden fazla açıda eşit en küçük mesafe varsa idxmin() ilk görülen açıyı döndürür
# (Örn. Tarama 3'te 0,72 m mesafesi 4°, 6° ve 12°'de görülür; ilk olarak 4° seçilir)
en_yakin_idx = gecerli_df.groupby("tarama_no")["mesafe_m"].idxmin()  # [YZ] her taramadaki en küçük mesafenin satırı
sonuc_df = gecerli_df.loc[en_yakin_idx, ["tarama_no", "mesafe_m", "aci_derece"]].reset_index(drop=True)  # [YZ]
sonuc_df = sonuc_df.rename(columns={"mesafe_m": "en_yakin_mesafe_m"})  # [YZ]
sonuc_df["aci_derece"] = sonuc_df["aci_derece"].astype(int)  # [YZ] açı tam sayı derece olarak
sonuc_df.insert(1, "gecerli_olcum", gecerli_df.groupby("tarama_no").size().to_numpy())  # [YZ] taramadaki geçerli ölçüm sayısı
sonuc_df["karar"] = sonuc_df["en_yakin_mesafe_m"].apply(uyari)  # [YZ] her tarama için uyarı kararı

# --- 5) Öz kontrol ---
# Toplam satır sayısı = geçerli ölçüm sayısı + geçersiz (0 m) ölçüm sayısı olmalı
kontrol_toplam = len(gecerli_df) + gecersiz_sayisi  # [YZ]
esit_mi = kontrol_toplam == len(df)  # [YZ]

# --- 6) Sonuçları ekrana yazdır ---
ozet = {"Toplam satır sayısı": len(df), "Geçersiz ölçüm (0 m)": gecersiz_sayisi, "Geçerli ölçüm sayısı": len(gecerli_df), "Öz kontrol": f"{kontrol_toplam} satır -> {'EŞİT' if esit_mi else 'FARKLI'}"}  # [YZ]
for ad, deger in ozet.items():  # [YZ] etiketler 23 karakterde hizalanır
    print(f"{ad:<23}: {deger}")  # [YZ]

print("\nTarama Bazlı En Yakın Engel ve Uyarı Sonuçları:")
print(sonuc_df.round(2).to_string(index=False))

# --- 7) Seçilen tarama için x-y koordinatlarının hesaplanması ---
# Varsayım: 0° aracın önünü (+x) gösterir ve açı saat yönünün tersine artar.
# np.cos ve np.sin radyan beklediği için derece -> radyan dönüşümü yapılır.
tarama_df = gecerli_df.query("tarama_no == @GRAFIK_TARAMA_NO").copy()  # [YZ] çizilecek tarama
aci_rad = np.deg2rad(tarama_df["aci_derece"].to_numpy())  # [YZ] derece -> radyan
tarama_df["x"] = tarama_df["mesafe_m"].to_numpy() * np.cos(aci_rad)  # [YZ] x = d·cos(θ)
tarama_df["y"] = tarama_df["mesafe_m"].to_numpy() * np.sin(aci_rad)  # [YZ] y = d·sin(θ)

# --- 8) x-y tarama grafiği ---
fig, ax = plt.subplots(figsize=(8, 8))

# Grafikte vurgulamak için seçilen taramadaki en yakın noktayı al
en_yakin_nokta = tarama_df.loc[tarama_df["mesafe_m"].idxmin()]

# Engel noktaları
ax.scatter(
    tarama_df["x"],
    tarama_df["y"],
    c="steelblue",
    s=25,
    alpha=0.8,
    label="Engel Noktaları",
)

# En yakın engel noktası
ax.scatter(
    en_yakin_nokta["x"],
    en_yakin_nokta["y"],
    c="crimson",
    s=90,
    zorder=4,
    label=(
        f"En Yakın Engel ({en_yakin_nokta['mesafe_m']:.2f} m,"
        f" {int(en_yakin_nokta['aci_derece'])}°)"
    ),
)

# Araç konumu (0, 0)
ax.scatter(
    0, 0, c="black", marker="^", s=130, zorder=5, label="Araç Konumu (0, 0)"
)

# 1 m (DUR) ve 2 m (YAVAŞLA) güvenlik sınır çemberleri
dur_cemberi = plt.Circle(
    (0, 0),
    DUR_SINIRI_M,
    color="red",
    fill=False,
    linestyle="--",
    linewidth=1.3,
    label="1 m Sınırı (DUR)",
)
yavasla_cemberi = plt.Circle(
    (0, 0),
    YAVASLA_SINIRI_M,
    color="orange",
    fill=False,
    linestyle="--",
    linewidth=1.3,
    label="2 m Sınırı (YAVAŞLA)",
)
ax.add_patch(dur_cemberi)
ax.add_patch(yavasla_cemberi)

# Dairelerin elips görünmemesi için eksen ölçeklerini eşitle
ax.axis("equal")
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title(f"LiDAR Tarama Grafiği (Tarama {GRAFIK_TARAMA_NO} - Ön Yön: +x)")
ax.grid(True)
ax.legend(loc="upper right")

plt.tight_layout()
plt.savefig("lidar_tarama_grafigi.png", dpi=150)  # teslim edilecek PNG
plt.show()
