class TextRefiner:
    def refine(self, text):
        # 1. إزالة أي رموز غريبة قد تنتج عن أخطاء الـ OCR
        refined = text.replace("~", "").replace("!", "").strip()
        
        # 2. قاموس تصحيح الأخطاء الشائعة (يمكنك توسيعه لاحقاً)
        corrections = {
            "هده": "هذه",
            "الدي": "الذي",
            "سوفا": "سوف"
        }
        
        for wrong, right in corrections.items():
            refined = refined.replace(wrong, right)
            
        return refined
