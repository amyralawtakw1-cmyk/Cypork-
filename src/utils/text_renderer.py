import textwrap
from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper

class TextRenderer:
    def __init__(self):
        self.font_path = "font.ttf"

    def draw_text(self, image_path, text_list, ocr_results, output_path="final_output.png"):
        img = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(img)
        
        for idx, res in enumerate(ocr_results):
            if idx >= len(text_list): break
            xs, ys = [p[0] for p in res[0]], [p[1] for p in res[0]]
            x1, y1, x2, y2 = min(xs), min(ys), max(xs), max(ys)
            
            # رسم مستطيل خلف النص (لتغطية النص الأصلي بالكامل)
            draw.rectangle([x1, y1, x2, y2], fill="white") 
            
            # رسم النص فوق المستطيل
            font = ImageFont.truetype(self.font_path, max(18, int((x2-x1) * 0.1)))
            lines = textwrap.wrap(text_list[idx], width=max(8, int((x2-x1)/15)))
            final_text = "\n".join([arabic_reshaper.reshape(line)[::-1] for line in lines])
            
            draw.multiline_text(((x1+x2)/2, (y1+y2)/2), final_text, font=font, 
                                fill=(0,0,0), anchor="mm", align="center")
        img.save(output_path)
