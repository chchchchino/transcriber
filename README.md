# Medical Transcript Auto-Entry Assistant (EHR Automation POC)

This project is a high-fidelity proof-of-concept (POC) application designed to automate the work of medical assistants in clinical offices. 

Currently, medical notes taken during an appointment are transcribed, and the medical assistant must manually enter those details into the correct fields of the Electronic Health Record (EHR) web portal. This POC demonstrates how an **AI agent running in LangGraph supersteps** can automatically parse unstructured doctor-patient spoken conversations (vitals, diagnoses, and SOAP narratives) and **automate EHR form entry using Playwright**.

---

## 🏗️ System Architecture

```mermaid
graph TD
    A[Unstructured Spoken Transcript] -->|Input to LangGraph| B[Superstep 1: Note Generation Node]
    B -->|Gemini LLM / Procedural Fallback| C(Structured JSON Pydantic Model)
    C -->|Input to Playwright Node| D[Superstep 2: Form Auto-Entry Node]
    D -->|Launches headed browser & types| E[Angular Portal: Clinical Visit Form]
    E -->|Validates and Submits| F[Angular Portal: Success Panel & JSON DOM Display]
    F -->|Intercepts and parses JSON text| D
    D -->|Verifies exact field matches| G[E2E Success Output]
```

The workspace is divided into two primary subdirectories:
- **`client/`**: An Angular 17+ single-page clinical portal styled with Bootstrap 5. It features reactive form validations, standard vital bounds checking, and a developer-friendly success panel rendering submitted payloads in real-time.
- **`server/`**: A Python-based agentic backend governed by a LangGraph StateGraph, managed by **`uv`**. It transforms clinical voice transcripts into validated Pydantic structures (using Google's Gemini SDK or high-quality procedural outpatient cases) and automates Chromium using Playwright to complete the form entry.

---

## 🛠️ System Prerequisites

Ensure you have the following installed on your local machine:
1. **Node.js** (v18.0 or newer)
2. **Python** (3.11 or newer)
3. **`uv`** (fast Rust-based package manager)
   - *If not installed, get it via:* `curl -LsSf https://astral.sh/uv/install.sh | sh` (or `brew install uv` on macOS)

---

## 🚀 Quickstart Guide

Follow these simple steps to run the end-to-end clinical entry demonstration:

### Step 1: Launch the Angular EHR Portal
Open a terminal window and navigate to the `client` directory:
```bash
cd client
npm install
npm run start
```
This boots the Angular development server on [http://localhost:4200/](http://localhost:4200/). Open the URL in your browser to inspect the clean Bootstrap clinic form.

### Step 2: Launch the LangGraph Auto-Entry Agent
Open a *second* terminal window and navigate to the `server` directory:
```bash
cd server
```

The server packages are managed by `uv`. Simply run the compiled agent script:
```bash
uv run main.py
```

*Note: Playwright will automatically boot up a visible Chromium browser window, navigate to the active Angular portal, automatically type into every vitals box, select dropdown values, write out the SOAP narratives, and submit! You can sit back and watch the agent type in real-time.*

---

## 🧪 Advanced Configurations & Customization

### Run headlessly
If you do not want the browser window to open and instead want the auto-entry to complete silently in the background:
```bash
uv run main.py --headless
```

### Test custom clinical transcripts
You can feed any clinical transcript file directly to the agent:
```bash
uv run main.py --transcript-file /path/to/my_transcript.txt
```

### Enable Gemini AI structured note generation
To enable active AI transcription using Gemini models, export your Gemini API key before running the script:
```bash
export GEMINI_API_KEY="your-gemini-api-key-here"
uv run main.py
```
*(If no API key is set, the generator gracefully falls back to highly detailed mock clinical narratives to ensure the entire flow is instantly runnable).*
