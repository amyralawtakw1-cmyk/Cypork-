import cv2
import numpy as np

class ImageEditor:
    def __init__(self):
        print("🎨 جاري تجهيز محرك معالجة الصور (OpenCV)...")

    def clean_text_from_image(self, image_path, ocr_results, output_path="cleaned_image.png"):
        print(f"🧹 جاري مسح النص الأصلي من الصورة...")
        # قراءة الصورة
        img = cv2.imread(image_path)
        # إنشاء قناع (Mask) أسود بنفس حجم الصورة
        mask = np.zeros(img.shape[:2], dtype=np.uint8)

        # رسم مربعات بيضاء على القناع في أماكن تواجد النص
        for bbox, text, conf in ocr_results:
            # تحويل الإحداثيات إلى مصفوفة قابلة للقراءة لـ OpenCV
            pts = np.array(bbox, np.int32)
            cv2.fillPoly(mask, [pts], 255)

        # استخدام خوارزمية الترميم (Inpainting) لمسح النص بناءً على القناع
        cleaned_img = cv2.inpaint(img, mask, 3, cv2.INPAINT_TELEA)
        
        # حفظ الصورة النظيفة
        cv2.imwrite(output_path, cleaned_img)
        print(f"✅ تم تنظيف الصورة وحفظها باسم: {output_path}")
        return output_path
