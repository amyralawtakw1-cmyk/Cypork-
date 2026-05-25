import easyocr
import torch
import os

# إعدادات الأداء العالي
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

class MangaOCRProcessor:
    def __init__(self):
        print("⚡ جاري استدعاء المحرك متعدد اللغات (EN + JA)...")
        torch.set_num_threads(1)
        # هنا نخبر المحرك أن يحمل الإنجليزي والياباني
        self.reader = easyocr.Reader(['en', 'ja'])
        print("✅ تم تحميل اللغات بنجاح!")

    def get_raw_results(self, image_path):
        return self.reader.readtext(image_path)

    def extract_text(self, image_path):
        results = self.reader.readtext(image_path, detail=0, paragraph=True)
        return " ".join(results)
