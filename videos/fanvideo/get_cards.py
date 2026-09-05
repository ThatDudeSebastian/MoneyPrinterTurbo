"""Fetch the three portrait stock photos from Pexels and crop them to 900x1200 (3:4)."""
import pathlib, sys, tomllib, requests
from PIL import Image
from io import BytesIO

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from config import CARDS, CONFIG_TOML

KEY = tomllib.loads(CONFIG_TOML.read_text("utf-8"))["app"]["pexels_api_keys"][0]
OUT = CARDS; OUT.mkdir(parents=True, exist_ok=True)

# An int is a pinned photo id, a str is a search. card_person is pinned because no
# query wording reliably returned a photo with the fan actually visible, and the
# top hit for a query drifts over time anyway.
QUERIES = {
    "card_fan":    "table fan",
    "card_person": 10343076,        # woman on a bed in front of a spinning floor fan
    "card_skin":   "sweat drops skin macro",
}

for name, q in QUERIES.items():
    if isinstance(q, int):
        photo = requests.get(f"https://api.pexels.com/v1/photos/{q}",
                             headers={"Authorization": KEY}, timeout=30).json()
    else:
        r = requests.get("https://api.pexels.com/v1/search",
                         headers={"Authorization": KEY},
                         params={"query": q, "orientation": "portrait", "per_page": 5},
                         timeout=30)
        r.raise_for_status()
        photos = r.json()["photos"]
        if not photos:
            print(f"{name}: NO RESULTS for {q!r}"); continue
        photo = photos[0]

    im = Image.open(BytesIO(requests.get(photo["src"]["large2x"], timeout=60).content)).convert("RGB")
    # centre-crop to 3:4 then resize
    w, h = im.size
    tw, th = (w, int(w * 4 / 3)) if w * 4 / 3 <= h else (int(h * 3 / 4), h)
    im = im.crop(((w - tw) // 2, (h - th) // 2, (w - tw) // 2 + tw, (h - th) // 2 + th))
    im.resize((900, 1200), Image.LANCZOS).save(OUT / f"{name}.png")
    print(f"{name}: ok  <- {photo['photographer']}  ({q})")
