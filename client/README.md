# Clinical Visit Assistant - EHR Form Client

This directory contains the Angular single-page client application providing a modern, grid-based clinical visit note entry portal for medical assistants.

## 🌟 Key Features

- **Clinical SOAP Formatting**: Input fields are organized into four intuitive clinical areas: Demographics, Visit Info, Vitals, and Narrative SOAP notes (Subjective, Objective, Assessment, Plan).
- **Modern Clinical Aesthetics**: Built with Bootstrap 5 and the high-legibility **Inter** Google Font for excellent readability in clinical environments.
- **Reactive Validations**: Real-time visual invalid indicators (red borders and helpful invalid feedback text) when inputs are out of bounds or left empty.
- **Developer Auto-Entry Dashboard**: A sticky sidebar panel that displays a success confirmation toast upon form submission, alongside a real-time rendered JSON representation of the submitted model (`id="submittedJson"`). This allows Playwright automation agents to quickly extract and verify entered data.

---

## 🛠️ Project Structure

Key files to explore:
- `src/app/app.component.ts`: Implements the `ReactiveFormsModule` form controller, validation bounds (e.g. valid range of vital sign inputs), and submission handler.
- `src/app/app.component.html`: Renders the layout grid, grouping input categories into visual cards, linking input elements to their reactive control bindings, and mapping explicit IDs (`id="patientName"`, `id="bpSystolic"`, etc.) for seamless playwright selectors.
- `src/styles.css`: Sets up global clinical style overrides, including body background grids, rounded card borders, and imports Bootstrap and Bootstrap Icons.

---

## 🚀 Execution & Command Reference

Before starting, ensure you have ran `npm install` inside this directory (done automatically during initial setup).

### Start the Development Server
Runs the web app locally on port `4200`:
```bash
npm run start
```
Once active, navigate your browser to [http://localhost:4200/](http://localhost:4200/).

### Build for Production
Generates optimized, production-ready static assets under `dist/client/`:
```bash
npm run build
```

### Reset Form States
The form can be cleared at any time by clicking the "Clear Form" button at the bottom of the screen, or clicking "Enter Another Record" in the success panel.
