# Bu paketli ürün ultra-işlenmiş mi?

Seray Fırıncıoğulları · Makine Öğrenmesi dönem projesi

Ambalajın arkasındaki besin değerleri tablosuna (100 g başına enerji, yağ, doymuş yağ, karbonhidrat, şeker, lif, protein, tuz) ve ürünün kaba kategorisine bakarak ürünün ultra-işlenmiş (NOVA 4) olup olmadığını tahmin eden model ve Streamlit uygulaması.

- `ultra_islenmis_urun_tahmini.ipynb`: veri hazırlama, modeller, değerlendirme (Türkçe açıklamalı)
- `uygulama.py`: Streamlit uygulaması (sadece test verisindeki ürünler seçilebilir)
- `veri_alt_kumesi_olustur.py`: ham Open Food Facts dosyasından `urunler_alt_kume.csv` dosyasını oluşturan betik
- Çalıştırmak için: `uygulamayi_baslat.bat` ya da `pip install -r requirements.txt` ve `streamlit run uygulama.py`

Veri: [Open Food Facts](https://world.openfoodfacts.org/data), Open Database License (ODbL) ile lisanslıdır. `urunler_alt_kume.csv` ve `test_urunleri.csv` bu veritabanından türetilmiştir ve aynı lisansla paylaşılır.
