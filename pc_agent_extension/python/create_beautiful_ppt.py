"""
Script to create a aesthetically pleasing Chinese Art History PPT.
Features:
- Custom Fonts (LiSu/KaiTi for artistic feel)
- Elegant Color Scheme (Beige background, Dark text)
- Two-column Layout (Text Left, Image Right) to avoid overlap
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

# Configuration
OUTPUT_FILE = "Chinese_Art_History_Beautiful.pptx"
IMAGES = {
    1: "images/terracotta.jpg",
    2: "images/fuchun.jpg",
    3: "images/xu_beihong_horse.jpg" # This might be missing, handled in code
}

# Colors
BG_COLOR = RGBColor(250, 249, 246) # Off-white / Rice paper
TITLE_COLOR = RGBColor(139, 0, 0)    # Dark Red
TEXT_COLOR = RGBColor(50, 50, 50)    # Dark Grey

def set_background(slide):
    """Set slide background to a paper-like color."""
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = BG_COLOR

def format_title(shape, text):
    """Format title with artistic font."""
    shape.text = text
    p = shape.text_frame.paragraphs[0]
    p.font.name = "LiSu" # 隶书
    p.font.size = Pt(40)
    p.font.color.rgb = TITLE_COLOR
    p.alignment = PP_ALIGN.LEFT

def format_body(text_frame, content_list):
    """Format body text with clear hierarchy and font."""
    text_frame.clear()
    
    for item in content_list:
        p = text_frame.add_paragraph()
        p.text = item["text"]
        p.font.name = "KaiTi" # 楷体
        p.font.color.rgb = TEXT_COLOR
        
        if item["level"] == 0:
            p.font.size = Pt(24)
            p.font.bold = True
            p.space_before = Pt(12)
            p.space_after = Pt(6)
        else:
            p.font.size = Pt(20)
            p.level = 1
            p.space_before = Pt(0)
            p.space_after = Pt(6)

def add_image_to_slide(slide, img_path):
    """Add image to the right side, scaling to fit."""
    if not os.path.exists(img_path):
        return
        
    # Layout: Right side of the slide
    # Slide width is 10 inches.
    # Text takes up to 6 inches.
    # Image area: Left 6.2, Top 1.5, Width 3.5, Height 5.5 (max)
    
    left = Inches(6.2)
    top = Inches(1.8)
    max_width = Inches(3.5)
    max_height = Inches(5.0)
    
    pic = slide.shapes.add_picture(img_path, left, top)
    
    # Scale logic
    # If image is too wide
    if pic.width > max_width:
        ratio = max_width / pic.width
        pic.width = int(pic.width * ratio)
        pic.height = int(pic.height * ratio)
        
    # If still too tall
    if pic.height > max_height:
        ratio = max_height / pic.height
        pic.width = int(pic.width * ratio)
        pic.height = int(pic.height * ratio)

def create_beautiful_ppt():
    prs = Presentation()
    
    # --- Slide 1: Cover ---
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # Blank layout
    set_background(slide)
    
    # Title
    title_box = slide.shapes.add_textbox(Inches(1), Inches(2.5), Inches(8), Inches(2))
    tf = title_box.text_frame
    p = tf.add_paragraph()
    p.text = "中国美术史欣赏"
    p.font.name = "LiSu" # 隶书
    p.font.size = Pt(60)
    p.font.color.rgb = TITLE_COLOR
    p.alignment = PP_ALIGN.CENTER
    
    # Subtitle
    sub_box = slide.shapes.add_textbox(Inches(1), Inches(4), Inches(8), Inches(1))
    tf = sub_box.text_frame
    p = tf.add_paragraph()
    p.text = "风格演变与重点作品分析"
    p.font.name = "KaiTi"
    p.font.size = Pt(28)
    p.font.color.rgb = TEXT_COLOR
    p.alignment = PP_ALIGN.CENTER

    # --- Slide 2: Early Civilizations ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    
    # Title
    t_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    format_title(t_box, "早期文明：先秦与秦汉")
    
    # Body (Left Side)
    b_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(5.5))
    content = [
        {"text": "史前与先秦", "level": 0},
        {"text": "陶器与玉器：原始审美的萌芽", "level": 1},
        {"text": "商周青铜：狞厉之美与礼乐文明", "level": 1},
        {"text": "秦汉气象", "level": 0},
        {"text": "兵马俑：写实雕塑的高峰", "level": 1},
        {"text": "画像石：古拙有力的汉代风骨", "level": 1}
    ]
    format_body(b_box.text_frame, content)
    
    # Image
    add_image_to_slide(slide, IMAGES.get(1, ""))

    # --- Slide 3: Literati Tradition ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    
    t_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    format_title(t_box, "文人传统：书画与意境")
    
    b_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(5.5))
    content = [
        {"text": "核心美学", "level": 0},
        {"text": "气韵生动：中国画的灵魂", "level": 1},
        {"text": "骨法用笔：书画同源的体现", "level": 1},
        {"text": "文人画精神", "level": 0},
        {"text": "诗书画印：综合修养的表达", "level": 1},
        {"text": "写意：不求形似，追求'逸格'", "level": 1}
    ]
    format_body(b_box.text_frame, content)
    
    add_image_to_slide(slide, IMAGES.get(2, ""))

    # --- Slide 4: Modern Evolution ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    
    t_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    format_title(t_box, "近现代演变与总结")
    
    b_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(5.5), Inches(5.5))
    content = [
        {"text": "百年变革", "level": 0},
        {"text": "西学东渐：写实主义引入 (徐悲鸿)", "level": 1},
        {"text": "革命文艺：新兴木刻与社会变革", "level": 1},
        {"text": "当代多元：传统的现代转换", "level": 1},
        {"text": "总结", "level": 0},
        {"text": "在传承中创新，展现惊人的包容性", "level": 1}
    ]
    format_body(b_box.text_frame, content)
    
    add_image_to_slide(slide, IMAGES.get(3, ""))

    prs.save(OUTPUT_FILE)
    print(f"Beautiful presentation saved to {OUTPUT_FILE}")

if __name__ == "__main__":
    create_beautiful_ppt()
