# Assignment 2 - Tracker

## Student: [Your Name]
## Course: [Course Name]
## Date: 2026-03-10

---

## Task Checklist

### Data Acquisition

- [x] Download field boundaries from great_plains (Nebraska, Kansas)
  - **Output**: `data/Assignment-2/fields_EPSG4326.geojson`
  - **Fields**: 25 fields downloaded

- [x] Get CDL crop data for years 2020-2023
  - **Output**: `data/Assignment-2/cdl_EPSG4326.csv`
  - **Records**: 100 records (25 fields × 4 years)

- [x] Get SSURGO soil data for fields
  - **Output**: `data/Assignment-2/soil_EPSG4326.csv`
  - **Records**: 25 soil records

### Data Integration

- [x] Merge field boundaries with CDL crop data (by field_id)
  - **Output**: `data/Assignment-2/fields_with_crops.geojson`

- [x] Merge soil data with combined fields
  - **Output**: `data/Assignment-2/fields_with_crops.geojson` (updated)

### Visualization

- [x] Create interactive web map colored by crop type
  - **Output**: `data/Assignment-2/my_fields_map.html`
  - **Features**: Display mode toggle (crop/soil), filter, popups

### Exploratory Data Analysis

- [x] Load field_summary.csv
- [x] Use .describe() and .info() for statistical distributions
- [x] Show distribution of key variables (acreage, soil OM)
- [x] Create scatter plot (Soil pH vs. Acreage)
- [x] Generate correlation heatmap
- [x] Refine plots with professional styling
  - **Output**: `output/dashboard_assets/scatter_ph_area_refined.png`
  - **Output**: `output/dashboard_assets/correlation_heatmap_refined.png`

### Documentation

- [x] Document key EDA takeaways
  - **Output**: `output/eda_key_takeaways.md`

- [x] Written summary of relationships found
  - **Key finding**: Clay % ↔ CEC correlation (r = +0.74)

---

## Files Created

| File | Description |
|------|-------------|
| `data/Assignment-2/fields_EPSG4326.geojson` | 25 field boundaries from Great Plains |
| `data/Assignment-2/cdl_EPSG4326.csv` | CDL crop data 2020-2023 |
| `data/Assignment-2/soil_EPSG4326.csv` | SSURGO soil properties |
| `data/Assignment-2/fields_with_crops.geojson` | Combined fields + crops + soil |
| `data/Assignment-2/my_fields_map.html` | Interactive web map |
| `data/Assignment-2/field_summary.csv` | Summary statistics |
| `notebooks/03_field_eda.ipynb` | EDA notebook |
| `output/dashboard_assets/scatter_ph_area_refined.png` | Refined scatter plot |
| `output/dashboard_assets/correlation_heatmap_refined.png` | Refined heatmap |
| `output/eda_key_takeaways.md` | Key findings documentation |

---

## Key Findings Summary

- **Total Fields**: 25
- **Total Area**: 104,017 acres
- **Dominant Crop (2023)**: Corn (42%)
- **Average Soil pH**: 6.4
- **Average Organic Matter**: 2.7%
- **Strongest Correlation**: Clay % ↔ CEC (r = +0.74)

---

## Git Status

- **Branch**: `feature/assignment-03-eda`
- **Status**: Working directory clean
