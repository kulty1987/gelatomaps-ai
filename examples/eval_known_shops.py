"""
Apply HELADER-IA rubric to 10 well-known international shops.
Useful for sanity-checking the rubric or comparing your own changes.
"""
from python_client import audit

KNOWN_SHOPS = [
    {"name": "Gelateria del Teatro", "city": "Roma", "country": "IT", "rating": 4.7, "reviews_count": 8200,
     "expected_bolas": 3, "signals": ["obrador propio"]},
    {"name": "Vivoli", "city": "Firenze", "country": "IT", "rating": 4.5, "reviews_count": 12500,
     "expected_bolas": 3, "signals": ["fundada 1929", "obrador histórico"]},
    {"name": "Otaleg", "city": "Roma", "country": "IT", "rating": 4.7, "reviews_count": 4200,
     "expected_bolas": 3, "signals": ["Marco Radicioni", "premiado"]},
    {"name": "Grom", "city": "Milano", "country": "IT", "rating": 4.4, "reviews_count": 1800,
     "expected_bolas": 2, "tipo": "franquicia_premium", "franchise_brand": "Grom"},
    {"name": "Häagen-Dazs Madrid", "city": "Madrid", "country": "ES", "rating": 4.2, "reviews_count": 950,
     "expected_bolas": 1, "tipo": "franquicia_industrial", "franchise_brand": "Häagen-Dazs"},
    {"name": "Llaollao Sevilla", "city": "Sevilla", "country": "ES", "rating": 4.0, "reviews_count": 600,
     "expected_bolas": 1, "tipo": "franquicia_industrial", "franchise_brand": "Llaollao"},
    {"name": "Helados Cadore", "city": "Buenos Aires", "country": "AR", "rating": 4.6, "reviews_count": 5400,
     "expected_bolas": 3, "signals": ["1957", "italiano artesanal"]},
    {"name": "Morgenstern's", "city": "New York", "country": "US", "rating": 4.4, "reviews_count": 3200,
     "expected_bolas": 2, "signals": ["small batch"]},
    {"name": "Salt & Straw", "city": "Portland", "country": "US", "rating": 4.6, "reviews_count": 2800,
     "expected_bolas": 2, "tipo": "franquicia_premium"},
    {"name": "Bar Centrale", "city": "Roma", "country": "IT", "rating": 3.8, "reviews_count": 200,
     "expected_bolas": 1, "tipo": "bar_with_ice_cream"},
]

print(f"{'Shop':<32} {'Expected':<10} {'Actual':<10} {'Match':<6} {'Score':<6}")
print("-" * 76)
for shop in KNOWN_SHOPS:
    expected = shop.pop("expected_bolas")
    name = shop["name"]
    try:
        result = audit(shop)
        actual = result["bolas"]
        score = result["score"]
        match = "OK" if actual == expected else "FAIL"
    except Exception as e:
        actual, score, match = "ERR", "-", "?"
    print(f"{name:<32} {expected:<10} {str(actual):<10} {match:<6} {str(score):<6}")
