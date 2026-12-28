# THE SILICON MONOPOLY

### Global Semiconductor Trade & India's Import Dependency

A Python-based data analytics project examining India's semiconductor
trade exposure through historical trade trends, global benchmarking,
supplier concentration, regional dependency, and product-level risk
analysis.

> **Project period:** India historical analysis, 2010--2025\
> **Global comparison:** 2025, HS 8542 only\
> **Product-level analysis:** India HS 8542 subheadings, 2025

------------------------------------------------------------------------

## 1. Project Overview

Semiconductors are critical inputs across electronics, computing,
telecommunications, automotive systems, and industrial technologies.
Their supply chains span multiple economies, making import dependence
and supplier concentration important areas for analysis.

**THE SILICON MONOPOLY** uses international merchandise-trade data to
investigate:

-   How India's semiconductor imports and exports have changed over
    time.
-   How semiconductor devices (HS 8541) differ from electronic
    integrated circuits (HS 8542).
-   How concentrated India's semiconductor suppliers are.
-   Where India sits in the global HS 8542 trade landscape.
-   Which integrated-circuit product groups combine high import value
    with concentrated supplier exposure.

The project turns raw trade records into analytical datasets,
visualisations, risk indicators, and a consolidated Excel workbook.

## 2. Research Questions

1.  How quickly has India's semiconductor-related import bill grown?
2.  How does India's HS 8542 trade position compare with other
    economies?
3.  How concentrated are India's supplier relationships?
4.  Which HS 8542 product groups have the highest supplier
    concentration?
5.  Which product groups should receive attention when financial
    importance and supplier concentration are considered together?

## 3. Analytical Scope

The project uses distinct scopes for different questions. These scopes
should not be mixed when interpreting or comparing totals.

  -----------------------------------------------------------------------
  Analysis          Product coverage  Period            Purpose
  ----------------- ----------------- ----------------- -----------------
  India historical  HS 8541 + HS 8542 2010--2025        Long-term
  trade                                                 import/export
                                                        trends

  Global trade      HS 8542           2025              Economy rankings
  comparison                                            and trade
                                                        balances

  India supplier    HS 8542           2025              Supplier shares
  concentration                                         and concentration

  India             Five HS 8542      2025              Product mix,
  product-level     subheadings                         supplier risk,
  analysis                                              priority
  -----------------------------------------------------------------------

### HS classification used

-   **HS 8541:** Semiconductor devices.
-   **HS 8542:** Electronic integrated circuits.

The global benchmark is deliberately limited to HS 8542. India's
combined HS 8541 + HS 8542 total is broader and must not be compared
directly with the HS 8542-only global total.

## 4. Key Findings

### India historical trade

-   India's combined HS 8541 and HS 8542 imports reached approximately
    **US\$34.72 billion in 2025**.
-   Combined imports increased from approximately **US\$22.08 billion in
    2022** to **US\$34.72 billion in 2025**.
-   The 2022--2025 compound annual growth rate (CAGR) was approximately
    **16.29%**.
-   HS 8542 represented approximately **82.42%** of combined 2025
    imports and contributed approximately **98.84%** of the increase
    between 2022 and 2025.

### Global HS 8542 benchmark

-   India ranked **9th among 115 economies** by HS 8542 imports in the
    2025 comparison dataset.
-   India's HS 8542 imports were approximately **US\$28.616 billion**.
-   Recorded exports were approximately **US\$0.242 billion**,
    equivalent to export coverage of about **0.85%** of imports.
-   The resulting reported trade deficit was approximately **US\$28.37
    billion**.

### Supplier concentration

-   The five largest supplier categories represented approximately
    **91.15%** of India's HS 8542 imports in 2025.
-   China represented approximately **40.92%**.
-   The category **"Other Asia, nes"** represented approximately
    **28.12%**. This is a residual statistical reporting category, not a
    named country, and should not be assigned to a specific economy
    without additional evidence.

### Product-level findings

  HS code   Product group                               Imports (US\$B)    Share
  --------- ----------------------------------------- ----------------- --------
  854231    Processors and controllers                           16.576   57.92%
  854232    Memory ICs                                            6.026   21.06%
  854239    Other integrated circuits                             5.363   18.74%
  854233    Amplifiers                                            0.588    2.06%
  854290    Parts of electronic integrated circuits               0.064    0.22%

-   **Processors and controllers** were the largest category by import
    value.
-   **Amplifiers** had the highest measured product-level supplier
    concentration, with an HHI of approximately **6,068** and a
    largest-supplier share of **77.45%**.
-   **Memory ICs** had the highest top-three supplier share at
    approximately **94.08%**.
-   The project-defined priority model ranked processors and controllers
    first because of their large financial importance.

## 5. Methodology and Metrics

The analysis uses Python to load, clean, validate, aggregate, and
visualise trade data.

  -----------------------------------------------------------------------
  Metric                              Meaning
  ----------------------------------- -----------------------------------
  Import growth                       Percentage change in import value
                                      between periods

  CAGR                                Compound annual growth rate over a
                                      specified period

  Supplier share                      Supplier's share of imports within
                                      the selected product/scope

  HHI                                 Sum of squared supplier percentage
                                      shares; expressed on a 0--10,000
                                      scale

  Top-N concentration                 Combined share of the largest N
                                      supplier categories

  Effective supplier count            Reciprocal of the sum of squared
                                      supplier proportions

  Export coverage                     Exports divided by imports

  Trade balance                       Exports minus imports
  -----------------------------------------------------------------------

