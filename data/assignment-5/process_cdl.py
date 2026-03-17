import numpy as np
import matplotlib.pyplot as plt
import rasterio
from pathlib import Path

output_dir = Path('data/assignment-5')
cdl_path = output_dir / 'cdl_sample.tif'

print("="*60)
print("READING CDL RASTER - SINGLE BAND OUTPUT")
print("="*60)

with rasterio.open(cdl_path) as src:
    band = src.read(1)
    profile = src.profile
    
    print(f"Shape: {band.shape}")
    print(f"CRS: {src.crs}")
    print(f"Transform: {src.transform}")
    print(f"Data type: {band.dtype}")
    print(f"No-data: {src.nodata}")

unique_values, counts = np.unique(band, return_counts=True)
print(f"\nUnique CDL values: {len(unique_values)}")

crop_code_map = {
    0: 'NoData', 1: 'Corn', 5: 'Soybeans', 24: 'Winter Wheat', 36: 'Alfalfa',
    82: 'Developed', 83: 'Forest', 88: 'Other', 111: 'Water'
}

print("\nCrop/Land Cover Distribution:")
for val, count in sorted(zip(unique_values, counts), key=lambda x: -x[1]):
    name = crop_code_map.get(val, f'Code_{val}')
    pct = count / band.size * 100
    print(f"  {val:3d} ({name:12s}): {count:8d} pixels ({pct:5.2f}%)")

fig, ax = plt.subplots(figsize=(12, 8))
im = ax.imshow(band, cmap='tab20', interpolation='nearest', vmin=1, vmax=20)
cbar = plt.colorbar(im, ax=ax, shrink=0.8)
cbar.set_label('CDL Class Code')
cbar.set_ticks([1, 5, 24, 36, 82, 83, 88, 111])
cbar.set_ticklabels(['Corn', 'Soybeans', 'Wheat', 'Alfalfa', 'Dev', 'Forest', 'Other', 'Water'])
ax.set_title('CDL Single Band Output\n(Crop/Land Cover Classification Codes)')
ax.set_xlabel('Column (pixels)')
ax.set_ylabel('Row (pixels)')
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

rgb_image = np.zeros((band.shape[0], band.shape[1], 3), dtype=np.uint8)
for code, color in rgb_colors.items():
    mask = band == code
    rgb_image[mask] = color
rgb_image[band == 0] = [0, 0, 0]

fig2, ax2 = plt.subplots(figsize=(12, 8))
ax2.imshow(rgb_image)
ax2.set_title('CDL RGB Visualization\n(Crop/Land Cover in Color)')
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

print("\n" + "="*60)
print("DATA READ COMPLETE")
print("="*60)
print(f"\nOutput: {output_dir}")
for f in sorted(output_dir.iterdir()):
    if f.suffix in ['.png', '.tif']:
        print(f"  {f.name} ({f.stat().st_size:,} bytes)")
