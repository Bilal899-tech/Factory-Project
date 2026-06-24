"""
Step 3: Build Dashboard — Inject data into HTML
Run: python build_dashboard.py
Input: sensor_analysis.json + dashboard_template.html
Output: dashboard.html (final, ready to open)
"""

import json

print("Building dashboard...")

# Load JSON data
with open('sensor_analysis.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Load HTML template
with open('dashboard_template.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Inject data
data_json = json.dumps(data, default=str)
html = html.replace('/*DATA_JSON*/null', data_json)

# Save final dashboard
with open('dashboard.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Done! Open dashboard.html in browser")
