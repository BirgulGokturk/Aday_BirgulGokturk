# enkoder.py
# Enkoder verisinden her ölçüm aralığı için mesafe ve hız hesaplar,
# toplam mesafeyi ve en yüksek hızı yazdırır, hız-zaman grafiğini çizer.

import math
import pandas as pd
import matplotlib.pyplot as plt

# --- 1) Sabitler ---
TEKER_CAPI_M = 0.200               # teker çapı: 200 mm = 0,200 m
COZUNURLUK = 1024                  # enkoder çözünürlüğü: darbe/devir
TEKER_CEVRESI_M = math.pi * TEKER_CAPI_M   # bir devirde alınan yol (m)

# --- 2) CSV dosyasını oku ---
df = pd.read_csv("enkoder_verisi.csv")     # sütunlar: zaman_s, tick

# --- 3-5) Aralık farkları, mesafe ve hız ---  # [YZ]
def aralik_hesapla(veri, cozunurluk, cevre_m):  # [YZ] tüm aralık hesapları tek fonksiyonda
    """Her ölçüm aralığı için dtick, dzaman_s, mesafe_m ve hiz_mps sütunlarını ekler."""  # [YZ]
    sonuc = veri.copy()  # [YZ] okunan tablo değiştirilmeden kopya üzerinde çalışılır
    sonuc["dtick"] = sonuc["tick"].diff()  # [YZ] aralıkta sayılan darbe (birikimli sayaç farkı)
    sonuc["dzaman_s"] = sonuc["zaman_s"].diff()  # [YZ] aralık süresi (s)
    sonuc["mesafe_m"] = sonuc["dtick"] / cozunurluk * cevre_m  # [YZ] Denklem (1): (Δtick/1024)·π·0,200
    sonuc["hiz_mps"] = sonuc["mesafe_m"] / sonuc["dzaman_s"]  # [YZ] Denklem (2): mesafe/Δzaman
    sonuc[["mesafe_m", "hiz_mps"]] = sonuc[["mesafe_m", "hiz_mps"]].fillna(0)  # [YZ] t = 0'da önceki ölçüm yok -> 0
    return sonuc  # [YZ]

df = aralik_hesapla(df, COZUNURLUK, TEKER_CEVRESI_M)  # [YZ]

# --- 6) Toplam mesafe ve en yüksek hız ---
toplam_mesafe = df["mesafe_m"].sum()
i_max = df["hiz_mps"].idxmax()  # [YZ] en yüksek hızın ilk görüldüğü satır
en_yuksek_hiz, t_en_yuksek = df.at[i_max, "hiz_mps"], df.at[i_max, "zaman_s"]  # [YZ]

# --- 7) Öz kontrol ---
# Satır mesafelerinin toplamı, (son tick - ilk tick) ile hesaplanan mesafeye eşit olmalı
kontrol = (df["tick"].iat[-1] - df["tick"].iat[0]) / COZUNURLUK * TEKER_CEVRESI_M  # [YZ] toplam darbeden toplam yol
esit_mi = math.isclose(toplam_mesafe, kontrol, rel_tol=1e-9)  # [YZ] kayan nokta farkına toleranslı karşılaştırma

# --- 8) Sonuçları ekrana yazdır ---
print(f"Satır sayısı      : {len(df)}")
print(f"Toplam mesafe     : {toplam_mesafe:.3f} m")
print(f"En yüksek hız     : {en_yuksek_hiz:.3f} m/s  (t = {t_en_yuksek} s)")
print(f"Öz kontrol        : {kontrol:.3f} m -> {'EŞİT' if esit_mi else 'FARKLI'}")

# İlk 6 satır: her satır için hesap yapıldığını göstermek için
# (ilk satırda dtick ve dzaman_s NaN'dır; t = 0'dan önce ölçüm yok)
print("\nİlk 6 satır:")
print(df.head(6).round(4).to_string(index=False))

# --- 9) Hız-zaman grafiği ---
plt.figure(figsize=(10, 5))
plt.plot(df["zaman_s"], df["hiz_mps"], marker=".", linewidth=1.2)
plt.xlabel("Zaman (s)")
plt.ylabel("Hız (m/s)")
plt.title("Enkoder Verisinden Hesaplanan Hız-Zaman Grafiği")
plt.grid(True)
plt.tight_layout()
plt.savefig("hiz_zaman_grafigi.png", dpi=150)   # teslim edilecek PNG
plt.show()
