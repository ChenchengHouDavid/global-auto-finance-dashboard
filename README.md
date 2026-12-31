# Global Auto Finance Dashboard

[Open the dashboard](https://chenchenghoudavid.github.io/global-auto-finance-dashboard/) · [UK market study](https://chenchenghoudavid.github.io/global-auto-finance-dashboard/output/countries-en/united_kingdom.html)

**Xiaomi Technology internship project · Comparative market research and data engineering**

How do borrowing costs, vehicle financing and insurance differ across markets? I built a dashboard covering **35 markets** to compare full-year 2025 vehicle sales with 2025–26 finance and insurance research. The [UK study](https://chenchenghoudavid.github.io/global-auto-finance-dashboard/output/countries-en/united_kingdom.html) follows one market from vehicle registrations through lender concentration, insurance pricing and regulation.

## Methods and technical skills

| Skill | How I applied it |
| --- | --- |
| Research automation · Python and Playwright | I used [browser automation](output/playwright_research.py) to collect web evidence and structured the results as JSON for review. |
| Data quality · Python and JSON | I mapped local product names to comparable categories. The [source tracking module](output/datapoint_sources.py) associates individual figures with their verification status and available source evidence. |
| Reporting · Python and openpyxl | I used [Python templates](output/generate_dashboards.py) to generate market pages and [openpyxl](output/generate_excel.py) to export an [Excel workbook](output/auto_finance_global.xlsx) for further analysis. |
| Visualization · HTML, CSS, JavaScript and Chart.js | I combined cross-market charts with individual market pages. The English edition uses responsive cards, wrapping labels and independently scrollable tables. |

**Example finding.** UK battery electric vehicles rose from 11.6% of new registrations in 2021 to 23.4% in 2025. That is an increase of 11.8 percentage points. The UK dashboard pairs the share with registration volumes so readers can distinguish changes in adoption from changes in the overall market.

## Explore the research

- Select a market to review sales, battery electric vehicle (BEV) adoption, leading brands, lenders and insurance products.
- Scroll below the market cards to compare policy rates, borrowing costs, delinquency indicators and financing uptake. The payment comparison pairs the Tesla Model 3 and Volkswagen ID.7 where quotes are available.
- Open the UK study for a closer look at registrations, lender concentration, insurance premiums, product offers and regulatory requirements.

## Reading the figures

Population is shown in millions. BEV share is the proportion of vehicle sales accounted for by battery electric vehicles. A captive lender is a finance company owned by a manufacturer. Local product names are retained alongside English descriptions.

| Product | What to compare |
| --- | --- |
| Standard loan | Interest rate, deposit and repayment term |
| Balloon loan | Monthly payments and the larger final payment |
| Personal contract purchase (PCP) | Optional final payment, mileage limit and return terms |
| Operating lease | Rental period, mileage allowance and included services |
| Finance lease | Payment obligations, residual risk and end-of-term options |
| Islamic finance | Agreed markup in a sale or rent under a lease |

Product groupings are analytical comparisons. Rights and obligations vary by contract and jurisdiction. Compare deposits, duration, mileage and final payments before interpreting a monthly price. Estimates and unverified figures are marked where the research identifies them. Where a source note is unavailable publicly, the English study labels it as a research note and omits the internal link.

## Project files

The site uses static HTML and Chart.js. Serve the repository root with `python3 -m http.server 8000` and open [the local dashboard](http://localhost:8000/). Charts load from a CDN.

- [English overview](index.html) and [English market pages](output/countries-en/)
- [Research](research/) and [Excel workbook](output/auto_finance_global.xlsx)
- [Original generation scripts](output/) for the underlying research. Run them in a separate working copy because the legacy HTML generator writes to the dashboard paths. The English pages are maintained separately.

GitHub Pages publishes the root of the `gh-pages` branch. Keep that branch in sync with reviewed changes on `main`.

## Portfolio disclosure

I developed this project during my internship at **Xiaomi Technology**. I removed sensitive company information from this portfolio edition. It is shared solely to demonstrate my research process, technical skills and development as an analyst. The analysis is my own and does not represent an official Xiaomi publication or company position.

## Original Chinese edition

[中文看板](https://chenchenghoudavid.github.io/global-auto-finance-dashboard/index.zh.html) · [中文说明](README.zh.md) · [原始国家及地区页面](output/countries/)
