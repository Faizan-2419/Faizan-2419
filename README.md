<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-dark.svg" alt="Faizanur Rahman — AI/ML, Generative AI, Agentic AI and Data Science" width="960">
</picture>

# Faizanur Rahman

**B.Tech CSE undergraduate · AI/ML and Generative AI engineering · Applied AI**

Building intelligent systems at the intersection of machine learning, language, perception and data.

[LinkedIn](https://www.linkedin.com/in/faizanur-rahman) · [Hugging Face](https://huggingface.co/Faizan-2419) · [GitHub](https://github.com/Faizan-2419)

[About](#about-me) · [Expertise](#engineering-expertise) · [Skills](#technical-skills) · [Projects](#featured-projects) · [NexaOps](#nexaops-ai) · [Evaluation](#model-and-data-showcase) · [Activity](#github-analytics) · [Roadmap](#learning-roadmap) · [Contact](#contact)

## Engineering overview

![Engineering Overview](assets/engineering-overview.svg)

Six documented projects, four documented public demos, one published fine-tuned model and an ongoing enterprise RAG initiative. Demo availability can change.

## About me

I am a Computer Science and Engineering undergraduate at Vivekananda Global University, Jaipur. My work focuses on developing AI systems that turn data, language and visual signals into useful applications. I enjoy moving from a problem definition to model development, evaluation and a usable interface.

I have fine-tuned a transformer for dialogue summarization, built an LLM-powered transcript analysis agent, developed biometric attendance and pose-based coaching applications, and created predictive analytics with Power BI and classical machine learning. These projects have helped me understand the differences between learned models, rule-based systems and hosted language models.

My current direction is retrieval-augmented generation and agentic workflows, with particular interest in grounded answers, authorization, human oversight and reliable deployment. I want to develop AI applications whose behavior can be understood, tested and improved rather than simply demonstrated.

## Engineering expertise

| Domain | Practical focus |
|---|---|
| AI and ML | Supervised learning, classification, regression and model packaging |
| Generative AI | Hosted LLM integration, structured prompts and transformer fine-tuning |
| Agentic AI | Transcript analysis agents; ongoing RAG orchestration |
| NLP | Abstractive dialogue summarization and tokenization |
| Vision and audio | Face embeddings, pose landmarks, voice identification and speech synthesis |
| Data science | Data validation, predictive modeling, DAX and BI reporting |
| AI application engineering | REST APIs, persistence, deployment and human review |

## AI knowledge ecosystem

![Ai Knowledge Map](assets/ai-knowledge-map.svg)

The neural illustration is conceptual, not a diagram of a trained model.

## Technical skills

![Technical Skills](assets/technical-skills.svg)

| Category | ✅ Applied in projects | 📖 Learned (coursework / self-study) |
|---|---|---|
| **Programming** | Python | C, C++, SQL |
| **Machine Learning** | Scikit-learn, Linear SVM, Random Forest, HistGradientBoostingRegressor, Regression, Supervised Learning | Unsupervised Learning, Reinforcement Learning |
| **Generative & Agentic AI** | LLMs, Agno, Groq API, Prompt Design | OpenAI API; RAG and LangChain are now part of ongoing development (see NexaOps) |
| **Deep Learning & NLP** | PyTorch, Transformers, Hugging Face (Transformers, Hub), Model Fine-Tuning | ANN, CNN, RNN, LSTM, GAN |
| **Computer Vision** | OpenCV, MediaPipe Pose Landmarker, dlib, Face Recognition, Pose Estimation | — |
| **Audio & Speech** | Librosa, Resemblyzer, gTTS | — |
| **Backend & Databases** | FastAPI, Uvicorn, REST APIs, Streamlit, WebRTC, Jinja2, Supabase, SQLite | — |
| **Data & Analytics** | Pandas, NumPy, Power BI, DAX, Power Query, Data Validation | Matplotlib, Seaborn, Web Scraping, EDA, Data Cleaning |
| **Deployment & Tools** | Render, Streamlit Community Cloud, Hugging Face Hub, Git, GitHub, Google Colab, Jupyter, Joblib | Git Bash |
| **CS Fundamentals** | — | DSA, DAA, OS, CN, DBMS, OOP |

## Featured projects

![Project Portfolio](assets/project-portfolio.svg)

## NexaOps AI

**Current flagship initiative — Enterprise Agentic RAG and IT Operations AI.** In development; not represented as a deployed or production-validated system.

The design combines LangGraph orchestration, FastAPI, Qdrant vector retrieval, Supabase PostgreSQL and authentication, and a Next.js interface. Current development includes organization-scoped authorization, knowledge retrieval and citation handling. Document ingestion, approval workflows, IT operations and monitoring are part of the broader system scope; end-to-end validation and deployment remain priorities.

```mermaid
flowchart TD
 A[Authenticated request] --> B[Organization authorization]
 B --> C[LangGraph intent routing]
 C --> D[Knowledge retrieval]
 D --> E[Qdrant scoped search]
 E --> F[Citation-grounded response]
 C -. planned or pending validation .-> G[Approval and IT workflows]
```

## Project case studies

### SnapClass

![Project 2](assets/project-2.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Taking attendance by hand is repetitive. SnapClass automates it with face and voice recognition while keeping the teacher in control.

**How it works**

```mermaid
flowchart LR
    A[📷 Classroom photo<br/>or 🎙️ audio] --> B{Recognition path}
    B -->|Face| C[dlib 128-D embeddings]
    C --> D[Linear SVM classifier<br/>+ Euclidean-distance check]
    B -->|Voice| E[Resemblyzer + Librosa<br/>voice identification]
    D --> F[👩‍🏫 Teacher reviews<br/>every prediction]
    E --> F
    F --> G[(Supabase<br/>attendance records)]
```

**Highlights**
- 🧑‍🏫 **Human-in-the-loop:** teachers approve every prediction before anything is saved
- 🧬 **128-dimensional dlib face embeddings** classified with a linear SVM (scikit-learn) and verified by Euclidean distance
- 🎙️ **Voice identification** with Resemblyzer and Librosa as an alternative to faces
- 🔐 **Face-based student sign-in** and **QR-code enrollment** for onboarding
- 🗄️ **Persistent storage in Supabase** so approved records can be retrieved later
- ☁️ Deployed on Streamlit with a public demo; tested with a small group of 5 to 10 students

**Stack:** `Python` `dlib` `scikit-learn` `Resemblyzer` `Librosa` `Streamlit` `Supabase`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/snapclass-project)
[![Live Demo](https://img.shields.io/badge/Live-Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://snapclass-faizan.streamlit.app/)

> 📌 *Note: no accuracy figure has been measured yet, so none is claimed. Next step: build a labeled test set and report real metrics.*

</details>

### Sumora AI

![Project 1](assets/project-1.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Long chat conversations take time to read. Sumora AI condenses a dialogue into a short abstractive summary.

**Architecture**

```mermaid
flowchart LR
    A[SAMSum dialogues<br/>4,000 sampled] --> B[Fine-tune T5-small<br/>PyTorch + HF Trainer<br/>Google Colab]
    B --> C[(Hugging Face Hub<br/>Safetensors + tokenizer)]
    C --> D[FastAPI backend<br/>on Render]
    D --> E[POST /summarize/]
    D --> F[GET /health]
    E --> G[🌐 3-page web UI<br/>Home · Workspace · About]
```

**Model & training facts**

| Item | Value |
|---|---|
| Base model | T5-small (~60.5 M parameters) |
| Training data | 4,000 sampled SAMSum dialogues |
| Epochs | 6 |
| Max input / output | 512 tokens / 150 tokens |
| Decoding | Beam search, 4 beams, early stopping |
| Weights | Safetensors (FP32) on Hugging Face Hub |

**Highlights**
- ⚡ **Optimized inference:** dynamic input padding, PyTorch inference mode, model caching, automatic CPU / CUDA / MPS selection
- 🔌 **FastAPI service:** `POST /summarize/` (JSON in, JSON out), `GET /health` (status, version, device), auto-generated **Swagger** (`/docs`) and **ReDoc** (`/redoc`)
- 🎨 **Responsive 3-page UI** (Jinja2, HTML5, CSS3, JS): dialogue editor, example conversation, word/character counters, copy / clear / reset, loading and error states, keyboard-navigation and reduced-motion support
- 📦 **Clean deployment:** weights live on Hugging Face Hub, so the Render build downloads them and large files stay out of GitHub

**Stack:** `Python 3.10` `PyTorch` `Transformers` `T5-small` `FastAPI` `Uvicorn` `Jinja2` `Safetensors` `Hugging Face Hub` `Render` `Google Colab`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/deep-learning-projects/tree/main/sumora_ai)
[![Live Demo](https://img.shields.io/badge/Live-Demo-46E3B7?style=for-the-badge&logo=render&logoColor=black)](https://sumora-ai-pjj3.onrender.com)
[![Model](https://img.shields.io/badge/%F0%9F%A4%97%20Model-Hugging%20Face-FFD21E?style=for-the-badge)](https://huggingface.co/Faizan-2419/sumora-ai-t5-dialogue-summarizer)

> 📌 *Note: ROUGE evaluation is planned and not yet run. Inputs over 512 tokens are truncated. The free-tier host may take a moment to wake up on first load.*

</details>

### AI YouTube Video Analyzer

![Project 3](assets/project-3.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Long videos take time to watch. This app turns the spoken transcript into a short, structured summary.

```mermaid
flowchart LR
    A[🔗 YouTube URL] --> B[YouTubeTools<br/>fetch transcript]
    B --> C[🤖 Agno agent<br/>structured instructions]
    C --> D[Groq API<br/>openai/gpt-oss-120b]
    D --> E[📋 Structured output]
```

**The agent returns 5 sections:** 🎞️ Video title · 📝 Short summary · 🔑 Key points · 💡 Concept explanations · ✅ Practical takeaways

**Highlights**
- 🧭 Agent is instructed to **work only from the transcript**, so summaries reflect what was actually said
- 🧩 Modular code: `ui.py` (Streamlit interface) and `youtube_analyzer.py` (agent and analysis logic)
- 🔒 `GROQ_API_KEY` loaded from environment variables (`.env` locally, Streamlit Secrets in deployment), never hard-coded
- ☁️ Live on Streamlit Community Cloud

**Stack:** `Python` `Streamlit` `Agno` `Groq API` `openai/gpt-oss-120b` `YouTubeTools` `python-dotenv`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/deep-learning-projects/tree/main/YouTube-Video-Analyzer)
[![Live Demo](https://img.shields.io/badge/Live-Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://youtube-video-analyzer-aii.streamlit.app/)

> 📌 *Note: needs captions to be available; very long videos can hit context limits; Groq rate limits apply. It does not use RAG or a vector database.*

</details>

### IPL Performance Intelligence

![Project 4](assets/project-4.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Raw IPL match and ball-by-ball records are hard to read. This project turns them into an interactive dashboard and tests whether a model can predict the final innings score mid-innings.

**Five report pages:** 📊 Executive Overview · 🏟️ Team Performance · 🏏 Batting Analysis · 🎯 Bowling Analysis · 🔮 Score Prediction

**Cricket-aware DAX measures**
- Batting strike rate **excludes wides**
- Bowler wickets **exclude run-outs** and other non-bowler dismissals
- Economy and bowling strike rate use **legal deliveries** and bowler-chargeable extras only
- Minimum-balls rules applied; **Net Run Rate labeled as an estimate**, not the official figure

**Machine-learning pipeline**

```mermaid
flowchart LR
    A[Ball-by-ball data] --> B[Checkpoints after each<br/>completed over 5 to 19]
    B --> C[8 features<br/>+ final score target]
    C --> D[HistGradientBoostingRegressor<br/>chronological split]
    D --> E[Predictions + metrics<br/>exported to CSV]
    E --> F[Power BI<br/>Score Prediction page]
```

**Confirmed results (test set)**

| Matches used | Train / Test | MAE | RMSE | R² |
|:-:|:-:|:-:|:-:|:-:|
| **1,182** | 945 / 237 | **15.83 runs** | **21.26 runs** | **0.644** |

<sub>Features: batting team, bowling team, current score, wickets lost, overs completed, current run rate, runs in last 5 overs, wickets in last 5 overs. Three problematic innings were excluded during validation. A chronological split was used to avoid future-data leakage.</sub>

**Stack:** `Power BI` `DAX` `Power Query` `Python` `pandas` `NumPy` `scikit-learn` `Joblib` `Jupyter`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/IPL-Performance-Intelligence)

> 📌 *Note: the dashboard shows saved historical predictions, not live model inference. Metrics come from one chronological split.*

</details>

### Changi Atmosphere

![Project 5](assets/project-5.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Estimate how much rain will fall tomorrow from today's weather readings.

**Approach**
- 🎯 Created the target by shifting the rainfall column one day ahead with `shift(-1)`
- 🌲 Trained a **Random Forest Regressor** (scikit-learn) on **6 features:** month, mean / max / min temperature, mean / max wind speed
- 🛠️ `train.py` handles the train/test split, training, and Joblib serialization of the model and feature list
- ✅ Streamlit app with **input validation** (temperature and wind-speed consistency) and **descriptive rainfall categories**, styled with custom HTML and CSS

**Stack:** `Python` `pandas` `NumPy` `scikit-learn` `Joblib` `Streamlit` `HTML` `CSS`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/changi-forecast-prediction)
[![Live Demo](https://img.shields.io/badge/Live-Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://changi-atmosphere.streamlit.app)

> 📌 *Note: tabular regression (not a time-series model). An evaluation metric is a planned next step.*

</details>

### AI Real-Time Gym Coach

![Project 6](assets/project-6.svg)

<details>
<summary>Technical implementation and architecture</summary>

**Problem:** Exercising alone gives no automatic feedback on repetition counts or form. This project provides both in real time from a camera feed.

```mermaid
flowchart LR
    A[📹 WebRTC video stream] --> B[MediaPipe Pose Landmarker<br/>+ OpenCV]
    B --> C[Rule-based detectors<br/>joint angles · visibility thresholds<br/>movement-state transitions]
    C --> D[Rep count + form flags]
    D --> E[Groq GPT-OSS-120B<br/>coaching cue]
    E --> F[🔊 gTTS voice]
    D --> G[(SQLite set history)]
```

**Supported exercises:** 🦵 Squats · 💪 Push-ups · 💪 Biceps curls · 🏋️ Shoulder press · 🦵 Lunges

**Highlights**
- 🧱 **Modular design:** one detector file per exercise (`squat.py`, `pushup.py`, `biceps_curl.py`, `shoulder_press.py`, `lunges.py`)
- 🗣️ **Event-driven AI voice coaching** (Groq-hosted GPT-OSS-120B + gTTS)
- 📅 **Streamlit workout planner** and **SQLite set history**

**Stack:** `Python` `MediaPipe` `OpenCV` `WebRTC` `Groq API` `gTTS` `Streamlit` `SQLite`

[![Code](https://img.shields.io/badge/GitHub-Source-181717?style=for-the-badge&logo=github)](https://github.com/Faizan-2419/AI_GYM_COACH)
![Live Demo](https://img.shields.io/badge/Live%20Demo-Coming%20Soon-lightgrey?style=for-the-badge)

> 📌 *Note: working prototype. Detection is rule-based, not a trained model; frame rate and accuracy have not been measured.*

</details>

- **SnapClass:** [GitHub Repo](https://github.com/Faizan-2419/snapclass-project) · [Live Demo](https://snapclass-faizan.streamlit.app/)
- **Sumora AI:** [GitHub Repo](https://github.com/Faizan-2419/deep-learning-projects/tree/main/sumora_ai) · [Live Demo](https://sumora-ai-pjj3.onrender.com)
- **AI YouTube Video Analyzer:** [GitHub Repo](https://github.com/Faizan-2419/deep-learning-projects/tree/main/YouTube-Video-Analyzer) · [Live Demo](https://youtube-video-analyzer-aii.streamlit.app/)
- **IPL Performance Intelligence:** [GitHub Repo](https://github.com/Faizan-2419/IPL-Performance-Intelligence) · No documented public demo
- **Changi Atmosphere:** [GitHub Repo](https://github.com/Faizan-2419/changi-forecast-prediction) · [Live Demo](https://changi-atmosphere.streamlit.app)
- **AI Real-Time Gym Coach:** [GitHub Repo](https://github.com/Faizan-2419/AI_GYM_COACH) · No documented public demo

## Model and data showcase

![Model Evaluation](assets/model-evaluation.svg)

| Model or method | Evidence | Evaluation status |
|---|---|---|
| T5-small / SAMSum | 4,000 sampled dialogues, 6 epochs, 512 input tokens, 150 generation limit, 4 beams | Formal ROUGE pending |
| HistGradientBoostingRegressor | 945 training and 237 test matches | MAE 15.83 runs; RMSE 21.26 runs; R² 0.644 |
| Linear SVM / dlib | 128-dimensional embeddings; 5–10 students tested | No measured accuracy |
| Random Forest Regressor | Six weather features; next-day target | Held-out metrics pending |
| MediaPipe / rule-based detectors | Five exercises | Accuracy and frame rate pending |
| gpt-oss-120b | Hosted model used via Groq | Not independently trained |

[Published Sumora model](https://huggingface.co/Faizan-2419/sumora-ai-t5-dialogue-summarizer)

## Generative AI and agentic AI

![Generative Ai](assets/generative-ai.svg)

## Data science and analytics

![Data Science](assets/data-science.svg)

## AI engineering lifecycle

![Engineering Lifecycle](assets/engineering-lifecycle.svg)

## Project-to-skill evidence

![Project Matrix](assets/project-matrix.svg)

## GitHub analytics

![Github Activity](assets/github-activity.svg)

## 3D contribution landscape

![Contributions 3D](assets/contributions-3d.svg)

## Contribution activity

![Contribution Snake](assets/contribution-snake.svg)

Activity graphics update after the repository workflow runs. The landscape uses daily contribution counts as isometric column heights; it is not an interactive WebGL scene.

## Research interests

Retrieval quality, grounded generation, agent evaluation, multimodal perception, efficient inference and human-in-the-loop AI.

## Education

**B.Tech Computer Science and Engineering**, Vivekananda Global University, Jaipur — expected 2028. CGPA: 8.21/10 (documented).

Coursework: DSA, DAA, operating systems, computer networks, DBMS, OOP, AI and ML.

## Professional activities

Shared IPL Performance Intelligence publicly on LinkedIn. Additional certifications and achievements will be added when their issuer, title and date are verified.

## Current engineering focus

NexaOps AI development, retrieval and authorization testing, model evaluation, reliable free-tier deployment and documentation.

## Learning roadmap

![Learning Roadmap](assets/learning-roadmap.svg)

- Completed: transformer fine-tuning, hosted LLM agent and predictive BI report.
- In development: enterprise RAG and agent orchestration.
- Next: ROUGE, rainfall regression metrics, larger biometric evaluation and pose detector benchmarking.
- Future: retrieval evaluation, observability and reliable AI deployment.

## Recruiter fast-track

| Role | Start here |
|---|---|
| AI/ML engineering | Sumora AI, IPL Performance Intelligence, SnapClass |
| Generative and agentic AI | NexaOps AI, YouTube Analyzer, Sumora AI |
| Computer vision | Gym Coach, SnapClass |
| Data science | IPL Performance Intelligence, Changi Atmosphere |

## Contact

Open to internships, early-career AI engineering opportunities and technical collaborations.

[LinkedIn](https://www.linkedin.com/in/faizanur-rahman) · [Hugging Face](https://huggingface.co/Faizan-2419) · [GitHub](https://github.com/Faizan-2419)

![Footer](assets/footer.svg)

