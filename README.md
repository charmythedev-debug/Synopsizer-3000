
#  Synopsizer 3000

Synopsizer 3000 is a Python desktop application that fetches the content of a webpage and generates a concise AI-powered summary. It uses **Google’s Gemini API** to extract key takeaways and present them in a clean, retro-styled Tkinter interface.

---

##  Features
- **Webpage Summarization**: Enter any URL and get a bullet-point synopsis plus a short paragraph summary.
- **AI-Powered**: Uses Google’s `gemini-2.5-flash` model for natural language summarization.
- **Preview & Save**: Summaries are shown in a preview window with options to save them to text files.
- **Custom Styling**: Black-and-red retro terminal aesthetic with Courier font.
- **Mascot Image**: Displays a resized robot mascot (`screaming_robot.png`) for extra flair.
- **Error Handling**: Automatically generates unique filenames if saving fails.

---

##  Requirements
Make sure you have the following installed:

- Python 3.9+
- [Tkinter](https://docs.python.org/3/library/tkinter.html) (usually included with Python)
- [Requests](https://pypi.org/project/requests/)
- [BeautifulSoup4](https://pypi.org/project/beautifulsoup4/)
- [Pillow](https://pypi.org/project/Pillow/)
- [google-generativeai](https://pypi.org/project/google-generativeai/)
- [certifi](https://pypi.org/project/certifi/)

Install dependencies with:

```bash
pip install requests beautifulsoup4 pillow google-generativeai certifi
```

---

##  API Setup
This app requires a Google Generative AI API key.

1. Get your API key from Google AI Studio.
2. Set it as an environment variable:
   ```bash
   export API_KEY="your_api_key_here"
   ```
   On Windows (PowerShell):
   ```powershell
   setx API_KEY "your_api_key_here"
   ```

Alternatively, you can hardcode the key in the script for testing:
```python
my_api_key = "your_api_key_here"
genai.configure(api_key=my_api_key)
```

---

## ▶️ Usage
1. Run the script:
   ```bash
   python synopsizer3000.py
   ```
2. Enter a webpage URL in the input field.
3. Click **Synopsize**.
4. Preview the AI-generated summary.
5. Save the summary to a text file if desired.

---

##  File Structure
```
synopsizer3000.py
synopsizer gemini/
 └── screaming_robot.png   # Mascot image
```

---

##  UI Design
- **Theme**: Black background with red Courier text.
- **Window Size**: 800x600 main window, 600x400 preview window.
- **Mascot**: Robot image resized to 300x300 pixels.
- **Controls**:
  - Entry field for URL
  - Synopsize button
  - Preview window with scrollable text and save option

---

## ⚠️ Notes
- The script assumes the webpage has a `<body>` tag and optionally an `<h1>` for the title.
- Saved summaries default to `"{title} summary"` or `summary {n}.txt` if filename conflicts occur.
- Ensure your API key is valid and has access to the Gemini model.

---

## 🧩 Future Improvements
- Add support for multiple summarization styles (e.g., academic, casual).
- Allow exporting summaries to PDF or Markdown.
- Enhance error handling for invalid URLs or API failures.
- Add dark/light theme toggle.

---

Would you like me to also create a **quick-start demo GIF or screenshot instructions** for the README so users can visually see how Synopsizer 3000 looks when running? That would make the project feel more polished and accessible.
