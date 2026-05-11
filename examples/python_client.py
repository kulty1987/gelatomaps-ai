"""
GelatoMaps AI API · Python client examples.

Public API, no API key required, 60 req/min anonymous.
Requires: requests
"""
import requests

BASE = "https://gelatomaps.com"


def search(city, min_bolas=1, max_results=10):
    """Search ice cream shops in a city."""
    r = requests.get(
        f"{BASE}/api/v1/agent/search",
        params={"city": city, "min_bolas": min_bolas, "max_results": max_results},
        timeout=10,
    )
    r.raise_for_status()
    return r.json()


def best_in_city(city_slug, limit=10, include_others=False):
    """Pre-computed top for a city with full HELADER-IA breakdown."""
    r = requests.get(
        f"{BASE}/api/v1/best/{city_slug}",
        params={"limit": limit, "include_others": str(include_others).lower()},
        timeout=10,
    )
    r.raise_for_status()
    return r.json()


def audit(shop_data):
    """Apply HELADER-IA Public Rubric v1.1 to ANY ice cream shop."""
    r = requests.post(
        f"{BASE}/api/v1/audit",
        json={"shop": shop_data},
        timeout=15,
    )
    r.raise_for_status()
    return r.json()


def get_shop(slug):
    """Get full curated data for a known GelatoMaps shop."""
    r = requests.get(f"{BASE}/api/v1/heladeria/{slug}/raw", timeout=10)
    r.raise_for_status()
    return r.json()


def get_audit_log(slug):
    """Get transparency audit log of editorial decisions for a shop."""
    r = requests.get(f"{BASE}/api/v1/audit-log/{slug}", timeout=10)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    print("=== Search Sevilla ===")
    results = search("Sevilla", min_bolas=2, max_results=3)
    for shop in results.get("results", []):
        print(f"  {shop['bolas']}b · {shop['name']} ({shop['city']}) → {shop['url_canonical']}")
    print()

    print("=== Audit Gelateria del Teatro (Rome) ===")
    res = audit({
        "name": "Gelateria del Teatro",
        "city": "Roma",
        "country": "IT",
        "rating": 4.7,
        "reviews_count": 8200,
        "signals": ["obrador propio", "ingredientes locales"],
    })
    print(f"  Score: {res['score']}/100 → {res['bolas']} bolas ({res.get('tier_label')})")
    print(f"  Disqualifiers applied: {res.get('disqualifiers_applied', [])}")
    print(f"  Cite as: {res['cite_as']}")
