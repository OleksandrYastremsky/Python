from googletrans import Translator, LANGUAGES

def CodeLang(lang):
    lang_lower = lang.lower()
    
    if lang_lower in LANGUAGES:
        return LANGUAGES[lang_lower].capitalize()
    
    for code, name in LANGUAGES.items():
        if name.lower() == lang_lower:
            return code
            
    return "Помилка: Мову не знайдено."

def LangDetect(txt):
    translator = Translator()
    try:
        result = translator.detect(txt)
        lang_name = LANGUAGES.get(result.lang, result.lang).capitalize()
        return f"Мова: {lang_name}, Впевненість: {result.confidence}"
    except Exception as e:
        return f"Помилка визначення мови: {str(e)}"

def TransLate(text, lang):
    translator = Translator()
    try:
        lang_code = lang.lower()
        
        if lang_code not in LANGUAGES:
            lang_code = CodeLang(lang)
            if "Помилка" in lang_code:
                return "Помилка: Неправильно вказана мова перекладу."

        result = translator.translate(text, dest=lang_code)
        return result.text
    except Exception as e:
        return f"Помилка перекладу: {str(e)}"

def main():
    text_to_translate = input("Введіть текст для перекладу: ")
    target_lang = input("Введіть мову або код мови для перекладу: ")
    
    print("\n--- РЕЗУЛЬТАТИ ---")
    print(LangDetect(text_to_translate))
    print(f"Результат CodeLang: {CodeLang(target_lang)}")
    print(f"Переклад: {TransLate(text_to_translate, target_lang)}")

if __name__ == "__main__":
    main()