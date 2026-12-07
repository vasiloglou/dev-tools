# Source observations for the December 6, 2026 price scenario

Captured December 6, 2026. Units are USD per million tokens. The standard rates below were displayed by the official direct API sources when checked. The [versioned rate card](../../../../examples/token-accounting-api-rates.json) preserves these observed values for replay. Its SHA-256 is `b5e545d2e076e25a7dc3bf99114a9ab419444be8264571af4555f01844b28df43`.

| Direct model | Tier and context | Fresh input | Cache read | Cache write by duration | Output |
|---|---|---:|---:|---|---:|
| gpt-6.2-sol | OpenAI Standard, short context | 2.00 | 0.10 | 30m 2.50, 12h 5.00 | 10.00 |
| claude-opus-4-8 | Anthropic direct Standard | 5.00 | 0.50 | 5m 6.25, 1h 10.00 | 25.00 |

- [OpenAI API pricing, Standard text inputs](https://developers.openai.com/api/docs/pricing?latest-pricing=standard)
- [Claude Opus 4.8 direct model specifications and rates](https://platform.claude.com/docs/en/models/opus-4-8/overview)
- [Anthropic API pricing](https://platform.claude.com/docs/en/about-claude/pricing)

The dated observation records the figures shown by the official pages. The providers can revise the live URLs.
