from googletrans import Translator

translator = Translator()


with open("information.txt", "r", encoding="utf-8") as file:
    text = file.read()

def Deutsch():
    result = translator.translate(text, src='en', dest='de')
    translated_text = result.text
    with open("output.txt", "a", encoding="utf-8") as file:
        file.write(translated_text + "\n")
    return translated_text

def French():
    result = translator.translate(text, src='en', dest='fr')
    translated_text = result.text
    with open("output.txt", "a", encoding="utf-8") as file:
        file.write(translated_text + "\n")
    return translated_text

def Chinese():
    result = translator.translate(text, src='en', dest='zh-tw')
    translated_text = result.text
    with open("output.txt", "a", encoding="utf-8") as file:
        file.write(translated_text + "\n")
    return translated_text

def main():
    language = input("Choose the language (german/french/chinese): ").strip().lower()

    if language == "german":
        print(f"Translation (German): {Deutsch()}")
    elif language == "french":
        print(f"Translation (French): {French()}")
    elif language == "chinese":
        print(f"Translation (Chinese): {Chinese()}")
    else:
        print("Invalid language choice!")

if __name__ == "__main__":
    main()
