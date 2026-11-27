"""Uploads data/ai-crawler-blocking.csv to OpenML. Needs OPENML_APIKEY."""
import os

import openml
import pandas as pd

STUDY = "https://kokybiskasvetaine.lt/lietuvos-svetainiu-tyrimas-2026/"

DESCRIPTION = f"""**Lithuanian Websites Technical Study 2026: AI crawler blocking in robots.txt**

Share of Lithuanian (.lt) websites whose robots.txt blocks each AI crawler, measured in October 2026 on a sample of 1,093 sites built from public sources (616 online shops, 406 other business sites, 71 public sector sites).

Columns:
- `crawler` - user agent name (GPTBot, ClaudeBot, Google-Extended, PerplexityBot, Bytespider and others; Googlebot for reference)
- `operator_purpose` - who runs the crawler and what it is used for
- `blocked_all_sites_pct` - percentage of all 1,093 sites that block it
- `blocked_ecommerce_pct` - percentage of the 616 online shops that block it

Only aggregated figures are published, no individual site names. The same study also covers on-page SEO elements, structured data and server response time by platform.

Full article, methodology and sample limits (in Lithuanian): [{STUDY}]({STUDY})

Source and author: [KokybiskaSvetaine.lt](https://kokybiskasvetaine.lt/), Justas Arbatauskis. Licence CC BY 4.0.
"""

openml.config.apikey = os.environ["OPENML_APIKEY"]
df = pd.read_csv("data/ai-crawler-blocking.csv")
for col in ("crawler", "operator_purpose"):
    df[col] = df[col].astype(object)

dataset = openml.datasets.create_dataset(
    name="lithuanian-websites-ai-crawler-blocking-2026",
    description=DESCRIPTION,
    creator="Justas Arbatauskis",
    contributor=None,
    collection_date="2026-10",
    language="English",
    licence="CC BY 4.0",
    attributes="auto",
    data=df,
    default_target_attribute=None,
    ignore_attribute=None,
    citation=f"Arbatauskis, J. (2026). Lithuanian Websites Technical Study 2026. KokybiskaSvetaine.lt. {STUDY}",
    row_id_attribute=None,
    original_data_url=STUDY,
    paper_url=STUDY,
    version_label="1",
)
dataset.publish()
print(f"OpenML dataset id: {dataset.dataset_id}")
print(f"https://www.openml.org/search?type=data&id={dataset.dataset_id}")
