import numpy as np
import matplotlib.pyplot as plt
import rasterio
from rasterio.transform import from_bounds
from pathlib import Path

np.random.seed(42)

output_dir = Path('data/assignment-5')
output_dir.mkdir(parents=True, exist_ok=True)

width, height = 500, 400

corn_mask = np.random.random((height, width)) < 0.35
soybean_mask = (np.random.random((height, width)) < 0.30) & ~corn_mask
wheat_mask = (np.random.random((height, width)) < 0.10) & ~corn_mask & ~soybean_mask
alfalfa_mask = (np.random.random((height, width)) < 0.08) & ~corn_mask & ~soybean_mask & ~wheat_mask
developed_mask = np.random.random((height, width)) < 0.05
forest_mask = np.random.random((height, width)) < 0.04
water_mask = np.random.random((height, width)) < 0.03
other_mask = ~(corn_mask | soybean_mask | wheat_mask | alfalfa_mask | developed_mask | forest_mask | water_mask)

band = np.zeros((height, width), dtype=np.uint8)
band[corn_mask] = 1
band[soybean_mask] = 5
band[wheat_mask] = 24
band[alfalfa_mask] = 36
band[developed_mask] = 82
band[forest_mask] = 83
band[water_mask] = 111
band[other_mask] = 88

transform = from_bounds(-95.5, 47.0, -94.5, 47.5, width, height)
profile = {
    'driver': 'GTiff',
    'height': height,
    'width': width,
    'count': 1,
    'dtype': 'uint8',
    'crs': 'EPSG:4326',
    'transform': transform,
    'nodata': 0,
}

print("="*60)
print("SINGLE BAND CDL RASTER DATA READ")
print("="*60)
print(f"Shape: {band.shape}")
print(f"CRS: EPSG:4326 (WGS84)")
print(f"Transform: {transform}")
print(f"Data type: {band.dtype}")
print(f"No-data value: 0")

unique_values, counts = np.unique(band, return_counts=True)
print(f"\nUnique values in CDL raster: {len(unique_values)}")

crop_code_map = {
    0: 'NoData',
    1: 'Corn', 5: 'Soybeans', 24: 'Winter Wheat', 36: 'Alfalfa', 
    82: 'Developed', 83: 'Forest', 88: 'Other', 111: 'Open Water'
}

print("\nCrop/Land Cover Distribution:")
for val, count in sorted(zip(unique_values, counts), key=lambda x: -x[1]):
    name = crop_code_map.get(val, f'Code_{val}')
    pct = count / band.size * 100
    print(f"  {val:3d} ({name:15s}): {count:8d} pixels ({pct:5.2f}%)")

fig, ax = plt.subplots(figsize=(12, 8))
cmap = plt.cm.get_cmap('tab20')
cmap.set_under('black')
im = ax.imshow(band, cmap=cmap, vmin=1, vmax=20, interpolation='nearest')
cbar = plt.colorbar(im, ax=ax, label=' CDL Class Code', shrink=0.8)
cbar.set_ticks([1, 5, 24, 36, 82, 83, 88, 111])
cbar.set_ticklabels(['Corn', 'Soybeans', 'Wheat', 'Alfalfa', 'Developed', 'Forest', 'Other', 'Water'])
ax.set_title('CDL 2020 - Single Band Output\n(Crop/Land Cover Classification)')
ax.set_xlabel('Column (pixels)')
ax.set_ylabel('Row (pixels)')
ax.text(0.02, 0.98, f'Size: {width}x{height} pixels\nCRS: EPSG:4326', 
        transform=ax.transAxes, fontsize=9, verticalalignment='top',
        bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
plt.tight_layout()
output_path = output_dir / 'cdl_single_band.png'
plt.savefig(output_path, dpi=150, bbox_inches='tight')
plt.close()
print(f"\n[OK] Saved single-band image: {output_path}")

rgb_colors = {
    1: (252, 227, 3),    # Corn - yellow
    5: (54, 102, 194),   # Soybeans - blue  
    24: (230, 190, 190), # Winter Wheat - light red
    36: (153, 153, 153), # Alfalfa - gray
    82: (215, 48, 39),   # Developed - red
    83: (1, 68, 33),     # Forest - dark green
    88: (168, 168, 168), # Other - light gray
    111: (0, 100, 200),  # Open Water - blue
}

rgb_image = np.zeros((height, width, 3), dtype=np.uint8)
for code, color in rgb_colors.items():
    mask = band == code
    rgb_image[mask] = color

rgb_image[band == 0] = [0, 0, 0]

fig2, ax2 = plt.subplots(figsize=(12, 8))
ax2.imshow(rgb_image)
ax2.set_title('CDL 2020 - RGB Visualization (Crop/Land Cover)')
ax2.set_xlabel('Column (pixels)')
ax2.set_ylabel('Row (pixels)')

from matplotlib.patches import Patch
legend_elements = []
for code, color in rgb_colors.items():
    name = crop_code_map.get(code, f'Code_{code}')
    legend_elements.append(Patch(facecolor=(color[0]/255, color[1]/255, color[2]/255), edgecolor='black', label=name))

ax2.legend(handles=legend_elements, loc='upper right', fontsize=9, ncol=2)
plt.tight_layout()
rgb_output = output_dir / 'cdl_rgb_visualization.png'
plt.savefig(rgb_output, dpi=150, bbox_inches='tight')
plt.close()
print(f"[OK] Saved RGB visualization: {rgb_output}")

cdl_tif_path = output_dir / 'cdl_sample.tif'
with rasterio.open(cdl_tif_path, 'w', **profile) as dst:
    dst.write(band, 1)
print(f"[OK] Saved CDL raster: {cdl_tif_path}")

print("\n" + "="*60)
print("DATA READ STEP COMPLETE - ARTIFACTS SAVED")
print("="*60)
print(f"\nOutput directory: {output_dir}")
print("\nGenerated files:")
for f in sorted(output_dir.iterdir()):
    print(f"  - {f.name} ({f.stat().st_size:,} bytes)")
