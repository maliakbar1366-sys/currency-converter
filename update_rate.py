import json
import urllib.request
from datetime import datetime, timezone, timedelta

# دریافت نرخ از Frankfurter API (منبع: بانک مرکزی اروپا)
url = "https://api.frankfurter.app/latest?from=USD&to=EUR"

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
with urllib.request.urlopen(req, timeout=15) as response:
    data = json.loads(response.read().decode('utf-8'))

usd_to_eur = data['rates']['EUR']
eur_to_usd = round(1 / usd_to_eur, 6)

# زمان فعلی به وقت تهران (UTC+3:30)
tehran_tz = timezone(timedelta(hours=3, minutes=30))
now_tehran = datetime.now(tehran_tz).strftime("%Y-%m-%d %H:%M")

output = {
    "usd_to_eur": usd_to_eur,
    "eur_to_usd": eur_to_usd,
    "date": data.get("date", ""),
    "updated_at_tehran": now_tehran,
    "source": "Frankfurter API (European Central Bank)"
}

with open("rate.json", "w", encoding="utf-8") as f:
    json.dump(output, f, ensure_ascii=False, indent=2)

print("Rate updated successfully:", output)
