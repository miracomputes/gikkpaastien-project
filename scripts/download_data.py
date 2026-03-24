import urllib.request
from pathlib import Path
import zipfile

ZIP_URL = "https://datacatalogfiles.worldbank.org/ddh-published/0037712/DR0095335/WDI_CSV_2026_02_25.zip"
DATA_DIR = Path(__file__).resolve().parent.parent / "data"
ZIP_PATH = DATA_DIR / "data.zip"

DATA_DIR.mkdir(parents=True, exist_ok=True)

with urllib.request.urlopen(ZIP_URL) as response, open(ZIP_PATH, "wb") as out_file:
    out_file.write(response.read())

with zipfile.ZipFile(ZIP_PATH, "r") as z:
    z.extractall(DATA_DIR)