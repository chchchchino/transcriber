# Clinical Note Agentic Auto-Entry - LangGraph & Playwright Server

This directory houses the backend automation agent for the medical transcription and auto-entry system. It leverages **LangGraph** to build a multi-node clinical state machine, and **Playwright** to navigate, fill out, and verify form submissions.

The entire environment, package tracking, and script execution are powered by **`uv`**, the ultra-fast Python package installer and workspace resolver.

---

## 🏗️ Architecture: LangGraph Supersteps

The execution state is governed by a `StateGraph` defined in `graph.py` that processes a messy clinical transcript in two distinct **Supersteps**:

### 1. Superstep 1: Note Generation (`generator.py`)
- **Action**: Transforms natural doctor-patient spoken conversations (or generic inputs) into highly structured clinical data.
- **LLM Engine**: If `GEMINI_API_KEY` is present in your environment, it makes an API call to the official Google Gemini SDK (`google-genai`) with structured JSON Pydantic bindings.
- **Procedural Fallback**: If the API key is not present or a network error occurs, it falls back to a highly realistic clinical generator. It picks one of three outpatient visit templates (Hypertension, Acute Bronchitis, Type 2 Diabetes) that match keywords found in your transcript. This guarantees 100% execution reliability out-of-the-box.

### 2. Superstep 2: Playwright Auto-Entry (`automator.py`)
- **Action**: Launches a Chromium browser instance via Playwright, navigates to the Angular EHR portal, and enters the structured clinical data into the corresponding input fields.
- **Visual Presentation**: Runs in **headed mode** by default with a realistic typing/interaction delay (`slow_mo=150`) so you can visually watch the agent type out vitals, select gender options, and write clinical narrative fields.
- **DOM Verification**: After clicking submit, the agent intercepts the success notification card and reads the raw text contents of the rendered `#submittedJson` element from the DOM. It parses this text back to a Python dictionary and verifies it matches the generated inputs before closing the browser.

---

## 🛠️ Codebase Structure

- `pyproject.toml`: The modern project configuration file containing all package locks managed by `uv`.
- `schema.py`: Defines the `MedicalVisitForm` Pydantic model (which perfectly mirrors the Angular Reactive form constraints) and the `MedicalVisitState` TypedDict for graph tracking.
- `generator.py`: Houses the Gemini structured LLM prompt configurations and the mock outpatient SOAP narratives.
- `automator.py`: Implements the Playwright web browser driver and input actions.
- `graph.py`: Compiles the nodes, transition edges, and linear flow of the LangGraph state machine.
- `main.py`: Command-line interface containing a sample doctor-patient spoken voice transcript to test end-to-end integration.

---

## 🚀 Execution & CLI Guide

Ensure the Angular web app (`client`) is currently running on `http://localhost:4200/` in the background.

### Run standard demonstration
Invokes the workflow using the built-in doctor-patient conversation (Arthur Dent with a dry cough):
```bash
uv run main.py
```

### Run in headless mode
Performs all package executions and form submissions silently in the background (no visible browser window):
```bash
uv run main.py --headless
```

### Run on a custom clinical transcript text file
```bash
uv run main.py --transcript-file /path/to/my_transcript.txt
```

### Use Gemini AI note generation
To enable genuine LLM transcription, export your Gemini API key:
```bash
export GEMINI_API_KEY="your-gemini-api-key"
uv run main.py
```
