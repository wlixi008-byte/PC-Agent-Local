"""
Script to create a 4-page PPT on Chinese Art History using python-pptx.
This fulfills the user's request to analyze Chinese Art History content from browser search.
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()

    # --- Slide 1: Title ---
    title_slide_layout = prs.slide_layouts[0]
    slide1 = prs.slides.add_slide(title_slide_layout)
    title = slide1.shapes.title
    subtitle = slide1.placeholders[1]

    title.text = "中国美术史欣赏"
    subtitle.text = "风格演变与重点作品分析\n\n基于浏览器搜索内容整理"

    # --- Slide 2: Early Civilizations (Pre-Qin to Han) ---
    bullet_slide_layout = prs.slide_layouts[1]
    slide2 = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide2.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "早期文明：先秦与秦汉美术"
    tf = body_shape.text_frame
    tf.text = "史前与先秦时期"
    
    p = tf.add_paragraph()
    p.text = "旧石器与新石器时代：陶器与玉器之美，展现原始审美萌芽。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "商周时期：青铜艺术达到顶峰，狞厉之美与礼乐文明的结合。"
    p.level = 1

    p = tf.add_paragraph()
    p.text = "秦汉气象"
    
    p = tf.add_paragraph()
    p.text = "秦始皇陵兵马俑：写实主义雕塑的高峰，展现大一统帝国的气魄。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "汉代艺术：画像石与画像砖，古拙有力，描绘神仙世界与世俗生活。"
    p.level = 1

    # --- Slide 3: The Literati Tradition (Painting & Calligraphy) ---
    slide3 = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide3.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "文人传统：书画同源与意境"
    tf = body_shape.text_frame
    tf.text = "独特的美学体系"
    
    p = tf.add_paragraph()
    p.text = "核心概念：'气韵生动'与'骨法用笔'是中国画的灵魂。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "皴法演变：从对自然的模仿到笔墨语言的独立审美。"
    p.level = 1

    p = tf.add_paragraph()
    p.text = "文人画兴起"
    
    p = tf.add_paragraph()
    p.text = "诗书画印结合：强调创作者的文化修养与主观情感表达。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "写意精神：不求形似，但求神似，追求'逸格'。"
    p.level = 1

    # --- Slide 4: Modern Evolution & Conclusion ---
    slide4 = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide4.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]

    title_shape.text = "近现代演变与总结"
    tf = body_shape.text_frame
    tf.text = "百年变革"
    
    p = tf.add_paragraph()
    p.text = "西学东渐：20世纪初西方写实主义与现代主义的引入（徐悲鸿、林风眠）。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "革命文艺：鲁迅倡导的新兴木刻运动，艺术服务于社会变革。"
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "当代多元：'85新潮'以来的前卫艺术与传统的现代转换。"
    p.level = 1

    p = tf.add_paragraph()
    p.text = "总结"
    
    p = tf.add_paragraph()
    p.text = "中国美术史呈现出惊人的延续性与包容性，在传承中不断创新。"
    p.level = 1

    # Save
    save_path = "Chinese_Art_History.pptx"
    prs.save(save_path)
    print(f"Presentation saved to {save_path}")

if __name__ == "__main__":
    create_presentation()
