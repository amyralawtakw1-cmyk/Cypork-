from PIL import Image, ImageDraw

class BubbleCleaner:
    def clean(self, image_path, ocr_results, output_path="cleaned_1.png"):
        img = Image.open(image_path).convert("RGB")
        draw = ImageDraw.Draw(img)
        for res in ocr_results:
            xs, ys = [p[0] for p in res[0]], [p[1] for p in res[0]]
            pad = 10
            draw.rectangle([min(xs)-pad, min(ys)-pad, max(xs)+pad, max(ys)+pad], fill="white")
        img.save(output_path)
        return output_path
