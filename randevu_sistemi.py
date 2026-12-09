import json, os
import numpy as np
import pandas as pd

DOSYA = "randevular.json"
# Hizmet: (Ücret, Maliyet)
HIZMETLER = {"Masaj": (1000, 300), "Sauna": (500, 150), "Cilt Bakimi": (1200, 400), "Fitness": (400, 100), "Diyetisyen": (800, 200)}

# --- 1. OOP VE KALITIM ---
class Randevu:
    def __init__(self, id, ad, tarih, saat, hizmet, ucret, maliyet, durum="Aktif"):
        self.id, self.ad, self.tarih, self.saat = id, ad, tarih, saat
        self.hizmet, self.ucret, self.maliyet, self.durum = hizmet, float(ucret), float(maliyet), durum

    def to_dict(self):
        return {"id": self.id, "ad": self.ad, "tarih": self.tarih, "saat": self.saat,
                "hizmet": self.hizmet, "ucret": self.ucret, "maliyet": self.maliyet, "durum": self.durum, "vip": False}

class VipRandevu(Randevu): # Kalıtım (Inheritance)
    def __init__(self, id, ad, tarih, saat, hizmet, ucret, maliyet, durum="Aktif", zam_yap=True):
        super().__init__(id, ad, tarih, saat, hizmet, ucret * 1.2 if zam_yap else ucret, maliyet, durum)

    def to_dict(self):
        veri = super().to_dict()
        veri["vip"] = True
        return veri

# --- 2. JSON VE ÖRNEK VERİ İŞLEMLERİ ---
def kaydet(liste):
    with open(DOSYA, "w", encoding="utf-8") as f:
        json.dump([r.to_dict() for r in liste], f, ensure_ascii=False, indent=2)

def yukle():
    if not os.path.exists(DOSYA):
        # İlk açılışta 20 örnek kayıt otomatik oluşturulur
        ornek_isimler = ["Ahmet", "Ayşe", "Mehmet", "Fatma", "Ali", "Zeynep", "Mustafa", "Elif", "Emre", "Selin",
                         "Burak", "Gizem", "Caner", "Deniz", "Ece", "Hakan", "İrem", "Kerem", "Melis", "Oğuz"]
        h_list = list(HIZMETLER.keys())
        liste = []
        for i, isim in enumerate(ornek_isimler, 1):
            h = h_list[i % 5]
            u, m = HIZMETLER[h]
            durum = "Aktif" if i > 15 else ("İptal" if i in [4, 11] else "Tamamlandı")
            cls = VipRandevu if i % 4 == 0 else Randevu
            liste.append(cls(i, f"{isim} Yılmaz", f"2026-12-{(i%5)+1:02d}", f"{9+(i%8):02d}:00", h, u, m, durum))
        kaydet(liste)
        return liste

    try:
        with open(DOSYA, "r", encoding="utf-8") as f:
            return [VipRandevu(d["id"], d["ad"], d["tarih"], d["saat"], d["hizmet"], d["ucret"], d["maliyet"], d["durum"], False)
                    if d.get("vip") else Randevu(d["id"], d["ad"], d["tarih"], d["saat"], d["hizmet"], d["ucret"], d["maliyet"], d["durum"])
                    for d in json.load(f)]
    except Exception:
        return []

# --- 3. TEMEL FONKSİYONLAR ---
def listele(liste):
    print(f"\n{'ID':<3} | {'Müşteri':<15} | {'Tarih':<10} | {'Saat':<5} | {'Hizmet':<12} | {'Ücret':<6} | {'Durum'}")
    print("-" * 70)
    for r in liste:
        etiket = " (VIP)" if isinstance(r, VipRandevu) else ""
        print(f"{r.id:<3} | {r.ad:<15} | {r.tarih:<10} | {r.saat:<5} | {r.hizmet+etiket:<12} | {r.ucret:<6.0f} | {r.durum}")

