# Lithuanian Websites Technical Study 2026

Aggregated results of a technical study of **1,093 Lithuanian (.lt) websites**, measured in October 2026: 616 online shops, 406 other business sites and 71 public sector sites. The sample was built from public sources.

Full article, methodology and sample limits (in Lithuanian): https://kokybiskasvetaine.lt/lietuvos-svetainiu-tyrimas-2026/

## Files

| File | What it shows |
|---|---|
| [`data/ai-crawler-blocking.csv`](data/ai-crawler-blocking.csv) | Share of sites whose robots.txt blocks each AI crawler (GPTBot, ClaudeBot, Google-Extended, PerplexityBot and others), all sites and online shops |
| [`data/seo-elements-by-segment.csv`](data/seo-elements-by-segment.csv) | Basic on-page SEO elements and structured data by segment |
| [`data/ttfb-by-platform.csv`](data/ttfb-by-platform.csv) | Server response time (TTFB) median and share of sites within 0.8 s, by platform |

## Chart

![Median time to first byte vs share of sites answering within 0.8 s, by platform](charts/ttfb-by-platform-rawgraphs.svg)

Bubble chart of `data/ttfb-by-platform.csv` (bubble size = number of sites), made with [RAWGraphs](https://www.rawgraphs.io/).

Values are percentages of sites in the segment unless the column name says otherwise. Only aggregated figures are published, no individual site names.

## Also published on

- Zenodo: https://zenodo.org/records/24114593
- figshare: https://doi.org/10.6084/m9.figshare.35140258.v1

## Licence and citation

CC BY 4.0. Please cite the source with a link:

> Arbatauskis, J. (2026). Lithuanian Websites Technical Study 2026. KokybiskaSvetaine.lt. https://kokybiskasvetaine.lt/lietuvos-svetainiu-tyrimas-2026/
