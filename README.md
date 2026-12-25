# Fund Behavior: 13F Holdings Analysis

Analyze institutional investor holdings in AI stocks using SEC Form 13F filings.

## Overview

This project parses SEC Form 13F bulk data to examine how hedge funds and institutional investors are positioned in AI-related equities. The analysis enables questions such as:

- Which AI stocks have the largest institutional ownership?
- Which investment managers hold the most AI stock by value?

## Current Capabilities

The `analysis.ipynb` notebook provides:

- **Data loading**: Reads quarterly SEC 13F bulk TSV files (INFOTABLE, COVERPAGE, SUBMISSION)
- **AI stock matching**: Maps CUSIPs to a curated list of AI-related tickers
- **Aggregation by stock**: Ranks AI stocks by total institutional investment value
- **Aggregation by manager**: Identifies funds with the largest AI holdings
- **Options**: Reports calls and puts on AI stocks separately from share holdings

## Setup

### Prerequisites

- Python 3.11+, although Python 3.13 is recommended
- [uv](https://github.com/astral-sh/uv) package manager

### Installation

```bash
# Install uv if needed
curl -LsSf https://astral.sh/uv/install.sh | sh

# Clone and install dependencies
git clone https://github.com/armaanmahmed/fund-behavior.git
cd fund-behavior
uv sync
```

## Usage

```bash
# Start Jupyter
uv run jupyter lab
```

Then open `analysis.ipynb` and run the cells.

### Data

The project uses SEC 13F bulk data in TSV format. Each quarter directory (e.g., `data/raw/2023q4/`) contains:

- `INFOTABLE.tsv` — Holdings data (issuer name, CUSIP, value, shares)
- `COVERPAGE.tsv` — Filer metadata (manager name, report date)
- `SUBMISSION.tsv` — Filing metadata (submission type, filing date)

The notebook supports quarters up to 2023 Q4. Starting in 2024 the SEC changed how the datasets are split by period, and that format isn't supported yet.

**Data sources:**
- [SEC 13F Data Sets](https://www.sec.gov/data-research/sec-markets-data/form-13f-data-sets)
- [sec-13f-data](https://github.com/armaanmahmed/sec-13f-data) — the same quarterly zips (2013 Q2 – 2023 Q4) in bulk, stored with Git LFS. You can copy the `datasets/*_form13f.zip` files you need into `data/raw/` and run `scripts/process_zip_files.sh` from the repo root to unzip them into quarter directories.

## Project Structure

```
fund-behavior/
├── analysis.ipynb      # Main analysis notebook
├── ai_stocks.py        # AI stock ticker definitions
├── scripts/
│   └── process_zip_files.sh  # Unzips quarterly data into data/raw/
├── data/
│   ├── raw/            # 13F bulk data by quarter
│   └── reference/      # SEC reference material (not used by the notebook)
└── pyproject.toml      # Dependencies
```

## AI Stock Universe

The `ai_stocks.py` module defines the AI stock universe across categories:

- **Semiconductors**: NVDA, AMD, AVGO, TSM, ASML, MU, INTC
- **Cloud infrastructure**: MSFT, GOOGL, AMZN, ORCL
- **Enterprise platforms**: PLTR, AI
- **AI-enhanced SaaS**: CRM, NOW
- **Data platforms**: SNOW
- **Consumer applications**: META, DUOL, ADBE
- **Hardware infrastructure**: ANET, DELL, SMCI, AMAT, LRCX, KLAC, QCOM
- **Robotics/autonomy**: TSLA

## Additional Resources

- [SEC Form 13F FAQ](https://www.sec.gov/rules-regulations/staff-guidance/division-investment-management-frequently-asked-questions/frequently-asked-questions-about-form-13f)
- [SEC Company Tickers](https://www.sec.gov/files/company_tickers.json) (copy in `data/reference/`, reference only)
- The README for the Form 13F datasets (included in `data/reference/`)

## License

MIT, see [LICENSE](LICENSE).