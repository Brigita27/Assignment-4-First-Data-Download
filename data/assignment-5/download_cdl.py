import requests
from pathlib import Path

output_dir = Path('data/assignment-5')
output_dir.mkdir(parents=True, exist_ok=True)

year = 2020
state_fips = '27'

cdl_url = f'https://nassgeodata.gmu.edu/nass_data_cache/byfips/CDL_{year}_{state_fips}.tif'
cdl_path = output_dir / f'CDL_{year}_{state_fips}.tif'

print(f"Downloading CDL {year} for Minnesota (state {state_fips})...")
print(f"URL: {cdl_url}")

resp = requests.get(cdl_url, stream=True)
resp.raise_for_status()

total_size = int(resp.headers.get('content-length', 0))
print(f"File size: {total_size / (1024*1024):.1f} MB")

downloaded = 0
with open(cdl_path, 'wb') as f:
    for chunk in resp.iter_content(chunk_size=8192):
        f.write(chunk)
        downloaded += len(chunk)
        if total_size > 0:
            pct = downloaded / total_size * 100
            if downloaded % (1024*1024) < 8192:
                print(f"  Progress: {pct:.1f}%")

print(f"Saved to: {cdl_path}")
print(f"File size: {cdl_path.stat().st_size / (1024*1024):.1f} MB")
