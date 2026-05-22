# Mobile Hardware Specifications Analysis

A comprehensive data analysis and automated reporting pipeline built with Python. This project processes a dataset of mobile device specifications, conducts an exploratory data analysis (EDA) to extract hardware insights, generates data visualizations with Matplotlib, and dynamically compiles the findings into a polished, multi-page PDF report.

---

## 🚀 Features

* **Data Ingestion & Integrity Checks:** Automatically handles mobile device telemetry data, identifying anomalies (like missing dimensions or zero-value screen widths).
* **Hardware Insights Extraction:** Computes advanced metrics, correlations, and conditional slices (e.g., dual-sim behavior, battery vs. talk-time correlation, camera specifications).
* **Data Visualization:** Generates informative charts (such as RAM distribution based on 4G connectivity tiers).
* **Automated PDF Generation:** Implements an object-oriented reporting pipeline via `fpdf` to output a beautifully formatted analysis document (`Mobile_Hardware_Specifications_Analysis.pdf`).

---

## 🧼 Data Cleaning & Feature Engineering

To guarantee the accuracy of statistical insights and downstream metrics, the data engine executes a specialized data cleaning and transformation routine:

* **Anomaly Rectification:** Scans physical screen widths (`sc_w`) to detect structural tracking errors where values are erroneously registered as `0 cm`. These invalid entry points are dynamically masked and converted to `NaN` elements to prevent calculations like the average screen area from being mathematically skewed.
* **Feature Enrichment:** Builds five derivative technical indicators and appends them to a generated output file named `cleaned_mobile_data.csv`:
  * **Pixel Density Proxy:** Resolves display clarity by taking the ratio of total pixel matrices against physical screen real estate boundaries.
  * **Power-to-Talk Ratio:** Captures device battery efficiency relative to active call runtime.
  * **Battery-to-Weight Efficiency:** Quantifies standard energy capacity limits packaged against overall device physical layout mass.
  * **Power Score:** Synthesizes battery metrics, processing core capabilities, and portability weights into a structured benchmark profile.
  * **Total Camera Megapixels:** Aggregates primary and frontal focal captures to map comprehensive device optics strength.

---

## 📊 Sample Insights Delivered

* **Connectivity Slices:** Identified exact device counts supporting concurrent 4G and Wi-Fi configurations.
* **Architecture Metrics:** Analyzed CPU distribution focusing on octa-core (8-core) performance tiers.
* **Hardware Anomalies:** Successfully flagged and reported data entry issues where device screen widths were registered as 0 cm.

---

## 🛠️ Tech Stack & Libraries

* **Language:** Python 3.x
* **Data Manipulation:** `pandas`, `numpy`
* **Data Visualization:** `matplotlib`
* **PDF Generation:** `fpdf2`

---

## 📁 File Structure

```text
├── test.csv                      # Raw mobile hardware specifications dataset
├── test_data.py                  # Main data processing & execution pipeline
├── create_pdf.py                 # Custom PDF layout engine class
├── cleaned_mobile_data.csv       # Cleaned output dataset with engineered features
└── Mobile_Hardware_Specifications_Analysis.pdf  # Final compiled report output

