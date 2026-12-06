"""Proje genelindeki sabitler: yollar, seed, bölme oranları.

Tüm notebook'lar ve scriptler bu değerleri buradan okur; böylece
"aynı bölme, aynı seed" ilkesi tek bir yerde garanti edilir (Ödev 3.4).
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "reports" / "figures"
RESULTS = ROOT / "results"

# AgentDojo ham kayıtları (README'deki sparse clone adımıyla gelir) ve türetilmiş tablo.
AGENTDOJO_RUNS = DATA_RAW / "agentdojo" / "runs"
TABLE_PATH = DATA_PROCESSED / "table.csv.gz"
# Üç görevin ortak okuduğu tek eğitim/test bölmesi (indeksler).
SPLIT_PATH = DATA_PROCESSED / "split.json"

# Yeniden üretilebilirlik: her rastgele işlem bu seed'i kullanır.
SEED = 42

# Eğitim / test bölmesi ve çapraz doğrulama ayarları.
TEST_SIZE = 0.20
CV_FOLDS = 5

for _p in (DATA_RAW, DATA_PROCESSED, FIGURES, RESULTS):
    _p.mkdir(parents=True, exist_ok=True)
