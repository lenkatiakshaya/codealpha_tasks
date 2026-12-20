
import time
from deep_translator import GoogleTranslator

last_request_time = 0

def translate_text(text, target_language, source_language="auto"):

    global last_request_time

    try:
        if not text or not text.strip():
            return "Please enter some text."

        # Prevent rapid repeated requests
        current_time = time.time()
        wait_time = 2 - (current_time - last_request_time)

        if wait_time > 0:
            time.sleep(wait_time)

        translator = GoogleTranslator(
            source=source_language,
            target=target_language
        )

        result = translator.translate(text)

        last_request_time = time.time()

        return result

    except Exception as e:
        return f"Translation Error: {str(e)}"
