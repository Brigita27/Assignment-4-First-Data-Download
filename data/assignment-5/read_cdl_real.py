import numpy as np
import matplotlib.pyplot as plt
import rasterio
from pathlib import Path

output_dir = Path('data/assignment-5')
cdl_path = output_dir / 'CDL_2020_27.tif'

print("="*60)
print("READING CDL 2020 (MINNESOTA) - SINGLE BAND")
print("="*60)

with rasterio.open(cdl_path) as src:
    print(f"Full raster shape: {src.shape}")
    print(f"CRS: {src.crs}")
    print(f"Resolution: {src.res}")
    print(f"Bounds: {src.bounds}")
    
    band = src.read(1, masked=True)
    band_data = band.compressed()
    
    print(f"\nRead successful! Shape: {band.shape}")
    print(f"Valid pixels: {len(band_data)}")

unique_values, counts = np.unique(band_data, return_counts=True)
print(f"\nUnique CDL values: {len(unique_values)}")

crop_code_map = {
    0: 'NoData', 1: 'Corn', 5: 'Soybeans', 24: 'Winter Wheat', 36: 'Alfalfa',
    61: 'Fallow', 81: 'Clouds', 82: 'Developed', 83: 'Forest', 87: 'Wetlands',
    88: 'Other', 111: 'Water', 141: 'Dev/Open', 152: 'Shrubland', 176: 'Pasture',
    190: 'Woody Wet', 195: 'Herb Wet'
}

print("\nCrop/Land Cover Distribution:")
for val, count in sorted(zip(unique_values, counts), key=lambda x: -x[1])[:15]:
    name = crop_code_map.get(val, f'Code_{val}')
    pct = count / len(band_data) * 100
    print(f"  {val:3d} ({name:12s}): {count:12d} pixels ({pct:5.2f}%)")

fig, ax = plt.subplots(figsize=(14, 10))
im = ax.imshow(band[:2000, :2000], cmap='tab20', interpolation='nearest', vmin=1, vmax=30)
cbar = plt.colorbar(im, ax=ax, shrink=0.8)
cbar.set_label('CDL Class Code')
ax.set_title('CDL 2020 Minnesota - Single Band Output (Crop Classification)\nRegion: Upper-left 2000x2000 pixels')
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
    61: (255, 255, 255), # Fallow - white
    82: (215, 48, 39),   # Developed - red
    83: (1, 68, 33),     # Forest - dark green
    87: (0, 100, 100),   # Wetlands - teal
    88: (168, 168, 168), # Other - light gray
    111: (0, 100, 200),  # Open Water - blue
    141: (225, 125, 125), # Developed/Open - pink
    152: (191, 191, 191),# Shrubland - silver
    176: (106, 168, 79), # Grass/Pasture - green
    190: (0, 80, 80),    # Woody Wetlands - dark teal
    195: (100, 150, 150),# Herbaceous Wetlands - light teal
}

subset = band[:2000, :2000].copy()
rgb_image = np.zeros((subset.shape[0], subset.shape[1], 3), dtype=np.uint8)
for code, color in rgb_colors.items():
    mask = subset == code
    rgb_image[mask] = color

rgb_image[subset.mask] = [0, 0, 0]
unknown_mask = ~np.isin(subset, list(rgb_colors.keys()))
rgb_image[unknown_mask] = [50, 50, 50]

fig2, ax2 = plt.subplots(figsize=(14, 10))
ax2.imshow(rgb_image)
ax2.set_title('CDL 2020 Minnesota - RGB Visualization\n(Crop/Land Cover in False Color)')
ax2.set_xlabel('Column (pixels)')
ax2.set_ylabel('Row (pixels)')

from matplotlib.patches import Patch
legend_elements = []
for code, color in [(1, (252, 227, 3)), (5, (54, 102, 194)), (24, (230, 190, 190)), 
                     (36, (153, 153, 153)), (82, (215, 48, 39)), (83, (1, 68, 33)),
                     (111, (0, 100, 200)), (176, (106, 168, 79))]:
    name = crop_code_map.get(code, f'Code_{code}')
    legend_elements.append(Patch(facecolor=(color[0]/255, color[1]/255, color[2]/255), edgecolor='black', label=name))

ax2.legend(handles=legend_elements, loc='upper right', fontsize=9, ncol=2)
plt.tight_layout()
rgb_output = output_dir / 'cdl_rgb_visualization.png'
plt.savefig(rgb_output, dpi=150, bbox_inches='tight')
plt.close()
print(f"[OK] Saved RGB visualization: {rgb_output}")

print("\n" + "="*60)
print("DATA READ COMPLETE - SINGLE BAND OUTPUT GENERATED")
print("="*60)
print(f"\nOutput: {output_dir}")
for f in sorted(output_dir.iterdir()):
    if f.suffix in ['.png', '.tif']:
        print(f"  {f.name} ({f.stat().st_size:,} bytes)")
