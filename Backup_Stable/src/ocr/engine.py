import easyocr

def get_ocr_results(image_path):
    print("🔍 جاري فحص الصورة...")
    reader = easyocr.Reader(['en'], gpu=False)
    results = reader.readtext(image_path, paragraph=True)
    
    # تجاهل أي نصوص صغيرة (مثل أرقام الصفحات في الأسفل)
    final_results = []
    for res in results:
        xs = [p[0] for p in res[0]]
        ys = [p[1] for p in res[0]]
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        if w > 40 and h > 40:  # يجب أن تكون الفقاعة كبيرة كفاية
            final_results.append(res)
            
    print(f"👁️ تم العثور على {len(final_results)} فقاعات حقيقية!")
    return final_results
