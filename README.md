# Is this packaged food ultra-processed?

Give it the nutrition table on the back of a package and it predicts whether the product is **ultra-processed (NOVA 4)**. It also tells you how sure it is.

> The app and the notebook are in Turkish. This README is in English.

## Why
The nutrition label tells you how much sugar or salt is in a product, but nothing about how processed it is. The NOVA group is calculated from the ingredient list, which most people never read. So the question was: **how far can you get from the nutrition table alone?**

## Results
| | |
|---|---|
| Model | Random forest (compared with logistic regression, KNN and a decision tree, tuned with `GridSearchCV`, 5-fold stratified CV) |
| Test accuracy | **79.5%** · F1 0.81 · recall 0.84 · specificity 0.75 |
| When the model is confident (59% of products) | **~90% accuracy** |
| Hardest case | NOVA 3 (cheese, bread, canned food): the difference is in the ingredient list, not the nutrition table |

Adding engineered features or gradient boosting did not move the score. More data helped a little: a separate experiment with a 300,000-product sample raised accuracy by about 2 points. The model still can't see the ingredient list, so the app shows a confidence level instead of a bare yes or no.

## What I was careful about
- **Leakage.** Every column derived from the ingredient list (additive counts, ingredient tags) was removed. Even one of them alone gives a very high score, but then the model would be reading the answer key instead of the nutrition table.
- **Duplicates between train and test.** I checked barcodes, identical nutrition tables, and name + brand pairs. In an earlier project, duplicates had inflated accuracy from 73% to 81%. Here, no product in the test set has a twin in training.
- **Honest baselines.** An "always say ultra-processed" guess already gets F1 0.69, so accuracy and specificity are reported next to F1. The model is also compared with simple rules such as "if it's sugary, it's ultra-processed".
- **No peeking.** The 20% test set stayed locked until the final model was chosen, and it was used once.

## Try it locally
```bash
pip install -r requirements.txt
streamlit run uygulama.py
```
On Windows you can also double-click `uygulamayi_baslat.bat`. You can only pick products from the test set, which the model has never seen.

## Files
- `ultra_islenmis_urun_tahmini.ipynb`: data preparation, models and evaluation, step by step
- `uygulama.py`: the Streamlit app
- `veri_alt_kumesi_olustur.py`: builds `urunler_alt_kume.csv` from the raw Open Food Facts dump

## Data
[Open Food Facts](https://world.openfoodfacts.org/data), licensed under the Open Database License (ODbL). `urunler_alt_kume.csv` and `test_urunleri.csv` are derived from it and shared under the same license.

---

**Built by Seray Fırıncıoğulları**, full-stack developer who also builds ML products.
📫 serayfrncol@gmail.com · 💼 [LinkedIn](https://www.linkedin.com/in/seray-firinciogullari/) · More projects on [my GitHub profile](https://github.com/serayfirinciogullari)
