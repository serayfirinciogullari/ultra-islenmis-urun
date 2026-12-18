"""
Open Food Facts ham dosyasından projede kullanılan küçük veri setini oluşturur.

Ham dosya (yaklaşık 1,57 GB, sekmeyle ayrılmış, sıkıştırılmış):
    https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz
Kaynak sayfası ve lisans (ODbL): https://world.openfoodfacts.org/data

Kullanım:
    python veri_alt_kumesi_olustur.py <ham_dosyanin_yolu>

Ne yapıyor?
1. Dosyanın tamamını belleğe almadan 200.000 satırlık parçalar hâlinde okur (chunksize).
2. Sadece gereken sütunları okur (usecols).
3. NOVA grubu (1-4) olmayan ürünleri atar: etiketi olmayan ürünle model eğitilemez.
4. Besin tablosu hiç girilmemiş ürünleri atar (enerji, yağ, şeker, tuz, protein,
   karbonhidrat sütunlarının hepsi boşsa).
5. Kalan ürünlerden sabit random_state=42 ile her sınıftan 20.000 ürün seçer:
   20.000 ultra-işlenmiş (NOVA 4) + 20.000 ultra-işlenmemiş (NOVA 1, 2, 3).
   Sabit sayı yüzünden aynı ham dosyayla her çalıştırmada aynı ürünler seçilir.
6. Sonucu urunler_alt_kume.csv olarak kaydeder.

Kopya, aykırı değer, eksik değer temizliği burada YAPILMAZ; hepsi defterde
görünür hücrelerde yapılır.
"""
import csv
import sys
from pathlib import Path

import pandas as pd

SUTUNLAR = [
    "code", "product_name", "brands", "countries_en", "labels_en",
    "main_category_en", "pnns_groups_1", "pnns_groups_2",
    "additives_n", "nutriscore_grade", "nova_group",
    "energy-kcal_100g", "fat_100g", "saturated-fat_100g", "carbohydrates_100g",
    "sugars_100g", "fiber_100g", "proteins_100g", "salt_100g",
]
BESIN_SUTUNLARI = [
    "energy-kcal_100g", "fat_100g", "saturated-fat_100g", "carbohydrates_100g",
    "sugars_100g", "fiber_100g", "proteins_100g", "salt_100g",
]
ZORUNLU_BESINLER = ["energy-kcal_100g", "fat_100g", "carbohydrates_100g",
                    "sugars_100g", "proteins_100g", "salt_100g"]
SINIF_BASINA = 20_000
RANDOM_STATE = 42


def main(ham_yol: str) -> None:
    parcalar = []
    toplam_satir = 0
    nova_olan = 0
    okuyucu = pd.read_csv(
        ham_yol, sep="\t", usecols=SUTUNLAR, dtype=str, chunksize=200_000,
        quoting=csv.QUOTE_NONE, on_bad_lines="skip", encoding="utf-8",
    )
    for parca in okuyucu:
        toplam_satir += len(parca)
        parca["nova_group"] = pd.to_numeric(parca["nova_group"], errors="coerce")
        parca = parca[parca["nova_group"].isin([1, 2, 3, 4])]
        nova_olan += len(parca)
        for s in BESIN_SUTUNLARI + ["additives_n"]:
            parca[s] = pd.to_numeric(parca[s], errors="coerce")
        parca = parca[parca[ZORUNLU_BESINLER].notna().any(axis=1)]
        parcalar.append(parca)
        print(f"okunan satır: {toplam_satir:,}", end="\r")

    veri = pd.concat(parcalar, ignore_index=True)
    print()
    print(f"Ham dosyadaki ürün sayısı      : {toplam_satir:,}")
    print(f"NOVA grubu olan ürün           : {nova_olan:,}")
    print(f"NOVA + besin tablosu olan ürün : {len(veri):,}")
    print("NOVA dağılımı:")
    print(veri["nova_group"].value_counts().sort_index().to_string())

    veri["ultra_islenmis"] = (veri["nova_group"] == 4).astype(int)
    secilen = (
        veri.groupby("ultra_islenmis", group_keys=False)
        .sample(n=SINIF_BASINA, random_state=RANDOM_STATE)
        .sample(frac=1, random_state=RANDOM_STATE)  # sırayı karıştır
        .drop(columns="ultra_islenmis")
        .reset_index(drop=True)
    )
    hedef = Path(__file__).with_name("urunler_alt_kume.csv")
    secilen.to_csv(hedef, index=False, encoding="utf-8")
    print(f"Kaydedildi: {hedef.name} ({len(secilen):,} ürün)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Kullanım: python veri_alt_kumesi_olustur.py <ham_dosyanin_yolu>")
    main(sys.argv[1])
