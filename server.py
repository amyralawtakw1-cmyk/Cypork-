from fastapi import FastAPI, File, UploadFile
from src.ocr.manga_reader import MangaOCRProcessor
from src.translator.translator_api import TextTranslator
import shutil
import os

app = FastAPI(title="Manhwa Core API")

# تهيئة المحركات مرة واحدة عند تشغيل السيرفر
print("⏳ جاري تشغيل محركات الذكاء الاصطناعي...")
ocr_engine = MangaOCRProcessor()
translator_engine = TextTranslator()

@app.post("/api/translate")
async def translate_manhwa_panel(file: UploadFile = File(...)):
    # 1. حفظ الصورة القادمة من الموقع/التطبيق مؤقتاً
    temp_path = f"temp_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    try:
        # 2. استخراج النص
        extracted = ocr_engine.extract_text(temp_path)
        
        # 3. الترجمة
        translated = translator_engine.translate(extracted)
        
        # 4. حذف الصورة المؤقتة لتوفير المساحة
        os.remove(temp_path)
        
        # 5. إرسال النتيجة النهائية للموقع/التطبيق
        return {
            "status": "success",
            "original_text": extracted,
            "arabic_translation": translated
        }
        
    except Exception as e:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        return {"status": "error", "message": str(e)}

@app.get("/")
def read_root():
    return {"message": "مرحباً بك في محرك ترجمة المانهوا المركزي!"}
