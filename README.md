<h1 align="center">🎙️ AI Mock Interviewer</h1>

<p align="center">
<b>Practice your interviews with an AI-powered interviewer! Upload your resume, select an interview round, answer questions, and receive instant feedback and scores.</b>
</p>

---

## 🚀 Overview

AI Mock Interviewer is a Streamlit-based web application that simulates real interview rounds using advanced AI models (OpenAI(gpt4.1) & ElevenLabs). It analyzes your resume, generates tailored interview questions, and provides detailed feedback and scoring to help you prepare for your next job interview.

---

##  Features

- **Resume Parsing:** Upload your resume (PDF/DOCX) and let the app extract your experience and skills.
- **Multiple Interview Rounds:** Choose from different interview types (e.g., HR, Technical, Managerial, etc.).
- **AI-Generated Questions:** Get personalized questions based on your resume and selected round. Ai will ask you questions like real interviewer in audio format.
- **Answer Input:** Type your answers directly in the app (audio support can be added).
- **Instant Feedback:** Receive AI-generated feedback, improvement suggestions, and per-question scores.
- **Score Summary:** See your total score and detailed breakdown.
- **Easy to Use:** Clean, interactive UI built with Streamlit.

---

## Project Structure

```
AI_Mock_Interviewer/
├── app.py                  # Main Streamlit app
├── requirements.txt        # Python dependencies
├── agent/                  # Interview agent logic
├── core/                   # Core utilities (resume parsing, LLM, audio, feedback)
├── prompts/                # Prompt templates for questions & feedback
├── utils/                  # Config and helper utilities
├── data/
│   ├── uploads/            # Uploaded resumes
│   └── recordings/         # (Optional) Audio recordings
└── ...
```

---

## ⚡ Quickstart

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/AI_Mock_Interviewer.git
cd AI_Mock_Interviewer
```

### 2. Set Up Python Environment

It is recommended to use a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root with your API keys:

```
Euron_API_KEY=your-euron-key  OR you can  use your OPENAI key + code
ELEVENLABS_API_KEY=your-elevenlabs-key
```

### 5. Run the App

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## 📝 Usage

1. **Upload Resume:** Go to the app and upload your resume (PDF or DOCX).
2. **Select Interview Round:** Choose the type of interview you want to practice.
3. **Answer Questions:** Respond to AI-generated questions in the text box.
4. **Get Feedback:** After completing the round, receive detailed feedback and scores.
5. **Repeat:** Start another round or upload a new resume as needed.

---

## 🛠️ Customization

- **Add/Edit Interview Rounds:** Modify `agent/round_manager.py` and `prompts/question_prompts.py` to add new rounds or question types.
- **Change Feedback Logic:** Update `core/feedback_generator.py` for custom feedback rules.
- **Audio Features:** The codebase includes hooks for audio input/output (see `core/audio_io.py`).

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the repo
2. Create a new branch (`git checkout -b feature/your-feature`)
3. Commit your changes
4. Push to your branch and open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

##  Acknowledgements

- [Streamlit](https://streamlit.io/)
- [OpenAI](https://openai.com/)
- [ElevenLabs](https://elevenlabs.io/)

---

## Contact

For questions or support, open an issue or contact Connect with me on [LinkedIn](https://www.linkedin.com/in/satyammishracs)  

---

<p align="center">
<i>Happy Interviewing!</i>
</p>
