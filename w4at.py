import duckdb
import polars as pl
import time
import os
import sys
import pyarrow

# Table setup fusing duckdb and polars
data  = "2022_rplace.parquet"
# Make the color df and add as a table to duckdb
colors = {
    "#6D001A": "Burgundy",    "#BE0039": "Red",          "#FF4500": "Orange",      "#FFA800": "Yellow-Orange",
    "#FFD635": "Yellow",      "#FFF8B8": "Pale Yellow",  "#00A368": "Green",       "#00CC78": "Light Green",
    "#7EED56": "Lime Green",  "#00756F": "Dark Teal",    "#009EAA": "Teal",        "#00CCC0": "Light Blue",
    "#2450A4": "Blue",        "#3690EA": "Light Blue",   "#51E9F4": "Sky Blue",    "#493AC1": "Indigo",      
    "#6A5CFF": "Lady Purple", "#94B3FF": "Lavender",     "#811E9F": "Dark Purple", "#B44AC0": "Purple",     
    "#E4ABFF": "Light Purple","#DE107F": "Magenta",      "#FF3881": "Pink",        "#FF99AA": "Light Pink",
    "#6D482F": "Dark Brown",  "#9C6926": "Brown-Gold",   "#FFB470": "Cream",       "#000000": "Black",       
    "#515252": "Dark Gray",   "#898D90": "Gray",         "#D4D7D9": "Light Gray",  "#FFFFFF": "White"
}
color_table = pl.DataFrame([{"hex": x, "name": y} for x, y in colors.items()])
con = duckdb.connect()
con.register("colors", color_table) 

con.execute(f"""
    CREATE TEMPORARY TABLE filtered AS 
    SELECT * FROM '{data}' 
    WHERE hex == 'FFFFFF';
"""
)

# Want to see maybe times users placed a tile very far from their tiles
# within a reasonable range/area 