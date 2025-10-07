# Multilingual Translator Project

#### Video Demo:  <URL HERE>

#### Description:

This project is a simple multilingual text translator implemented in Python. It reads text from an input file (`information.txt`) and translates the text into one of three target languages: German, French, or Chinese (Traditional). The translated text is printed to the console and also saved to an output file (`output.txt`). 

The project uses the `googletrans` Python library to perform the translation by interacting with the Google Translate API. Users can choose the target language interactively via command line input when running the program.

---

### Project Structure:

- `project.py`  
  Contains the main function and three additional functions for translation:  
  - `main()`: Asks the user to choose a language and calls the corresponding translation function.  
  - `Deutsch()`: Translates the text to German and appends the result to `output.txt`.  
  - `French()`: Translates the text to French and appends the result to `output.txt`.  
  - `Chinese()`: Translates the text to Traditional Chinese and appends the result to `output.txt`.  
  
- `information.txt`  
  Input file containing the English text to be translated.

- `output.txt`  
  Output file where all translations are appended.

- `test_project.py`  
  (To be implemented) Contains test functions to verify the translation functions work correctly.

- `requirements.txt`  
  Lists required packages, such as `googletrans`.

---

### Design Decisions:

- The project focuses on using an external translation library to provide accurate multilingual support without manually handling translation logic.
- Functions for each language translation are separate for clarity and ease of testing.
- The program interacts with the user via the terminal to keep it simple and accessible.
- Output is both printed and saved to a file to allow users to review translations later.

---

### Future Improvements:

- Implement automated tests with pytest for all translation functions.
- Add support for more languages.
- Enhance user input handling to support batch translations or multiple texts.
- Provide a graphical user interface for easier interaction.

---

### How to Run:

1. Ensure Python 3 is installed.
2. Install dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Place your English text inside `information.txt`.
4. Run the program:
    ```
    python project.py
    ```
5. Enter one of the following when prompted: `german`, `french`, or `chinese`.
6. Check the translated output in `output.txt`.

---




