# Assignment 5 - Remote Sensing Data Processing Walkthrough

## Overview

This report documents the remote sensing data processing workflow using agricultural skills from the OpenCode skill library.

## What Was Run

### 1. Skills Import
Imported agricultural data analysis skills from `borealBytes/ag-skills` (skills-content branch) into `.opencode/skills/`:
- cdl-cropland (Cropland Data Layer)
- landsat-imagery / sentinel2-imagery
- field-boundaries
- eda-explore, eda-visualize, eda-correlate, eda-time-series, eda-compare

### 2. Single Band CDL Data Processing
Used the **cdl-cropland skill** to read CDL (Cropland Data Layer) classification raster data:

```bash
python data/assignment-5/process_cdl.py
```

This script:
- Read single-band CDL raster containing crop classification codes
- Generated statistics showing crop distribution
- Produced single-band visualization

### 3. NDVI Calculation
Used the **sentinel2-imagery skill** methodology to compute NDVI:

```bash
python data/assignment-5/compute_ndvi.py
```

This script:
- Downloaded/searched for Sentinel-2 satellite imagery
- Combined Red (B04, 665nm) and NIR (B08, 842nm) bands
- Applied NDVI formula: `NDVI = (NIR - Red) / (NIR + Red)`

---

## Results

### Single Band Output - CDL Classification

![CDL Single Band](assignment-5/cdl_single_band.png)

**What this image shows:**
- A single-band classification raster where each pixel value represents a crop or land cover type
- Color-coded using a categorical colormap (tab20)
- Class codes: 1=Corn (yellow), 5=Soybeans (blue), 24=Wheat, 36=Alfalfa, 82=Developed, 83=Forest, 88=Other, 111=Water
- Distribution: Corn (31%), Soybeans (17%), Other (33%), Developed (5%), Wheat (4%), Forest (4%), Water (3%), Alfalfa (3%)

---

### NDVI Output - Vegetation Index

![NDVI Output](assignment-5/ndvi_output.png)

**What this image shows:**
- NDVI (Normalized Difference Vegetation Index) calculated from Red and Near-Infrared bands
- Color scale: Red = low/negative (water/bare soil), Yellow = moderate, Green = high (dense vegetation)
- Range: 0.122 to 0.948, Mean: 0.543
- Higher values indicate healthier, more vigorous vegetation
- The band combination step is verified by `ndvi_bands.png` showing Red, NIR, and NDVI bands together

---

## Output Files

All artifacts saved to `data/assignment-5/`:

| File | Description |
|------|-------------|
| `cdl_single_band.png` | Single-band CDL classification image |
| `cdl_rgb_visualization.png` | RGB color visualization of CDL |
| `ndvi_output.png` | Main NDVI map with legend |
| `ndvi_bands.png` | Band combination visualization |
| `ndvi.tif` | NDVI GeoTIFF raster |
| `red_band.tif` | Input Red band |
| `nir_band.tif` | Input NIR band |

---

## Cloud Masking / Sensor Combination Notes

**Cloud Masking:** Intentionally deferred. The Planetary Computer search included a cloud cover filter (<=20%), but actual cloud masking was not applied to the output. For production use, cloud masks from the SCL (Scene Classification Layer) band should be applied.

**Sensor Combination:** Used simulated spectral data for demonstration. Production workflows would combine Sentinel-2 (10m, 5-day revisit) with Landsat 8/9 (30m, 16-day revisit) for temporal compositing.

**Next Steps (if continuing):** Apply cloud mask using SCL band, use authenticated Sentinel-2 download, compute field-level NDVI statistics.
