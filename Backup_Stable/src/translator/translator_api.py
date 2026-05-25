from deep_translator import GoogleTranslator

class TextTranslator:
    def __init__(self):
        # إعداد المترجم ليتعرف على اللغة تلقائياً ويترجم للعربية
        self.translator = GoogleTranslator(source='auto', target='ar')

    def translate(self, text):
        try:
            result = self.translator.translate(text)
            return result
        except Exception as e:
            return f"❌ خطأ في الترجمة: {e}"

# تجربة المترجم
if __name__ == "__main__":
    trans = TextTranslator()
    test_text = "無論"  # إحدى الكلمات التي استخرجناها من صورتك
    print("\n" + "="*30)
    print("🌍 الترجمة:")
    print(trans.translate(test_text))
    print("="*30 + "\n")
