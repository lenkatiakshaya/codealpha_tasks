from deep_translator import GoogleTranslator

try:
    result = GoogleTranslator(
        source="en",
        target="te"
    ).translate("Hello, how are you?")

    print("Translation:", result)

except Exception as e:
    print("Error:", e)