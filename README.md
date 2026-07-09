# 📊 Global FMCG Market Data Harmonization & Performance Hub

An automated end-to-end data analytics pipeline designed to ingest, clean, harmonize, and validate multi-regional market share data from external strategic partners (e.g., Nielsen, Kantar). This project streamlines Master Data Management (MDM) and delivers standardized reporting and ad-hoc analysis through an interactive Tableau Executive Dashboard per enterprise SLAs.

---

## 🔗 Live Executive Dashboard
👉 **[Click Here to View the Interactive Tableau Dashboard](https://public.tableau.com/app/profile/hazel.ratna/viz/Colgate_17836229234230/Dashboard1?publish=yes)**

*(Includes dynamic hierarchy filters for Global, Division, and Hub levels, automated MoM performance tracking, and SKU-level deep dives).*

---

## 🛠️ Tech Stack & Tools
* **Language:** Python 3.10+ (`pandas`, `numpy`, `openpyxl`)
* **Visualization & BI:** Tableau Public, Interactive Dashboarding
* **Data Management:** MS Excel (Advanced Formatting, Root-Cause Alerting, Pivot/Lookup logic)
* **Concepts:** Market Data Harmonization, Root Cause Analysis, Master Data Management (MDM), SLA Reporting

---

## 🏗️ System Architecture & Workflow

### 1. Data Harmonization Pipeline (`scripts/1_data_harmonization.py`)
* Ingests raw, disparate market datasets from multi-regional external partners with conflicting currencies, date formats, and naming conventions.
* Standardizes schemas, performs automated FX rate conversions to USD, and maps local vendor SKU codes against a centralized **Master Data Lookup Table**.
* Calculates monthly category market share at the Global, Division, and Hub levels.

### 2. Validation & Anomaly Detection Engine (`scripts/2_validation_engine.py`)
* Evaluates Month-over-Month (MoM) volume and revenue variance across all hubs.
* Automatically detects and flags reporting anomalies or discrepancies exceeding a **±15% threshold**.
* Generates a conditionally formatted Excel investigation report (`discrepancy_alert_report.xlsx`) and assigns preliminary root-cause hypotheses (e.g., supply chain stockouts, promotional spikes, or vendor data duplication).

### 3. Executive BI Dashboard (Tableau)
* Delivers centralized, standard business reporting with automated KPI summary cards.
* Enables interactive ad-hoc querying via dynamic dropdown filters (Division $\rightarrow$ Hub $\rightarrow$ Category).
* Streamlines first-level SLA reporting for business stakeholders and leadership.

---

## 🚀 How to Run the Pipeline Locally

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/global-fmcg-market-analytics.git](https://github.com/yourusername/global-fmcg-market-analytics.git)
   cd global-fmcg-market-analytics