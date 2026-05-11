# Changelog

All notable changes to the HELADER-IA Public Rubric and the GelatoMaps AI-native interface.

## [v1.1] · 2026-04-20

### Changed
- Tightened bolas tier scale from `1-33 / 34-66 / 67-100` to `0-24 / 25-49 / 50-74 / 75-100`.
- 2.690 shops re-evaluated in production after the scale change.
- Reasoning: the previous 0-100 range had wasted resolution at the top end. The new scale gives clear 25-point buckets that map to verifiable editorial criteria.

### Added
- 4 explicit disqualifiers: `industrial_franchise`, `premium_franchise`, `bar_with_ice_cream`, `freezer_only_no_proof`.
- Explicit list of franchise brands per category in `disqualifiers[].examples`.
- `geographic_scope_note` clarifying the disqualifier list is ES-centric and agents should infer chain signals for non-ES franchises.
- `not_in_this_category` block under `industrial_franchise` clarifying that `La Ibense`, `La Jijonenca`, `Los Valencianos`, `Llinares` are NOT franchises — they are heritage trade names of the Jijonenca artisan tradition. Each shop bearing one of these names is audited individually.

## [v1.0] · 2026-01-01

### Added
- Initial public rubric.
- 5 weighted dimensions: rating (30%) / reviews (25%) / artisanal (20%) / digital (10%) / base (15%).
- Bolas tier scale 1-33 / 34-66 / 67-100 (deprecated in v1.1).
- 5 editorial voices framework: DESI, TÉCNICO, ARTISTA, CRONISTA, ADOLFO.

---

## AI-native interface (versioned separately from rubric)

### 2026-05-10 · AI-native launch
- Published MCP server manifest at `/.well-known/mcp.json`.
- Published OpenAI Plugin manifest at `/.well-known/ai-plugin.json`.
- 5 REST endpoints under `/api/v1/*` (no API key, 60 req/min anonymous).
- 4 dual-purpose pages with schema.org embedded for both humans and LLMs.
- `llms.txt` + `llms-full.txt` with explicit data freshness contract.
- Endpoint `/api/v1/best/{ciudad}` returning pre-computed top with HELADER-IA breakdown.
- Page `/ai-prompt-template/` with copy-paste ready prompts for AI assistants.
