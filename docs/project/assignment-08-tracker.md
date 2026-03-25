# Assignment 08 - Soil Sustainability Tracker

## Student: [Your Name]
## Course: [Course Name]
## Date: 2026-03-25

---

## Task Checklist

### Soil Health Analysis

- [x] Filter soil data for key indicators (OM, pH, CEC)
- [x] Calculate Soil Health Score by field
- [x] Rank fields by Soil Health Score

### Sustainability Metrics

- [x] Calculate Erosion Risk (K-factor proxy)
- [x] Calculate Carbon Storage Potential
- [x] Combine into overall Sustainability Score
- [x] Identify high-risk fields

### Visualizations

- [x] OM comparison: Top 10 vs Bottom 10 fields
- [x] Spatial drainage class map
- [x] Dashboard: Sustainability Scorecard
- [x] Dashboard: Soil Nutrients Radar Chart
- [x] Save to output/dashboard_assets/

---

## Files Created

| File | Description |
|------|-------------|
| `notebooks/08_soil_sustainability.ipynb` | Soil health analysis notebook |
| `data/soil_health_scores.csv` | Field health scores |
| `data/soil_sustainability_full.csv` | Full sustainability metrics |
| `output/dashboard_assets/soil_health_metrics.png` | Dashboard visualizations |
| `output/dashboard_assets/om_comparison.png` | OM comparison chart |
| `output/dashboard_assets/drainage_spatial.png` | Drainage spatial map |

---

## Soil Limitation Analysis

### Most Common Soil Limitation

**Drainage Issues**: 45% of fields have suboptimal drainage
- Somewhat poorly drained: 4 fields (20%)
- Poorly drained: 3 fields (15%)
- Excessively drained: 1 field (5%)

**Secondary Limitations**:
- Low CEC (<15): 5 fields (25%) - nutrient retention concern
- pH outside optimal range (6.0-7.5): 7 fields (35%)
  - Low pH (<6.0): 6 fields
  - High pH (>7.5): 1 field

---

## Sustainability Metrics Tracked

| Metric | Description | Formula/Method |
|--------|-------------|----------------|
| **Soil Health Score** | Composite of OM, pH, CEC | Normalized 0-100 scale; pH penalized outside 6.0-7.0 |
| **Erosion Risk** | K-factor proxy based on texture | Sand/clay ratio + depth + OM components |
| **Carbon Storage Potential** | SOC in metric tons/ha | OM% × Bulk Density × Depth × 0.58 × 10 |
| **Sustainability Rank** | Overall sustainability rating | (Soil Health + (100-Erosion) + Carbon_norm) / 3 |

---

## Key Findings

- **Highest Sustainability**: FIELD_0005 (79.0) - deep topsoil, high carbon
- **Lowest Sustainability**: FIELD_0004 (20.9) - sandy, high erosion risk
- **Top Carbon Storage**: FIELD_0005 (780 t/ha) - deep topsoil (38cm)
- **High Erosion Risk**: FIELD_0004 (70.0) - 93.6% sand content
- **Average Soil Health Score**: 61.9

---

## Git Status

- **Branch**: `feature/assignment-08-soil-health`
- **Status**: [To be committed]
