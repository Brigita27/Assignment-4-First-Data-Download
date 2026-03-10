import json
import geopandas as gpd

fields = gpd.read_file('C:/Users/GPA/Assignment 2/data/Assignment-2/fields_with_crops.geojson')
print(f"Loaded {len(fields)} fields")

bounds = fields.total_bounds
center_lat = (bounds[1] + bounds[3]) / 2
center_lon = (bounds[0] + bounds[2]) / 2

geojson_data = json.loads(fields.to_json())

crop_colors = {
    'Corn': '#2E7D32',
    'Soybeans': '#F9A825',
    'Winter Wheat': '#E65100',
    'Alfalfa': '#7B1FA2',
    'Grass/Pasture': '#00897B',
    'Fallow/Idle': '#757575',
}

drainage_colors = {
    'Well drained': '#2E7D32',
    'Somewhat well drained': '#43A047',
    'Moderately well drained': '#FDD835',
    'Somewhat poorly drained': '#FB8C00',
    'Poorly drained': '#E53935',
    'Excessively drained': '#8D6E63',
    'Somewhat excessively drained': '#A1887F',
}

html = """<!DOCTYPE html>
<html>
<head>
    <title>My Fields - Crops & Soil</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css" />
    <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; }
        #container { display: flex; height: 100vh; }
        #sidebar { width: 320px; background: #ffffff; border-right: 1px solid #ddd; padding: 15px; overflow-y: auto; }
        #sidebar h1 { font-size: 1.2em; margin-bottom: 12px; color: #1B5E20; }
        .panel { margin: 12px 0; padding: 10px; background: #f8f9fa; border-radius: 8px; }
        .panel h3 { font-size: 0.8em; color: #333; margin-bottom: 8px; text-transform: uppercase; }
        .legend-item { display: flex; align-items: center; margin: 5px 0; font-size: 0.8em; }
        .legend-color { width: 16px; height: 16px; border-radius: 3px; margin-right: 6px; }
        #map { flex: 1; }
        select { width: 100%; padding: 6px; margin-bottom: 8px; }
        .field-info { padding: 3px 0; font-size: 0.85em; }
        .stats { font-size: 0.8em; color: #666; }
    </style>
</head>
<body>
    <div id="container">
        <div id="sidebar">
            <h1>My Fields</h1>
            <div class="panel">
                <h3>Display Mode</h3>
                <select id="display-mode" onchange="updateDisplay()">
                    <option value="crop">Color by Crop (2023)</option>
                    <option value="soil">Color by Soil Drainage</option>
                </select>
            </div>
            <div class="panel" id="crop-filter-panel">
                <h3>Filter by Crop (2023)</h3>
                <select id="crop-filter" onchange="filterByCrop(this.value)">
                    <option value="all">All Crops</option>
                    <option value="Corn">Corn</option>
                    <option value="Soybeans">Soybeans</option>
                    <option value="Winter Wheat">Winter Wheat</option>
                    <option value="Alfalfa">Alfalfa</option>
                    <option value="Grass/Pasture">Grass/Pasture</option>
                </select>
            </div>
            <div class="panel" id="legend-panel">
                <h3>Crops Legend</h3>
                <div class="legend-item"><div class="legend-color" style="background: #2E7D32;"></div><span>Corn</span></div>
                <div class="legend-item"><div class="legend-color" style="background: #F9A825;"></div><span>Soybeans</span></div>
                <div class="legend-item"><div class="legend-color" style="background: #E65100;"></div><span>Winter Wheat</span></div>
                <div class="legend-item"><div class="legend-color" style="background: #7B1FA2;"></div><span>Alfalfa</span></div>
                <div class="legend-item"><div class="legend-color" style="background: #00897B;"></div><span>Grass/Pasture</span></div>
            </div>
            <div class="panel">
                <h3>Statistics</h3>
                <div class="field-info"><b>Total Fields:</b> """ + str(len(fields)) + """</div>
                <div class="field-info"><b>Total Area:</b> """ + f"{fields['area_acres'].sum():,.0f}" + """ acres</div>
                <div class="field-info stats"><b>Avg Soil pH:</b> """ + f"{fields['soil_ph'].mean():.1f}" + """</div>
                <div class="field-info stats"><b>Avg OM:</b> """ + f"{fields['soil_om_pct'].mean():.1f}" + """%</div>
            </div>
        </div>
        <div id="map"></div>
    </div>
    <script>
        var map = L.map('map').setView([""" + str(center_lat) + ", " + str(center_lon) + """], 7);
        L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { attribution: '&copy; OpenStreetMap' }).addTo(map);
        var fieldData = """ + json.dumps(geojson_data) + """;
        var cropColors = """ + json.dumps(crop_colors) + """;
        var drainageColors = """ + json.dumps(drainage_colors) + """;
        var currentMode = 'crop';
        var fieldsLayer = L.geoJSON(fieldData, {
            style: function(feature) { return getStyle(feature); },
            onEachFeature: function(feature, layer) {
                var props = feature.properties;
                layer.bindPopup(
                    '<b>Field:</b> ' + props.field_id + '<br>' +
                    '<b>Area:</b> ' + props.area_acres.toFixed(1) + ' acres<br>' +
                    '<b>Region:</b> ' + props.region + '<br>' +
                    '<hr><b>Crop History:</b><br>' +
                    '2020: ' + (props.crop_name_2020 || 'N/A') + '<br>' +
                    '2021: ' + (props.crop_name_2021 || 'N/A') + '<br>' +
                    '2022: ' + (props.crop_name_2022 || 'N/A') + '<br>' +
                    '2023: ' + (props.crop_name_2023 || 'N/A') + '<br>' +
                    '<hr><b>Soil Properties:</b><br>' +
                    'Type: ' + (props.soil_name || 'N/A') + '<br>' +
                    'Drainage: ' + (props.drainage_class || 'N/A') + '<br>' +
                    'pH: ' + (props.soil_ph ? props.soil_ph.toFixed(1) : 'N/A') + '<br>' +
                    'OM: ' + (props.soil_om_pct ? props.soil_om_pct.toFixed(1) + '%' : 'N/A') + '<br>' +
                    'CEC: ' + (props.soil_cec ? props.soil_cec.toFixed(1) : 'N/A')
                );
            }
        }).addTo(map);
        map.fitBounds(fieldsLayer.getBounds());
        function getStyle(feature) {
            var color = currentMode === 'crop' 
                ? (cropColors[feature.properties.crop_name_2023] || '#757575')
                : (drainageColors[feature.properties.drainage_class] || '#757575');
            return { color: '#1B5E20', weight: 2, fillColor: color, fillOpacity: 0.6 };
        }
        function updateDisplay() {
            currentMode = document.getElementById('display-mode').value;
            var legendPanel = document.getElementById('legend-panel');
            if (currentMode === 'crop') {
                legendPanel.innerHTML = '<h3>Crops Legend</h3><div class="legend-item"><div class="legend-color" style="background: #2E7D32;"></div><span>Corn</span></div><div class="legend-item"><div class="legend-color" style="background: #F9A825;"></div><span>Soybeans</span></div><div class="legend-item"><div class="legend-color" style="background: #E65100;"></div><span>Winter Wheat</span></div><div class="legend-item"><div class="legend-color" style="background: #7B1FA2;"></div><span>Alfalfa</span></div><div class="legend-item"><div class="legend-color" style="background: #00897B;"></div><span>Grass/Pasture</span></div>';
                document.getElementById('crop-filter-panel').style.display = 'block';
            } else {
                legendPanel.innerHTML = '<h3>Soil Drainage</h3><div class="legend-item"><div class="legend-color" style="background: #2E7D32;"></div><span>Well drained</span></div><div class="legend-item"><div class="legend-color" style="background: #43A047;"></div><span>Somewhat well</span></div><div class="legend-item"><div class="legend-color" style="background: #FDD835;"></div><span>Moderately well</span></div><div class="legend-item"><div class="legend-color" style="background: #FB8C00;"></div><span>Somewhat poorly</span></div><div class="legend-item"><div class="legend-color" style="background: #E53935;"></div><span>Poorly drained</span></div><div class="legend-item"><div class="legend-color" style="background: #8D6E63;"></div><span>Excessively</span></div>';
                document.getElementById('crop-filter-panel').style.display = 'none';
            }
            fieldsLayer.setStyle(getStyle);
        }
        function filterByCrop(crop) {
            fieldsLayer.eachLayer(function(layer) {
                var fieldCrop = layer.feature.properties.crop_name_2023 || 'Unknown';
                if (crop === 'all' || fieldCrop === crop) {
                    layer.setStyle({opacity: 1, fillOpacity: 0.6});
                } else {
                    layer.setStyle({opacity: 0.1, fillOpacity: 0.1});
                }
            });
        }
    </script>
</body>
</html>"""

output_path = 'C:/Users/GPA/Assignment 2/data/Assignment-2/my_fields_map.html'
with open(output_path, 'w') as f:
    f.write(html)

print(f"Created: {output_path}")
