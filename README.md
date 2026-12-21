# Andrew Barnes

**FP&A and strategic finance** · [LinkedIn](https://www.linkedin.com/in/andrew-barnes-705a08195/) · [Portfolio](https://bortlesboat.github.io/)

I’m a lead financial analyst. I work with budget owners on annual plans, monthly forecasts and decisions about hiring and vendor costs.

I streamlined monthly reporting from ten data pulls to one. Budget owners could see results within hours of accounting close.

## Can we reallocate the unused marketing budget?

In my sample SaaS budget, revenue hit plan and marketing spend came in 40% below budget. I’d hold off on reallocating it. Hosting and support software both ran over budget, and a delayed campaign could wipe out January’s gain.

[Read the forecast memo and try the Excel model](forecast-review/README.md). I built [Finance File Triage](https://bortlesboat.github.io/variance-memo/) to flag variances and trace them to the original spreadsheet rows. Select **Load demo sample** to follow along.

## Do Anthropic’s Economic Index figures tie to the data?

I recomputed 25 figures from the December 2026 release, and all 25 tie. The income chart took two details the release leaves out: which GDP figures it uses and which countries it includes.

[Read the tie-out](https://github.com/Bortlesboat/economic-index-tieout).

## Code I’ve contributed

- **[Anthropic’s Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python/pull/642)** · Fixed a shutdown race that could lose the last message in a session.
- **[OpenAI’s Python SDK](https://github.com/openai/openai-python/pull/2993)** · Made a response-format helper public, so people no longer import it from a private module.
- **[n8n’s QuickBooks node](https://github.com/n8n-io/n8n/pull/40724)** · Fixed filtered requests that could drop matching records when returning all results.
- **[Google’s BigQuery client for Go](https://github.com/googleapis/google-cloud-go/pull/21155)** · Decoded NUMERIC values about three times faster in its benchmark by skipping a round trip through text.
- **[Fivetran’s Stripe models](https://github.com/fivetran/dbt_stripe/pull/163)** · Fixed a SQL calculation that dropped fractional invoice prices. A line totaling 21 across five units now gives a unit price of 4.2 instead of 4.
- **[ffn](https://github.com/pmorissette/ffn/pull/299)** · Fixed a bug where a gap in one investment’s price history changed the performance statistics of another.

## Bitcoin tools I maintain

I maintain [bitcoin-mcp](https://github.com/Bortlesboat/bitcoin-mcp) and [bitcoin-api](https://github.com/Bortlesboat/bitcoin-api). The first connects AI clients to Bitcoin data. The second is a fee and mempool API you can host yourself.

When I upgraded both projects to MCP SDK 2, I checked them on Python 3.10 through 3.12. The [MCP integration tests](https://github.com/Bortlesboat/bitcoin-mcp/actions/runs/38087588041) exercised five tools against Bitcoin Core and Knots. The [API checks](https://github.com/Bortlesboat/bitcoin-api/actions/runs/38087581713) ran a dependency audit and the test suite on each Python version.

Report security issues privately through the [bitcoin-mcp policy](https://github.com/Bortlesboat/bitcoin-mcp/blob/main/SECURITY.md) or the [bitcoin-api policy](https://github.com/Bortlesboat/bitcoin-api/blob/master/SECURITY.md).

## Other projects

I built [Agent Payment Ledger](https://github.com/Bortlesboat/x402-insights) to trace approvals, retries and payments in automated workflows, and [qlib-options](https://github.com/Bortlesboat/qlib-options) to collect daily options data for research.

[More contributions](github-contributions.md) · [Bitcoin research](bitcoin-research/README.md)
