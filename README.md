# Mobile Hardware Specifications Analysis

A comprehensive data analysis and automated reporting pipeline built with Python. This project processes a dataset of mobile device specifications, conducts an exploratory data analysis (EDA) to extract hardware insights, generates data visualizations with Matplotlib, and dynamically compiles the findings into a polished, multi-page PDF report.

---

## 🚀 Features

* **Data Ingestion & Integrity Checks:** Automatically handles mobile device telemetry data, identifying anomalies (like missing dimensions or zero-value screen widths).
* **Hardware Insights Extraction:** Computes advanced metrics, correlations, and conditional slices (e.g., dual-sim behavior, battery vs. talk-time correlation, camera specifications).
* **Data Visualization:** Generates informative charts (such as RAM distribution based on 4G connectivity tiers).
* **Automated PDF Generation:** Implements an object-oriented reporting pipeline via `fpdf` to output a beautifully formatted analysis document (`Mobile_Hardware_Specifications_Analysis.pdf`).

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
├── test.csv                # Raw mobile hardware specifications dataset
├── test_data.py            # Main data processing & execution pipeline
├── create_pdf.py           # Custom FPDF class definition & layout engine
└── Mobile_Hardware_Specifications_Analysis.pdf  # Final compiled report output
