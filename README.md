# GRD-03: Automated Grid Frequency Volatility Analytics Pipeline

## Project Overview
This repository contains an automated, Object-Oriented Python data pipeline designed to ingest, clean, and statistically analyze grid frequency telemetry. The primary objective is to implement an **Extreme Event Extraction** algorithm that dynamically isolates frequency excursions outside the nominal baseline ($60.0 \pm 0.05$ Hz) to model power grid instability.

### Author Details
* **Student Name:** Emmanuel B. Morris
* **Student ID:** TUPM-25-4170
* **Institution:** Department of Computer Science, Technological University of the Philippines, Manila

---

## Directory Structure
```text
Grid_Frequency_Logs/
│
├── .venv/                  # Python virtual environment
├── data/                   # Directory containing raw and processed datasets
│   ├── smart_grid_monitoring.csv  # Raw sensor telemetry input
│   └── dataset_cleaned.csv        # Processed outputs from data cleaning module
│
├── outputs/                # Generated analytical figures and HTML items
│   ├── static_histogram.png
│   ├── static_boxplot.png
│   ├── static_scatter.png
│   ├── animation_volatility.html
│   └── animation_distribution.html
│
├── main.py                 # Principal executable pipeline script
├── README.md               # System documentation and execution guide
└── requirements.txt        # Automated library dependency manifest