def ekle(liste):
    try:
        ad = input("Müşteri Adı: ").strip()
        tarih = input("Tarih (YYYY-AA-GG): ").strip()
        saat = input("Saat (SS:DD): ").strip()
        if not ad or len(tarih) != 10 or ":" not in saat:
            print("Hata: Eksik veya hatalı format!"); return

        if any(r.tarih == tarih and r.saat == saat and r.durum == "Aktif" for r in liste):
            print("Uyarı: Bu gün ve saatte zaten AKTİF randevu var!"); return

        h_list = list(HIZMETLER.keys())
        for i, h in enumerate(h_list, 1): print(f"{i}. {h} ({HIZMETLER[h][0]} TL)")
        secim = int(input("Hizmet No: ")) - 1
        hizmet = h_list[secim]
        u, m = HIZMETLER[hizmet]

        vip = input("VIP olsun mu? (%20 fark) [E/H]: ").strip().upper() == "E"
        yeni_id = max([r.id for r in liste], default=0) + 1
        liste.append((VipRandevu if vip else Randevu)(yeni_id, ad, tarih, saat, hizmet, u, m))
        kaydet(liste)
        print("Randevu eklendi.")
    except (ValueError, IndexError):
        print("Hata: Geçersiz seçim yaptınız!")

def ara(liste):
    q = input("Aranacak İsim: ").strip().lower()
    sonuc = [r for r in liste if q in r.ad.lower()]
    listele(sonuc) if sonuc else print("Kayıt bulunamadı.")

def durum_guncelle(liste, yeni_durum):
    aktifler = [r for r in liste if r.durum == "Aktif"]
    if not aktifler: print("Aktif randevu yok."); return
    listele(aktifler)
    try:
        hedef = int(input(f"{yeni_durum} yapılacak ID: "))
        for r in aktifler:
            if r.id == hedef:
                r.durum = yeni_durum
                kaydet(liste)
                print(f"Randevu '{yeni_durum}' olarak güncellendi."); return
        print("Hata: Aktif listede bu ID bulunamadı.")
    except ValueError:
        print("Hata: Sayısal bir ID girin!")

def rapor(liste):
    tamamlanan = [r for r in liste if r.durum == "Tamamlandı"]
    if not tamamlanan: print("Tamamlanan randevu yok."); return

    # NumPy Hesaplamaları
    ucretler = np.array([r.ucret for r in tamamlanan])
    maliyetler = np.array([r.maliyet for r in tamamlanan])
    gelir, kar = np.sum(ucretler), np.sum(ucretler - maliyetler)
    print(f"\nToplam Gelir: {gelir:.0f} TL | Net Kâr: {kar:.0f} TL (%{kar/gelir*100:.1f}) | Ortalama Ücret (NumPy): {np.mean(ucretler):.2f} TL")

    # Pandas Hizmet Analizi
    df = pd.DataFrame([r.to_dict() for r in tamamlanan])
    df["kar"] = df["ucret"] - df["maliyet"]
    ozet = df.groupby("hizmet").agg(Adet=("id", "count"), Gelir=("ucret", "sum"), Kar=("kar", "sum"))
    print("\n--- Hizmet Bazlı Rapor (Pandas) ---\n", ozet)

# --- 4. ANA MENÜ ---
def main():
    randevular = yukle()
    while True:
        print("\n1.Ekle | 2.Listele | 3.Ara | 4.İptal Et | 5.Tamamla | 6.Gelir/Kâr | 0.Çıkış")
        sec = input("Seçim: ").strip()
        if sec == "1": ekle(randevular)
        elif sec == "2": listele(randevular)
        elif sec == "3": ara(randevular)
        elif sec == "4": durum_guncelle(randevular, "İptal")
        elif sec == "5": durum_guncelle(randevular, "Tamamlandı")
        elif sec == "6": rapor(randevular)
        elif sec == "0": break
        else: print("Geçersiz seçim!")

if __name__ == "__main__":
    main()