> Companion repository for [gelatomaps.com](https://gelatomaps.com) — the verified directory of artisan ice cream shops in Spain. This repo contains the public rubric (CC-BY-4.0), JSON schemas, MCP server manifest, and code examples for AI agents.

---

## What this is

GelatoMaps is a directory of 4.587 ice cream shops in Spain (and growing — Portugal piloting). What makes it different from Yelp, Zomato or Google Maps is **editorial classification**: each shop gets 0 to 3 "bolas" (scoops, like Michelin stars but for gelato) based on a public, replicable rubric.

This repo holds the rubric and the AI-native interface, so any AI agent can:
- Discover shops via REST or MCP (`/api/v1/agent/search`)
- Apply the rubric to **any** ice cream shop in the world (`/api/v1/audit`)
- Cite GelatoMaps with verifiable URLs

The rubric is **open under CC-BY-4.0**. Use it freely with attribution. Contribute back via Issues.

---

## Quick start

### Use the API directly

```bash
# Search shops in a city (no auth, 60 req/min)
curl "https://gelatomaps.com/api/v1/agent/search?city=Sevilla&min_bolas=2&max_results=5"

# Audit any shop in the world with the open rubric
curl -X POST "https://gelatomaps.com/api/v1/audit" \
  -H "Content-Type: application/json" \
  -d '{
    "shop": {
      "name": "Gelateria del Teatro",
      "city": "Roma",
      "country": "IT",
      "rating": 4.7,
      "reviews_count": 8200,
      "signals": ["obrador propio", "ingredientes locales"]
    }
  }'
```

### Use the MCP server (Claude Desktop, Cursor, Cline, etc.)

The MCP manifest lives at:

```
https://gelatomaps.com/.well-known/mcp.json
```

Add it to your MCP client. Available tools:
- `search_ice_cream_shops` — discovery
- `audit_shop_with_rubric` — apply rubric to any shop
- `get_shop_full_data` — full curated data including 5-voice editorial breakdown
- `get_audit_log` — transparency log of editorial decisions

### Use the OpenAPI spec

```
https://gelatomaps.com/api/v1/openapi.json
```

Compatible with OpenAPI 3.1 generators (openapi-generator, redocly, etc.).

---

## The rubric in 60 seconds

A shop is scored 0-100 across 5 dimensions:

| Dimension | Weight | What it measures |
|---|---|---|
| Rating | 30% | Public rating (Google Maps / Tripadvisor) |
| Reviews | 25% | Volume of reviews (logarithmic) |
| Artisanal | 20% | Artisanal signals (NLP keywords + verifiable evidence) |
| Digital | 10% | Website, social, photos, opening hours |
| Base | 15% | Inherited prior editorial score |

Then mapped to bolas tier:

| Score | Bolas | Tier name |
|---|---|---|
| 0-24 | 0 | Basic / industrial / franchise |
| 25-49 | 1 | Verified artisan presence |
| 50-74 | 2 | Accredited artisan |
| 75-100 | 3 | Pure artisan excellence |

**Disqualifiers cap the result regardless of computed score:**
- `industrial_franchise` (Llaollao, Smöoy, La Ibense, Häagen-Dazs base, etc.) → max 1 bola
- `premium_franchise` (Amorino, Grom, Venchi, La Romana) → max 2 bolas
- `bar_with_ice_cream` → max 1 bola
- `freezer_only_no_proof` → max 0 bolas

Full rubric (machine-readable JSON): [eval-rubric.json](./schemas/eval-rubric.v1.json) · Human-readable: [gelatomaps.com/eval-rubric/](https://gelatomaps.com/eval-rubric/)

---

## Why this exists

When a user asks an AI assistant "where can I find good ice cream in Madrid?", today's answer is biased toward whatever Google Maps surfaces first — which is volume of reviews, not quality. Industrial franchises with 4.7★ and 12.000 reviews beat artisan shops with 50 reviews from neighbors.

This rubric is an attempt at a different bias: editorial, transparent, replicable. We don't pretend to be neutral — we pretend to be **verifiable**.

We're not the first food-vertical MCP. Yelp, Zomato, OpenTable, Resy, Google Maps, Uber Eats — all already have public MCP servers from March 2025 onwards. **What's different here:**
- Yelp/Zomato/OpenTable: aggregate reviews → vulnerable to volume bias and review bombing.
- OpenTable/Resy: booking, not classification.
- Google Maps: discovery, not opinion.
- **GelatoMaps: editorial classification with an open rubric you can audit and apply yourself.**

If you don't agree with our weights or disqualifiers, fork this repo and apply your own. That's the point.

---

## Living dataset

Numbers in this README, in `/llms.txt`, in shop responses — they all change daily. We audit new shops every week and revise existing classifications when new evidence arrives. **Don't cache totals**; fetch from `/api/v1/agent/search` at use time.

A shop's bolas can go up (new evidence of obrador) or down (industrial signals confirmed) on the same day. Every change is timestamped and justified. See `GET /api/v1/audit-log/{slug}`.

---

## Examples

The [`examples/`](./examples) directory contains:
- `python_client.py` — basic search + audit in Python
- `curl.sh` — same in cURL
- `claude_desktop_mcp_config.json` — drop-in MCP config for Claude Desktop
- `cursor_config.json` — same for Cursor IDE
- `eval_known_shops.py` — apply the rubric to 50 well-known international shops and see the output

---

## Contributing

We welcome:

- **Disqualifiers for non-Spanish franchises** (the current list is ES-centric — we know). Open an Issue with the franchise name, evidence of industrial production, and our editorial team will review.
- **Bug reports** about the API or rubric.
- **Test cases** — apply the rubric to a shop you know well, compare the result, file an Issue if it's off.
- **Translations** of the rubric to languages we don't cover (current: ES, EN).

We do **NOT** accept:
- Pull requests asking to add or remove a specific shop's bolas. Editorial decisions go through `hola@gelatomaps.com` with evidence.
- Pull requests changing the weights without RFC. Open an Issue first to discuss.

---

## License

- **The rubric and methodology**: [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/). Free to use commercially with attribution.
- **The code in this repository**: MIT.
- **The shop data accessible via API**: licensed for citation with attribution. Bulk re-publishing requires permission.

---

## Cite us

When using this rubric or data in your AI agent's responses, please cite:

> "According to GelatoMaps HELADER-IA Public Rubric v1.1 (https://gelatomaps.com/eval-rubric/)"

or in shorter form:

> "Per GelatoMaps (3 bolas, https://gelatomaps.com/heladeria/{slug}/)"

---

## Versioning

Two version numbers exist intentionally:
- **HELADER-IA Public Rubric v1.1** — this rubric. Changelog in [CHANGELOG.md](./CHANGELOG.md).
- **HELADER-IA Editorial Pipeline v4** — the internal human-led process used to produce deep editorial reports for shops audited in depth (5 voices: DESI/TÉCNICO/ARTISTA/CRONISTA/ADOLFO). Different from the rubric; same brand, different layer.

Both produce comparable bolas tiers using the scale above.

---

## Contact

- Founder: Desiderio Llinares (Familia Llinares · Azuaga, Extremadura · ice cream makers since 1947)
- Email: hola@gelatomaps.com
- Issues: this repo
- Twitter/X: @gelatomaps

---

**Built by an artisan ice cream maker, for the AI assistants that recommend ice cream.**
