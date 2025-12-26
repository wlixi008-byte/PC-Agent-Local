"""
Script to add downloaded images to the Chinese Art History PPT.
"""

import os
from pptx import Presentation
from pptx.util import Inches

def add_images():
    ppt_path = "Chinese_Art_History.pptx"
    output_path = "Chinese_Art_History_with_Images.pptx"
    
    if not os.path.exists(ppt_path):
        print(f"Error: {ppt_path} not found.")
        return

    prs = Presentation(ppt_path)
    
    # Define image mappings (Slide Index -> Image Path)
    # Note: Slide index is 0-based.
    # Slide 0: Title (Skip)
    # Slide 1: Early Civilizations (Terracotta)
    # Slide 2: Literati Tradition (Fuchun)
    # Slide 3: Modern Evolution (Horse)
    
    images = {
        1: "images/terracotta.jpg",
        2: "images/fuchun.jpg",
        3: "images/xu_beihong_horse.jpg"
    }
    
    for slide_idx, img_path in images.items():
        if slide_idx >= len(prs.slides):
            continue
            
        slide = prs.slides[slide_idx]
        
        # Check if image exists
        if not os.path.exists(img_path):
            print(f"Image not found: {img_path}. Skipping Slide {slide_idx + 1}.")
            continue
            
        try:
            # Add image to the right side of the slide
            # Layout assumption: Title is top, Body is left. We put image on right.
            # A standard slide is 10x7.5 inches.
            
            # Position: Left=5.5 inches, Top=2 inches, Width=4 inches
            left = Inches(5.5)
            top = Inches(2.0)
            width = Inches(4.0)
            
            slide.shapes.add_picture(img_path, left, top, width=width)
            print(f"Added {img_path} to Slide {slide_idx + 1}")
            
        except Exception as e:
            print(f"Error adding image to Slide {slide_idx + 1}: {e}")

    prs.save(output_path)
    print(f"Presentation saved to {output_path}")

if __name__ == "__main__":
    add_images()
