Hi, I'm Cagan. I study econometrics in Amsterdam and I like building things with machine learning.

Right now I'm doing the Pre-Master's in Econometrics at the University of Amsterdam, and I'm a researcher on the commodities desk at Prometheus Capital, a student-run investment fund. Most of my free time goes into Turkish speech recognition.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="profile-3d-contrib/profile-night-green.svg">
  <img alt="3D contribution calendar" src="profile-3d-contrib/profile-green.svg">
</picture>

### What I'm working on now

**turkish-sa-asr**: Turkish speech recognition. I fine-tuned whisper-large-v3 into two models on Hugging Face, [Kashgari](https://huggingface.co/turkish-sa-asr/kashgari-large-v1.0) for research and [Bitig](https://huggingface.co/turkish-sa-asr/bitig-large-v1.0) under Apache-2.0. On the FLEURS Turkish test set, Kashgari gets 4.53% WER against 6.05% for whisper-large-v3, ahead of the nine other open models I tested and Speechmatics. On boards run by others, they are first and third of 33 on TurkASR-Bench, and Kashgari is currently the top open model on COSMOS's real phone calls. I trained them in three weeks on Kaggle's free GPUs and TPUs, and they have 600+ downloads as of early December 2026. The code stays private until I release it.

### Some things I've built

- **[OptPrep](https://coflazo.github.io/optprep/)** ([repo](https://github.com/Coflazo/optprep)): free practice for the Optiver online assessment, with the seven tasks on their real timers and nine Zap-N games. A C++ engine re-checks all 3,094 generated questions, and every wrong answer explains the mistake behind it. Runs offline with `npx optprep`. JavaScript, C++, Python.
- **[Phone Memory Slider](https://github.com/Coflazo/phone-memory-slider)**: cleans up your camera roll without your photos leaving your own devices. A model trained on your favourites ranks duplicates, screenshots and blurry shots, you swipe to decide, and anything you drop goes to Android's recoverable trash. It needs no account and no cloud. Still in beta. C++23, Qt, Kotlin.
- **[Liminal](https://github.com/foxymadeit/medpark-challenge)**: meeting minutes in Romanian, Russian and English for Medpark, Moldova's largest private hospital, from meetings that switch language mid-sentence, on a server with no internet connection. We were a team of five and I worked on the AI/ML and the backend; we placed 2nd in the DeepTech GigaHack 2026 HealthTech track. Python.
- **[ML Factory](https://github.com/AtillaErsezen/Baklava/tree/supabase-results-store-parked)**: give it a CSV and a target column, and an agent finds a model for you. It runs 33 statistical checks, ranks about 3,000 pipelines, and confirms the winner on 10 paired folds against a holdout locked before anything runs. Built for the Accel Hackathon. Python.
- **[CamToParkingSlot](https://github.com/Coflazo/CamToParkingSlot)**: finds parking that fits your car. It matches RDW vehicle dimensions against Amsterdam's 210,247 surveyed bays and reads 69 live street cameras for free spaces. Python, C++.
- **[VC-Alpha-Signal-Finder](https://github.com/Coflazo/VC-Alpha-Signal-Finder)**: helps screen early-stage startups. It reads seven public sources, builds a file on the founders and the company, and scores them against a thesis written in plain English, with the evidence attached. A browser extension sends the page you are reading to it. Python.

### Competitions

| When | Event | Result |
|---|---|---|
| Sep 2026 | DeepTech GigaHack 2026, HealthTech track | 2nd place ([Liminal](https://github.com/foxymadeit/medpark-challenge)) |
| Apr 2026 | AI020 Gov Tech Hackathon | Winner ([congressmAIn](https://github.com/Coflazo/congressmAIn)) |
| Mar 2026 | ML6 Enterprise AI Hackathon | Winner, team lead |
| Feb 2026 | ING Global Hackathon, Student Track | Winner, team lead |
| Feb 2026 | Polderr Heavy Machinery Hackathon | Winner (SiteMarshall) |
| Dec 2025 | MarktLink M&A case competition | 1st place |
| Oct 2025 | Picnic Technologies case competition | 1st place |
| Nov 2024 | Henkel business case, Sefa Career Week | 2nd place |

### Smaller projects

[Lou](https://github.com/Coflazo/Lou) (checks contract clauses against a playbook; START Munich hackathon, Siemens track) · [Was-Liberation-a-Delusion](https://github.com/Coflazo/Was-Liberation-a-Delusion) (my BSc thesis, a gravity model of the 2025 US tariffs, with the code to replicate it) · [Octant-AI](https://github.com/Coflazo/Octant-AI) (turns an investment thesis into a financial model and a research report) · [calibrcv-cli](https://github.com/Coflazo/calibrcv-cli) (offline resume optimizer with LaTeX output) · [Portfolio-Manager](https://github.com/Coflazo/Portfolio-Manager) (trades only when five models agree and a risk check passes; work in progress) · [TCDD-Koltuk-Bul](https://github.com/Coflazo/TCDD-Koltuk-Bul) (catches freed-up seats on sold-out Turkish State Railways trains) · [mental-math-forge](https://github.com/Coflazo/mental-math-forge) (mental arithmetic trainer) · [neilization](https://github.com/Coflazo/neilization) (Claude skill for writing about science for the public)

You can reach me on [LinkedIn](https://www.linkedin.com/in/cagan-oflazoglu).
