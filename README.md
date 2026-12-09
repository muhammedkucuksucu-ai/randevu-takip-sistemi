# Sağlıklı Yaşam Kompleksi - Randevu ve Gelir Takip Sistemi

Bu proje, Python kullanılarak terminal üzerinden çalışan bir randevu yönetim ve gelir/kâr analiz sistemidir.

## Özellikler
- **Randevu Yönetimi:** Yeni randevu ekleme, listeleme, müşteri adına göre arama, iptal etme ve tamamlama.
- **Çakışma Kontrolü:** Aynı gün ve saatte birden fazla aktif randevu oluşturulmasını engeller.
- **OOP ve Kalıtım:** `Randevu` ana sınıfı ve ondan türetilen `VipRandevu` alt sınıfı kullanılmıştır.
- **Veri Kalıcılığı (JSON):** Tüm kayıtlar `randevular.json` dosyasında saklanır.
- **Gelir ve Kâr Analizi:** `NumPy` ile tamamlanan hizmetlerin ortalama ücreti, `Pandas` ile hizmet bazlı adet, gelir ve kâr dağılımı hesaplanır.

## Kurulum ve Çalıştırma

1. Gerekli kütüphaneleri yükleyin:
   ```bash
   pip install numpy pandas
## Veri Yapisi
Sistem ilk acilista en az 20 ornek kaydi otomatik olarak JSON formatinda olusturur.

## Veri Yapisi
Sistem ilk calistirmada 20 ornek kaydi otomatik olarak JSON formatinda olusturur.
