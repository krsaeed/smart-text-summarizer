# 📝 Smart Text Summarizer & Sentiment Dashboard

An AI-powered web application built with **Python**, **Streamlit**, and the **Google Gemini API** that transforms raw articles, notes, or transcripts into structured bulleted summaries, core themes, and sentiment insights.

🔗 **Live Demo:** <https://smart-text-summarizer-jdjxzrgvhkagqxc6jufzfr.streamlit.app/>

---

## ✨ Features

* **Structured AI Analysis:** Uses Pydantic schemas (`BaseModel` & `Field`) to extract a clean bulleted summary, key themes, overall sentiment, and a confidence score.
* **Flexible Input Options:** Paste text directly into the editor or upload a `.txt` file via the sidebar.
* **Customizable Summary Length:** Choose between *Brief*, *Standard*, and *Detailed* summary formats.
* **Resilient Model Fallback:** Automatically switches to a fallback Gemini model if the primary model experiences temporary high demand.
* **One-Click Report Export:** Download the generated analysis as a formatted Markdown (`.md`) report.

---

## 🛠️ Tech Stack

* **Frontend & Backend:** Python, [Streamlit](https://streamlit.io) (Unified full-stack framework)
* **LLM & AI SDK:** Google GenAI SDK (`gemini-4-hydrogen` / `gemini-2.5-flash`)
* **Data Validation:** Pydantic (`BaseModel` & `Field`)
* **Database / Storage:** Stateless (In-memory session processing; no external database)
* **Deployment & Hosting:** [Streamlit Community Cloud](https://streamlit.io) with GitHub CI/CD
* **Configuration & Security:** `python-dotenv` (local) & Streamlit Secrets (production)


---

## 🚀 Run Locally

### 1. Clone the repository
```bash
git clone https://github.com
cd smart-text-summarizer
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure your API key
Create a `.env` file in the root directory and add your Google AI Studio API key:

```env
GEMINI_API_KEY=your_actual_api_key_here
```

### 5. Launch the app
```bash
streamlit run app.py
```

---

## 📂 Project Structure

```text
smart-text-summarizer/
├── app.py              # Main Streamlit application & Gemini integration
├── requirements.txt    # Python dependencies
├── .gitignore          # Excludes .env and virtual environment files
└── README.md           # Project documentation
```

---

## 📄 License

This project is open source and available under the MIT License.

