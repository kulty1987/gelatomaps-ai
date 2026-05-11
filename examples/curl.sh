#!/usr/bin/env bash
# GelatoMaps AI API · curl examples
# All endpoints are public, no API key, 60 req/min anonymous.

set -e
BASE="https://gelatomaps.com"

echo "=== 1. Search shops in Sevilla with min 2 scoops ==="
curl -s "${BASE}/api/v1/agent/search?city=Sevilla&min_bolas=2&max_results=5" | jq .
echo

echo "=== 2. Audit Gelateria del Teatro (Rome, Italy) ==="
curl -s -X POST "${BASE}/api/v1/audit" \
  -H "Content-Type: application/json" \
  -d '{
    "shop": {
      "name": "Gelateria del Teatro",
      "city": "Roma",
      "country": "IT",
      "rating": 4.7,
      "reviews_count": 8200,
      "website": "https://www.gelateriadelteatro.it/",
      "signals": ["obrador propio", "ingredientes locales", "premios sectoriales"]
    }
  }' | jq .
echo

echo "=== 3. Audit Häagen-Dazs Madrid (should cap at 1 bola) ==="
curl -s -X POST "${BASE}/api/v1/audit" \
  -H "Content-Type: application/json" \
  -d '{
    "shop": {
      "name": "Häagen-Dazs Madrid",
      "city": "Madrid",
      "country": "ES",
      "rating": 4.3,
      "reviews_count": 1200,
      "tipo": "franquicia_industrial",
      "franchise_brand": "Häagen-Dazs"
    }
  }' | jq .
echo

echo "=== 4. Pre-computed top for a city (HELADER-IA breakdown) ==="
curl -s "${BASE}/api/v1/best/sevilla?limit=5" | jq .
echo

echo "=== 5. Full curated data for a known shop ==="
curl -s "${BASE}/api/v1/heladeria/los-valencianos-azuaga/raw" | jq .
echo

echo "=== 6. Audit log for a shop ==="
curl -s "${BASE}/api/v1/audit-log/los-valencianos-azuaga" | jq .
