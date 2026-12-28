# THE SILICON MONOPOLY

### Global Semiconductor Trade & India's Import Dependency

**A Python-based data analytics project exploring global semiconductor trade, India's import dependency, supplier concentration, and semiconductor supply-chain exposure.**

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Analysis-Pandas-150458?logo=pandas)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/Analysis-NumPy-013243?logo=numpy)](https://numpy.org/)
[![Jupyter](https://img.shields.io/badge/Notebook-Jupyter-F37626?logo=jupyter)](https://jupyter.org/)
[![Data](https://img.shields.io/badge/Data-UN%20Comtrade-green)](https://comtradeplus.un.org/)

---

## Project at a Glance

| Attribute | Details |
|---|---|
| Project | THE SILICON MONOPOLY |
| Domain | Data Analytics & International Trade |
| Primary Focus | India's Semiconductor Import Dependency |
| Historical Analysis | 2010–2025 |
| Global Comparison | 2025, HS 8542 |
| Product-Level Analysis | India HS 8542 subheadings |
| Programming Language | Python |
| Data Source | UN Comtrade |
| Core Tools | Pandas, NumPy, Matplotlib, Seaborn |
| Deliverables | Jupyter Notebooks, Excel Analysis, Report, Visualizations |

## 📊 Featured Visualizations

The project includes global trade benchmarking, supplier concentration analysis, Indian import dependency, and product-level risk assessment.

### 1. Global Semiconductor Trade

**Global Semiconductor Trade Balance**

![Global Semiconductor Trade Balance](figures/global_semiconductor_trade_balance.png)

**Global Exporter Concentration — 2025**

![Global Exporter Concentration](figures/global_export_concentration_curve_2025.png)

### 2. India's Semiconductor Dependency

**India's Global Supplier Dependency**

![India Global Supplier Dependency](figures/india_global_supplier_dependency.png)

**India's Semiconductor Trade Trend**

![India Semiconductor Trade Trend](figures/india_semiconductor_trade_trend.png)

### 3. Product-Level Risk Analysis

**India's HS 8542 Product Composition — 2025**

![India HS 8542 Product Composition](figures/india_hs8542_product_composition_2025.png)

**India's Semiconductor Disruption Exposure**

![India Disruption Exposure](figures/india_disruption_exposure_scenarios_2025.png)

---

## 1. Project Overview

Semiconductors are critical inputs across electronics, computing, telecommunications, automotive systems, and industrial technologies.

Their supply chains span multiple economies, making import dependence and supplier concentration important areas of analysis.

**THE SILICON MONOPOLY** investigates:

- How India's semiconductor imports and exports have changed over time.
- How semiconductor devices (HS 8541) differ from electronic integrated circuits (HS 8542).
- How concentrated India's semiconductor suppliers are.
- Where India stands in the global HS 8542 trade landscape.
- Which integrated-circuit product groups combine high import value with concentrated supplier exposure.

The project transforms international trade records into analytical datasets, visualizations, risk indicators, and a consolidated Excel workbook.

## 2. Research Questions

1. How quickly has India's semiconductor-related import bill grown?
2. How does India's HS 8542 trade position compare with other economies?
3. How concentrated are India's supplier relationships?
4. Which HS 8542 product groups have the highest supplier concentration?
5. Which product groups deserve attention when financial importance and supplier concentration are considered together?

## 3. Analytical Scope

The project uses distinct analytical scopes for different research questions. These scopes should not be mixed when interpreting or comparing totals.

| Analysis | Product Coverage | Period | Purpose |
|---|---|---|---|
| India Historical | HS 8541 + HS 8542 | 2010–2025 | Long-term trade trends |
| Global Trade | HS 8542 | 2025 | Economy rankings and trade balances |
| India Supplier Analysis | HS 8542 | 2025 | Supplier shares and concentration |
| India Product Analysis | HS 8542 subheadings | 2025 | Product composition and supplier risk |

### HS Classification

- **HS 8541:** Semiconductor devices.
- **HS 8542:** Electronic integrated circuits.

**Important scope distinction:** The global benchmark is deliberately limited to HS 8542. India's combined HS 8541 + HS 8542 total is broader and must not be compared directly with the HS 8542-only global total.

## 4. Key Findings

The following findings are based on the project's analytical datasets.

### India's Historical Semiconductor Trade

- India's combined HS 8541 and HS 8542 imports reached approximately **US$34.72 billion in 2025**.
- Combined imports increased from approximately **US$22.08 billion in 2022** to **US$34.72 billion in 2025**.
- The 2022–2025 compound annual growth rate (CAGR) was approximately **16.29%**.
- HS 8542 represented approximately **82.42%** of combined 2025 imports.
- HS 8542 contributed approximately **98.84%** of the increase between 2022 and 2025.

### Global HS 8542 Benchmark

- India ranked **9th among 115 economies** by HS 8542 imports in the 2025 comparison dataset.
- India's HS 8542 imports were approximately **US$28.616 billion**.
- Recorded exports were approximately **US$0.242 billion**.
- Export coverage was approximately **0.85%** of imports.
- The resulting reported trade deficit was approximately **US$28.37 billion**.

### Supplier Concentration

- The five largest supplier categories represented approximately **91.15%** of India's HS 8542 imports in 2025.
- China represented approximately **40.92%**.
- The category **Other Asia, nes** represented approximately **28.12%**.

**Data interpretation note:** "Other Asia, nes" is a residual statistical reporting category, not a named country. It should not be assigned to a specific economy without additional evidence.

### Product-Level Findings

| HS Code | Product Group | Imports (US$B) | Share |
|---|---|---:|---:|
| 854231 | Processors and controllers | 16.576 | 57.92% |
| 854232 | Memory ICs | 6.026 | 21.06% |
| 854239 | Other integrated circuits | 5.363 | 18.74% |
| 854233 | Amplifiers | 0.588 | 2.06% |
| 854290 | Parts of electronic integrated circuits | 0.064 | 0.22% |

Key observations:

- **Processors and controllers** were the largest category by import value.
- **Amplifiers** had the highest measured