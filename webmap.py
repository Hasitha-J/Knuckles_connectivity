# build_map.py
import json, geopandas as gpd

LAYERS = [  # (name, parquet, colour, kind)
    ("Rivers",       "data/rivers.parquet",       "#1f77b4", "line"),
    ("Canals",       "data/canals.parquet",       "#2ca02c", "line"),
    ("Major tanks",  "data/major_tanks.parquet",  "#9467bd", "poly"),
    ("Minor tanks",  "data/minor_tanks.parquet",  "#17becf", "poly"),
]

data = []
for name, path, color, kind in LAYERS:
    gdf = gpd.read_parquet(path)
    gdf["geometry"] = gdf.geometry.simplify(0.00003)   # ~3 m, keeps the file small
    data.append({"name": name, "color": color, "kind": kind,
                 "fc": json.loads(gdf.to_json())})

html = open("template.html", encoding="utf-8").read()
open("map.html", "w", encoding="utf-8").write(
    html.replace("__DATA__", json.dumps(data)))
print("Saved map.html")