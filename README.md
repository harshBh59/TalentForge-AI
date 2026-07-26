# TalentForge AI

AI Career Intelligence & Placement Readiness Platform — a Streamlit app
that helps candidates prep for job placement (resume scoring, mock
interviews, on-camera presence, speaking delivery, coding practice) and
gives recruiters AI-ranked candidate matching, all powered by **local,
open-source models** (no external API calls).

## Setup

```bash
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
python -m spacy download en_core_web_sm

streamlit run app.py
```

The first time each AI feature runs, its model weights (HuggingFace,
sentence-transformers, FER, Whisper) will download to a local cache.
After that, everything runs fully offline.

## Project structure

```
TalentForge-AI/
├── app.py                 # Entry point: page config, auth sidebar, home page
├── config.py               # Paths, model names, constants, question bank
├── database.py              # SQLite schema + all CRUD functions
├── auth.py                  # Register/login/logout, session helpers
├── requirements.txt
│
├── pages/
│   ├── Profile.py            # Edit profile, snapshot of activity
│   ├── Resume.py              # Upload/parse/score resume
│   ├── ResumeBuilder.py        # Build a resume from scratch, export .docx
│   ├── Interview.py           # Mock interview Q&A with scoring
│   ├── Emotion.py             # Webcam facial emotion check
│   ├── Voice.py                # Audio upload → transcript + delivery analysis
│   ├── Recruter.py             # Post jobs, view/rank candidates
│   ├── Dashboard.py            # Candidate progress charts
│   ├── Analytics.py            # Recruiter hiring funnel analytics
│   └── coding.py                # Sandboxed coding practice problems
│
├── nlp/
│   ├── resume_parser.py         # spaCy-based contact/skill/section extraction
│   └── interview_qa.py           # Sentiment + relevance scoring for answers
│
├── ml/
│   ├── resume_scorer.py          # Rule-based, explainable resume scoring
│   └── job_matcher.py             # sentence-transformers resume↔job matching
│
├── vision/
│   └── emotion_detector.py        # FER-based facial emotion detection
│
├── speech/
│   ├── speech_to_text.py           # Local Whisper transcription
│   └── voice_analysis.py            # Pace / filler-word analysis
│
└── utils/
    ├── helpers.py                   # PDF/DOCX/TXT text extraction
    ├── resume_doc_builder.py         # Generates .docx resumes from Resume Builder form data
    └── validators.py                 # Email/username/password validation
```

## Notes & known limitations (scaffold-level)

- **Relevance scoring** in `interview_qa.py` is a keyword-overlap heuristic,
  not a semantic model — swap in `sentence-transformers` similarity (see
  `job_matcher.py` for the pattern) for stronger scoring.
- **Coding sandbox** in `coding.py` runs code in a subprocess with a
  timeout but no OS-level sandboxing (no seccomp/containers) — fine for a
  local practice tool, not for hosting untrusted code publicly.
- **Recruiter matching** re-inserts an `applications` row each time you
  run matching, which can create duplicates over multiple runs — add an
  upsert (`ON CONFLICT`) if you want idempotent re-ranking.
- Passwords are hashed with `bcrypt`; there's no email verification or
  password-reset flow yet.
