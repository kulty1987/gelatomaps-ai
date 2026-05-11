# Contributing to gelatomaps-ai

Thanks for considering a contribution. We welcome three kinds, and explicitly reject one.

## Welcome

### 1. Disqualifiers for non-Spanish franchises

The current `disqualifiers` list in `schemas/eval-rubric.v1.json` is ES-centric. We need community help to extend it.

To propose a new disqualifier, open an Issue using the "Disqualifier proposal" template. Include:
- Franchise name (the brand on the storefront)
- Country of origin and main markets
- Evidence of industrial/centralized production
- Suggested category: `industrial_franchise` (cap 1) or `premium_franchise` (cap 2)

The editorial committee reviews weekly. Accepted proposals merge into the next v1.x.

### 2. Bug reports

Use the "Bug report" template. Specify:
- Endpoint or page affected
- Expected behavior vs actual behavior
- Reproduction (curl command, browser steps, MCP client config)

### 3. Test cases

If you apply the rubric to a shop you know well and the result doesn't match your gut, file an Issue with the "Rubric feedback" template. Include:
- Shop name, city, country
- Public data you used (rating, reviews, website)
- The result you got from `/api/v1/audit`
- The result you expected and why

We use these as regression tests.

## NOT welcome

### Pull requests adding/removing/modifying a specific shop's bolas

Editorial decisions go through `hola@gelatomaps.com` with evidence. PRs touching shop data will be closed.

### Pull requests changing weights without RFC

Open an Issue first. Discuss. If consensus, then PR. Weights reflect editorial values, not technical optimization.

## RFC process for rubric changes

For any change to weights, disqualifiers, or tier boundaries:

1. Open Issue titled `RFC: <short description>` with current behavior, proposed behavior, reasoning, and expected impact (how many shops change tier).
2. Two-week comment period.
3. Editorial committee decides. Decision posted in the Issue.
4. If accepted, PR follows.

## License

By contributing, you agree your contribution is licensed under:
- **MIT** for code (everything in `examples/`, `manifests/`, `.github/`)
- **CC-BY-4.0** for rubric content (the methodology, weights, tier definitions, schemas/eval-rubric.v1.json)
