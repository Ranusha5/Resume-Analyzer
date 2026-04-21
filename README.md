# 📄 AI Resume Analyser

An AI-powered resume analysis tool that scores your resume against a job description, identifies keyword gaps, highlights strengths, and generates a tailored professional summary — all in seconds.

Built with **Python**, **Streamlit**, and the **Google Gemini 2.5 Flash API**.

***

## 🖥️ Demo



***

## ✨ Features

- **ATS Compatibility Score** — Get a score out of 100 based on how well your resume matches the job description
- **Keyword Analysis** — See exactly which keywords from the JD you've matched and which ones are missing
- **Strengths Breakdown** — Understand what your resume does well for the specific role
- **Actionable Improvements** — Get specific, targeted suggestions to fix weaknesses
- **AI-Rewritten Summary** — Receive a tailored professional summary ready to copy-paste directly into your resume
- **Dark Mode UI** — Clean, modern interface built with custom Streamlit CSS

***

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| UI / Frontend | Streamlit |
| AI / LLM | Google Gemini 2.5 Flash API |
| Language | Python 3.11+ |
| Config | python-dotenv |
| Deployment | Streamlit Community Cloud |

***

## 🚀 Getting Started

### Prerequisites

- Python 3.11 or higher
- A free [Google Gemini API key](https://aistudio.google.com)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/resume-analyser.git
   cd resume-analyser
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv

   # Windows
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up your API key**

   Create a `.env` file in the root of the project:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```
   > ⚠️ Never commit your `.env` file. It is already listed in `.gitignore`.

5. **Run the app**
   ```bash
   python -m streamlit run app.py
   ```

   The app will open at `http://localhost:8501`

***

## 📁 Project Structure

```
resume-analyser/
├── app.py              # Streamlit UI and layout
├── analyzer.py         # Gemini API integration and response parsing
├── prompts.py          # LLM prompt templates
├── requirements.txt    # Python dependencies
├── .env                # API key (not committed)
└── .gitignore
```

***

## 🔑 Getting a Free Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com)
2. Sign in with your Google account
3. Click **"Get API Key"** → **"Create API key"**
4. Copy the key and add it to your `.env` file

The free tier includes **250 requests/day** with Gemini 2.5 Flash — more than enough for personal use.

***

## 📦 Dependencies

```
streamlit>=1.32.0
google-generativeai>=0.8.0
python-dotenv>=1.0.0
```

***

## ☁️ Deployment (Streamlit Community Cloud)

1. Push your project to a **public GitHub repository**
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in
3. Click **"New app"** and select your repository
4. Under **Advanced settings → Secrets**, add:
   ```toml
   GEMINI_API_KEY = "your_api_key_here"
   ```
5. Click **Deploy** — your app will be live at a public URL

***

## 🔮 Planned Features

- [ ] PDF resume upload support
- [ ] Side-by-side comparison of multiple resume versions
- [ ] Analysis history tracking
- [ ] Exportable PDF report
- [ ] LinkedIn profile URL input

***

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

***

## 👤 Author

**Ranusha Liyanage**  
[GitHub](https://github.com/your-username) · [LinkedIn](https://www.linkedin.com/in/ranusha-liyanage/)