from googletrans import Translator

class LocalTranslator:
    def __init__(self):
        self.translator = Translator()
        # هنا تضع المصطلحات التي تزعجك في الترجمة الحرفية
        self.glossary = {
            "WARNING": "تنبيه",
            "CONTINUING": "نستمر",
            "PUBLISH": "نشر",
            "AMAZING SERIES": "أعمال رائعة",
            "THUNDERSCANS": "ثندرسكانز",
            "TEAM": "الفريق"
        }

    def translate(self, text):
        # 1. استبدال المصطلحات من القاموس قبل الترجمة
        processed_text = text
        for key, value in self.glossary.items():
            processed_text = processed_text.replace(key, value)
            processed_text = processed_text.replace(key.lower(), value)
        
        # 2. الترجمة الاحترافية
        try:
            result = self.translator.translate(processed_text, dest='ar')
            return result.text
        except:
            return processed_text
