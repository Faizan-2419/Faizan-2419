<!-- Profile README for github.com/Faizan-2419. Every image below is generated from REAL data by scripts/render.py (refreshed daily by GitHub Actions). -->
<div align="center">

<a href="https://faizan-2419.github.io/Faizan-2419/">
  <img src="assets/hero.svg" alt="Faizanur Rahman: AI/ML engineer. Rotating 3D neural network." width="100%"/>
</a>

<br/>

[![Open the interactive 3D lab](https://img.shields.io/badge/%E2%96%B6%20Open%20the%20interactive%203D%20lab-drag%20%C2%B7%20rotate%20%C2%B7%20explore-ff4d8d?style=for-the-badge&labelColor=0c0a24)](https://faizan-2419.github.io/Faizan-2419/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-faizanur--rahman-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0c0a24)](https://www.linkedin.com/in/faizanur-rahman)
[![Email](https://img.shields.io/badge/Email-Faizan009765%40gmail.com-ffb347?style=for-the-badge&logo=gmail&logoColor=white&labelColor=0c0a24)](mailto:Faizan009765@gmail.com)
[![Hugging Face](https://img.shields.io/badge/Hugging%20Face-Faizan--2419-2de2c4?style=for-the-badge&logoColor=white&labelColor=0c0a24)](https://huggingface.co/Faizan-2419)

<img src="assets/stats.svg" alt="Live GitHub numbers: public repositories, contributions, active days, longest streak" width="100%"/>

</div>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h-about.svg" width="100%" alt="About me"/>
<img src="assets/terminal.svg" width="100%" alt="Profile summary in a terminal: B.Tech CSE undergraduate, AI/ML builder, Jaipur, CGPA 8.21"/>

> **𝗜 𝗯𝘂𝗶𝗹𝗱 𝗔𝗜 𝘁𝗵𝗮𝘁 𝘀𝗵𝗶𝗽𝘀.** I fine-tuned T5-small on SAMSum and served it with FastAPI, built an Agno agent on Groq's gpt-oss-120b, made a real-time pose-based gym coach, and shipped a five-page IPL Power BI report with a score-prediction model.

<img src="assets/h-build.svg" width="100%" alt="What I build"/>
<img src="assets/pillars.svg" width="100%" alt="Four focus areas: AI and ML, generative and agentic AI, vision and audio, data and backend"/>

<img src="assets/h-stack.svg" width="100%" alt="Tech stack"/>
<img src="assets/skills.svg" width="100%" alt="Skills grouped by area. Filled chips are used in projects, dashed chips are learned."/>

<div align="center">
<img src="https://skillicons.dev/icons?i=py,pytorch,sklearn,fastapi,opencv,pandas,numpy,sqlite,supabase,git,github,html,css,js&theme=dark&perline=14" alt="Tool icons"/>
</div>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h-projects.svg" width="100%" alt="Featured projects"/>

<a href="https://github.com/Faizan-2419/snapclass-project"><img src="assets/project-snapclass.svg" width="100%" alt="SnapClass: 128-D dlib face embeddings, teacher approves every match"/></a>

<details>
<summary><b>SnapClass: how it works, and what is honest about it</b></summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1b1645','primaryTextColor':'#f4efff','primaryBorderColor':'#ff4d8d','lineColor':'#ffb347','secondaryColor':'#15113a','tertiaryColor':'#0c0a24','fontFamily':'Space Grotesk, sans-serif'}}}%%
flowchart LR
    A[Classroom photo or audio] --> B{Path}
    B -->|Face| C[dlib 128-D embeddings]
    C --> D[Linear SVM + Euclidean-distance check]
    B -->|Voice| E[Resemblyzer + Librosa]
    D --> F[Teacher reviews every prediction]
    E --> F
    F --> G[(Supabase attendance records)]
```

- Human in the loop: nothing is saved until a teacher approves it
- Face-based student sign-in and QR-code enrollment
- Tested with a small group of 5 to 10 students. **No accuracy figure has been measured yet, so none is claimed.**

[![Source](https://img.shields.io/badge/Source-GitHub-ff4d8d?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/snapclass-project)
[![Live demo](https://img.shields.io/badge/Live-demo-2de2c4?style=for-the-badge&labelColor=0c0a24)](https://snapclass-faizan.streamlit.app/)
</details>

<a href="https://github.com/Faizan-2419/deep-learning-projects/tree/main/sumora_ai"><img src="assets/project-sumora.svg" width="100%" alt="Sumora AI: 60.5M-parameter fine-tuned T5-small dialogue summarizer"/></a>

<details>
<summary><b>Sumora AI: architecture and training facts</b></summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1b1645','primaryTextColor':'#f4efff','primaryBorderColor':'#ffb347','lineColor':'#ff4d8d','secondaryColor':'#15113a','tertiaryColor':'#0c0a24','fontFamily':'Space Grotesk, sans-serif'}}}%%
flowchart LR
    A[4,000 SAMSum dialogues] --> B[Fine-tune T5-small, 6 epochs, Colab]
    B --> C[(Hugging Face Hub, Safetensors)]
    C --> D[FastAPI on Render]
    D --> E[POST /summarize/]
    D --> F[GET /health]
    E --> G[3-page web UI]
```

| Item | Value |
|---|---|
| Base model | T5-small, about 60.5 M parameters |
| Training data | 4,000 sampled SAMSum dialogues, 6 epochs |
| Max input / output | 512 / 150 tokens, beam search with 4 beams |
| API | `POST /summarize/`, `GET /health`, Swagger at `/docs` |

**Honest notes:** ROUGE evaluation is planned and not yet run. Inputs over 512 tokens are truncated. The free-tier host can take a moment to wake up.

[![Source](https://img.shields.io/badge/Source-GitHub-ffb347?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/deep-learning-projects/tree/main/sumora_ai)
[![Live demo](https://img.shields.io/badge/Live-demo-2de2c4?style=for-the-badge&labelColor=0c0a24)](https://sumora-ai-pjj3.onrender.com)
[![Model](https://img.shields.io/badge/Model-Hugging%20Face-ff4d8d?style=for-the-badge&labelColor=0c0a24)](https://huggingface.co/Faizan-2419/sumora-ai-t5-dialogue-summarizer)
</details>

<a href="https://github.com/Faizan-2419/deep-learning-projects/tree/main/YouTube-Video-Analyzer"><img src="assets/project-youtube.svg" width="100%" alt="AI YouTube Video Analyzer: five structured sections per video"/></a>

<details>
<summary><b>AI YouTube Video Analyzer: pipeline and limits</b></summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1b1645','primaryTextColor':'#f4efff','primaryBorderColor':'#2de2c4','lineColor':'#a78bfa','secondaryColor':'#15113a','tertiaryColor':'#0c0a24','fontFamily':'Space Grotesk, sans-serif'}}}%%
flowchart LR
    A[YouTube URL] --> B[YouTubeTools: transcript]
    B --> C[Agno agent, structured instructions]
    C --> D[Groq: openai/gpt-oss-120b]
    D --> E[Title, summary, key points, concepts, takeaways]
```

The agent is told to work **only from the transcript**. `GROQ_API_KEY` comes from environment variables, never from code. It needs captions, long videos can hit context limits, and it is **not** a RAG system.

[![Source](https://img.shields.io/badge/Source-GitHub-2de2c4?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/deep-learning-projects/tree/main/YouTube-Video-Analyzer)
[![Live demo](https://img.shields.io/badge/Live-demo-ff4d8d?style=for-the-badge&labelColor=0c0a24)](https://youtube-video-analyzer-aii.streamlit.app/)
</details>

<a href="https://github.com/Faizan-2419/IPL-Performance-Intelligence"><img src="assets/project-ipl.svg" width="100%" alt="IPL Performance Intelligence: R-squared 0.644 on 237 test matches"/></a>

<details>
<summary><b>IPL Performance Intelligence: DAX rules and model results</b></summary>

Five pages: Executive Overview, Team Performance, Batting Analysis, Bowling Analysis, Score Prediction.

- Batting strike rate **excludes wides**; bowler wickets **exclude run-outs**
- Economy and bowling strike rate use **legal deliveries** and bowler-chargeable extras only
- Net Run Rate is labeled as an **estimate**, not the official figure

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1b1645','primaryTextColor':'#f4efff','primaryBorderColor':'#ffb347','lineColor':'#2de2c4','secondaryColor':'#15113a','tertiaryColor':'#0c0a24','fontFamily':'Space Grotesk, sans-serif'}}}%%
flowchart LR
    A[Ball-by-ball data] --> B[Checkpoints after overs 5 to 19]
    B --> C[8 features + final score target]
    C --> D[HistGradientBoostingRegressor, chronological split]
    D --> E[Predictions exported to CSV]
    E --> F[Power BI Score Prediction page]
```

| Matches | Train / Test | MAE | RMSE | R² |
|:-:|:-:|:-:|:-:|:-:|
| 1,182 | 945 / 237 | 15.83 runs | 21.26 runs | 0.644 |

The dashboard shows saved historical predictions, not live inference. Metrics come from one chronological split.

[![Source](https://img.shields.io/badge/Source-GitHub-ffb347?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/IPL-Performance-Intelligence)
</details>

<a href="https://github.com/Faizan-2419/changi-forecast-prediction"><img src="assets/project-changi.svg" width="100%" alt="Changi Atmosphere: six weather features predict next-day rainfall"/></a>

<details>
<summary><b>Changi Atmosphere: approach and limits</b></summary>

The target is next-day rainfall, built with `shift(-1)`. A Random Forest Regressor uses six features: month, mean / max / min temperature, mean / max wind speed. `train.py` saves the model and feature list with Joblib; the Streamlit app validates inputs and shows descriptive rainfall categories.

This is tabular regression, not a time-series model. An evaluation metric is a planned next step.

[![Source](https://img.shields.io/badge/Source-GitHub-2de2c4?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/changi-forecast-prediction)
[![Live demo](https://img.shields.io/badge/Live-demo-a78bfa?style=for-the-badge&labelColor=0c0a24)](https://changi-atmosphere.streamlit.app)
</details>

<a href="https://github.com/Faizan-2419/AI_GYM_COACH"><img src="assets/project-gym.svg" width="100%" alt="AI Real-Time Gym Coach: five exercises tracked live"/></a>

<details>
<summary><b>AI Real-Time Gym Coach: pipeline and limits</b></summary>

```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#1b1645','primaryTextColor':'#f4efff','primaryBorderColor':'#ff4d8d','lineColor':'#ffb347','secondaryColor':'#15113a','tertiaryColor':'#0c0a24','fontFamily':'Space Grotesk, sans-serif'}}}%%
flowchart LR
    A[WebRTC video] --> B[MediaPipe Pose + OpenCV]
    B --> C[Rule-based joint angles and thresholds]
    C --> D[Rep count + form flags]
    D --> E[Groq gpt-oss-120b coaching cue]
    E --> F[gTTS voice]
    D --> G[(SQLite set history)]
```

Squats, push-ups, biceps curls, shoulder press and lunges, one detector module each. Detection is rule-based, not a trained model. Frame rate and accuracy are not measured yet; the live demo is coming.

[![Source](https://img.shields.io/badge/Source-GitHub-ff4d8d?style=for-the-badge&logo=github&labelColor=0c0a24)](https://github.com/Faizan-2419/AI_GYM_COACH)
</details>

<img src="assets/divider.svg" width="100%" alt=""/>

<img src="assets/h-intel.svg" width="100%" alt="GitHub intelligence"/>

<img src="assets/skyline.svg" width="100%" alt="3D skyline: every real contribution day in the last year is a tower"/>
<img src="assets/snake.svg" width="100%" alt="A snake eating the real contribution heatmap"/>
<img src="assets/languages.svg" width="100%" alt="Language mix across public repositories"/>

<sub>Generated from my public contribution calendar and repository list by <code>scripts/fetch.py</code> and <code>scripts/render.py</code>, refreshed daily by GitHub Actions. Language share is not a skill rating.</sub>

<img src="assets/h-lab.svg" width="100%" alt="Interactive 3D lab"/>

<div align="center">

**[Open the lab](https://faizan-2419.github.io/Faizan-2419/)** · a WebGL site with a draggable neural sphere, a rotatable contribution city (hover a tower for its date and count), and a project constellation you can click through.

</div>

<img src="assets/h-roles.svg" width="100%" alt="Role guide"/>
<img src="assets/role-guide.svg" width="100%" alt="Which projects to read first for each role"/>

<img src="assets/h-edu.svg" width="100%" alt="Education"/>
<img src="assets/education.svg" width="100%" alt="B.Tech CSE at Vivekananda Global University, CGPA 8.21; Intermediate BSEB 72.23%"/>

<img src="assets/h-roadmap.svg" width="100%" alt="Roadmap"/>
<img src="assets/roadmap.svg" width="100%" alt="Shipped work and next steps"/>

<img src="assets/footer.svg" width="100%" alt="Let's build something useful"/>

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white&labelColor=0c0a24)](https://www.linkedin.com/in/faizanur-rahman)
[![Email](https://img.shields.io/badge/Email-Faizan009765%40gmail.com-ffb347?style=for-the-badge&logo=gmail&logoColor=white&labelColor=0c0a24)](mailto:Faizan009765@gmail.com)

</div>
