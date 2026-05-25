from src.utils.cleaner import BubbleCleaner
from src.utils.text_renderer import TextRenderer
from src.ocr.engine import get_ocr_results
from src.translator.engine import LocalTranslator

image_path = "2.png"
print("🔍 جاري بدء العمل...")

# 1. فحص الـ OCR
results = get_ocr_results(image_path)
print(f"📦 تم اكتشاف {len(results)} فقاعة.")

# 2. فحص الترجمة
translator = LocalTranslator()
translations = []
for i, r in enumerate(results):
    raw_text = r[1]
    translated_text = translator.translate(raw_text)
    translations.append(translated_text)
    print(f"🎤 الفقاعة {i}: الأصل ({raw_text}) -> المترجم ({translated_text})")

# 3. الرسم
cleaner = BubbleCleaner().clean(image_path, results)
TextRenderer().draw_text(cleaner, translations, results)
print("✅ انتهى العمل!")
