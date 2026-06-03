#!/usr/bin/env python3
"""
Generate Defold .atlas files from the images on disk.
Each image becomes a single-frame animation named after the file
(without extension), e.g. assets/images/cards/1C.png -> animation "1C".

This updated script includes root images, UI images, shapes, 
and background (bg) images into the main.atlas file automatically!
"""
import os

# Assumes this script is located in a subfolder like /tools/ or /scripts/
ROOT = os.path.join(os.path.dirname(__file__), "..")
CARDS_DIR  = os.path.join(ROOT, "assets", "images", "cards")
UI_DIR     = os.path.join(ROOT, "assets", "images", "ui")
SHAPES_DIR = os.path.join(ROOT, "assets", "images", "shapes")
BG_DIR     = os.path.join(ROOT, "assets", "images", "bg") # Added BG folder
IMAGES_DIR = os.path.join(ROOT, "assets", "images")

def is_image(filename):
    return filename.lower().endswith(".png") or filename.lower().endswith(".jpg") or filename.lower().endswith(".jpeg")

def images_block(rel_paths):
    return "".join(f'images {{\n  image: "{p}"\n}}\n' for p in rel_paths)

def footer():
    return "margin: 0\nextrude_borders: 2\ninner_padding: 0\n"

def write_atlas(path, rel_paths):
    with open(path, "w") as f:
        f.write(images_block(sorted(rel_paths)))
        f.write(footer())
    print(f"wrote {path} ({len(rel_paths)} images)")

# 1. cards.atlas
card_paths = []
if os.path.exists(CARDS_DIR):
    card_paths = ["/assets/images/cards/" + fn
                  for fn in os.listdir(CARDS_DIR) if is_image(fn)]
write_atlas(os.path.join(ROOT, "assets", "cards.atlas"), card_paths)

# 2. main.atlas (Combines UI, Shapes, BG, and Loose Root Images)
ui_paths = []
if os.path.exists(UI_DIR):
    ui_paths = ["/assets/images/ui/" + fn
                for fn in os.listdir(UI_DIR) if is_image(fn)]

shape_folder_paths = []
if os.path.exists(SHAPES_DIR):
    shape_folder_paths = ["/assets/images/shapes/" + fn
                          for fn in os.listdir(SHAPES_DIR) if is_image(fn)]

bg_folder_paths = []
if os.path.exists(BG_DIR):
    bg_folder_paths = ["/assets/images/bg/" + fn
                       for fn in os.listdir(BG_DIR) if is_image(fn)]

root_image_paths = []
if os.path.exists(IMAGES_DIR):
    # Grab only the files directly in assets/images/ (ignores subfolders)
    root_image_paths = ["/assets/images/" + fn
                   for fn in os.listdir(IMAGES_DIR) 
                   if is_image(fn) and os.path.isfile(os.path.join(IMAGES_DIR, fn))]

# Combine all lists and write to main.atlas
all_main_paths = ui_paths + shape_folder_paths + bg_folder_paths + root_image_paths
write_atlas(os.path.join(ROOT, "assets", "main.atlas"), all_main_paths)