The project also uses two constructed decision-support measures:

-   **Product priority score:** combines financial importance and
    supplier concentration using project-defined weights.
-   **Disruption exposure:** sums the import value represented by each
    product group's largest supplier.

These are exploratory analytical measures. They are not official
classifications, disruption probabilities, or forecasts of economic
losses.

## 6. Tools and Technologies

-   Python
-   pandas
-   NumPy
-   Matplotlib
-   Seaborn
-   Jupyter Notebook
-   Visual Studio Code
-   Excel / openpyxl
-   UN Comtrade API

The exact installed package versions can be recorded in a
`requirements.txt` file generated from the final project environment.

## 7. Repository Structure

The project is organised to separate source data, processed outputs,
reference files, notebooks, figures, and reports.

``` text
THE_SILICON_MONOPOLY/
│
├── data/
│   ├── raw/                 # Original API extracts and source files
│   ├── processed/           # Cleaned and aggregated analytical datasets
│   └── reference/           # Project configuration and lookup references
│
├── figures/                 # Exported charts and visualisations
│
├── notebooks/
│   ├── 00_Project_Setup.ipynb
│   └── 02_Exploratory_Data_Analysis.ipynb
│
├── reports/
│   ├── THE_SILICON_MONOPOLY_MASTER_ANALYSIS.xlsx
│   └── Final project report and supporting outputs
│
├── .env                     # Local API credentials; do not commit
├── .gitignore
└── README.md
```

Some generated files may be excluded from a public repository because of
size, licensing, or reproducibility considerations. Update this tree to
match the exact files selected for publication.

## 8. Getting Started

### Prerequisites

-   Python installed.
-   Git installed.
-   Access to the required source data or UN Comtrade API.
-   A code editor such as Visual Studio Code or JupyterLab.

### Clone the repository

``` bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd THE_SILICON_MONOPOLY
```

### Create and activate a virtual environment

**macOS / Linux**

``` bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**

``` powershell
python -m venv .venv
.venv\Scripts\activate
```

### Install dependencies

After creating a `requirements.txt` file from the verified project
environment:

``` bash
pip install -r requirements.txt
```

If the repository does not yet contain a requirements file, install the
packages required by the notebooks and record their versions before
publishing.

### Configure API credentials

If the notebooks retrieve data directly from the UN Comtrade API, keep
credentials in a local `.env` file and load them through environment
variables.

Example placeholder:

``` text
COMTRADE_API_KEY=your_api_key_here
```

**Never commit API keys, passwords, personal tokens, or other secrets to
GitHub.** Add `.env` to `.gitignore`.

### Run the notebooks

Open the project in Visual Studio Code or JupyterLab and run:

1.  `notebooks/00_Project_Setup.ipynb`
2.  `notebooks/02_Exploratory_Data_Analysis.ipynb`

Run notebook cells in order. Some analysis cells depend on variables and
processed outputs created earlier in the notebook.

## 9. Main Deliverables

-   Python notebooks for project setup and exploratory analysis.
-   Processed India historical trade datasets.
-   2025 global HS 8542 comparison datasets.
-   Supplier concentration and regional dependency outputs.
-   Product composition, product risk, priority, and disruption-exposure
    datasets.
-   Visualisations saved in the `figures/` directory.
-   **`THE_SILICON_MONOPOLY_MASTER_ANALYSIS.xlsx`**, a consolidated
    workbook with 18 worksheets.
-   Final written project report and portfolio presentation.

## 10. Limitations and Responsible Interpretation

-   Trade values do not directly measure domestic production capacity,
    consumption, inventory, technological capability, or company-level
    sourcing.
-   HS classifications and reporting practices can change over long
    periods; historical comparisons are indicative.
-   Re-exports and trade hubs can affect reported importer/exporter
    values.
-   "Other Asia, nes" is an unallocated statistical category and must
    not be treated as a specific country.
-   Supplier concentration measures indicate concentration, not the
    probability or duration of a disruption.
-   The disruption-exposure calculation is a static scenario. It does
    not model inventories, supplier spare capacity, contracts,
    logistics, qualification, substitution, or price changes.
-   The product priority score and dependency thresholds are
    project-defined and should be interpreted as exploratory
    decision-support tools.
-   The analysis focuses on HS 8541 and HS 8542; it does not
    comprehensively cover semiconductor equipment, upstream chemicals,
    wafers, gases, critical minerals, or services.

## 11. Data Source and References

Primary trade data source:

-   [United Nations Comtrade Database](https://comtradeplus.un.org/)
-   [UN Comtrade API documentation](https://comtradeapi.un.org/)

Technical documentation:

-   [Python](https://docs.python.org/)
-   [pandas](https://pandas.pydata.org/docs/)
-   [NumPy](https://numpy.org/doc/)
-   [Matplotlib](https://matplotlib.org/stable/)
-   [Seaborn](https://seaborn.pydata.org/)

Record the actual data retrieval date and any API query parameters in
the final repository before publication.

------------------------------------------------------------------------

## Author

**Project:** THE SILICON MONOPOLY\
**Focus:** Data Analytics \| International Trade \| Semiconductor
Supply-Chain Exposure

If you use or adapt this project, retain the data-source attribution and
the scope and limitations notes.
