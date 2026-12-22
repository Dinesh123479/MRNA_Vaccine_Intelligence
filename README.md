# mRNA Vaccine Clinical Intelligence Platform

## AI-Powered Clinical Research and Safety Intelligence

## Project Overview

The Modern mRNA Vaccine Clinical Safety and Dosage Intelligence Platform is an AI-powered educational research prototype designed to explore synthetic patient data, biomarker categories, medical history, vaccine reference information, machine learning, and AI-assisted research summaries.

The platform combines a React frontend, FastAPI backend, machine learning algorithms, Retrieval-Augmented Generation (RAG), and a locally running Gemma language model.

**Important:** This is an educational research prototype. It is not a medical decision-making system and does not provide diagnosis, personalized vaccine dosage recommendations, or clinical risk assessments.

---

## Project Objectives

- Analyze synthetic patient research records.
- Explore biomarker category distributions.
- Summarize medical history categories.
- Perform exploratory machine learning analysis.
- Retrieve relevant information from educational research documents.
- Generate AI-assisted research summaries.
- Display vaccine regulatory reference entries.
- Generate consolidated research reports in PDF format.

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| FastAPI | Backend API development |
| React.js | Frontend development |
| Vite | Frontend development server |
| JavaScript | Frontend functionality |
| Pandas | Dataset processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| TF-IDF | Text feature extraction |
| K-Means | Exploratory text clustering |
| Ollama | Local AI model execution |
| Gemma 3:1B | AI research summarization |
| RAG | Research document retrieval |
| CSS | User interface styling |

---

## System Architecture

```text
                    USER
                      |
                      v
               REACT FRONTEND
                    (Vite)
                      |
                      v
                FASTAPI BACKEND
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       DATASET    MACHINE      RAG ENGINE
       ANALYSIS   LEARNING         |
          |           |            v
          |           |        RESEARCH
          |           |        DOCUMENTS
          |           |            |
          |           |            v
          |           |         GEMMA AI
          |           |         (OLLAMA)
          |           |            |
          +-----------+------------+
                      |
                      v
               RESEARCH RESULTS
                      |
                      v
                  PDF REPORT
```

---

## Application Screenshots

### Dashboard

![Dashboard Screenshot](screenshots/dashboard.png)

---

## Main Features

### 1. Patient Data Analysis

Displays fictional patient research records and their available categories.

### 2. Biomarker Analysis

Explores the distribution of synthetic biomarker categories.

### 3. Medical History Analysis

Displays medical history categories and dataset statistics.

### 4. Dosage Reference Intelligence

Displays regulatory reference entries for educational lookup.

### 5. Machine Learning Analysis

Uses TF-IDF and K-Means to group research observations based on text similarity.

### 6. AI Research Document Search

Uses Retrieval-Augmented Generation to retrieve relevant passages from local educational documents.

### 7. AI Research Summary

Uses Gemma 3:1B through Ollama to generate educational summaries based on retrieved information.

### 8. Evidence Verification

Displays retrieved sources and explains evidence limitations.

### 9. Research Report Generator

Combines available platform analysis and AI-generated summaries into a professionally formatted printable PDF report.

---

## Project Structure

```text
MRNA_Vaccine_Intelligence/
|
|-- frontend/
|   |-- src/
|   |   |-- App.jsx
|   |   |-- App.css
|   |   |-- RagSearch.jsx
|   |   |-- EvidenceVerification.jsx
|   |   |-- ReportGenerator.jsx
|   |
|   |-- public/
|   |-- package.json
|   |-- vite.config.js
|
|-- backend/
|   |-- main.py
|   |-- ai/
|   |   |-- ml_engine.py
|   |   |-- rag_engine.py
|   |   |-- llm_engine.py
|   |-- routes/
|   |-- services/
|
|-- data/
|   |-- synthetic_patients.csv
|   |-- dosage_references.csv
|
|-- documents/
|   |-- vaccine_safety_notes.txt
|
|-- reports/
|   |-- screenshots/
|       |-- dashboard.png
|
|-- tests/
|
|-- README.md
```

---

## Installation and Setup

### Prerequisites

- Python 3.13
- Node.js and npm
- Visual Studio Code
- Ollama

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd MRNA_Vaccine_Intelligence
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with your actual GitHub repository URL.

### Step 2: Create Python Virtual Environment

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install Backend Dependencies

```powershell
python -m pip install fastapi uvicorn pandas numpy scikit-learn sqlalchemy "psycopg[binary]" python-dotenv
```

### Step 4: Start the Backend

Run from the main project directory:

```powershell
uvicorn main:app --reload --app-dir backend
```

Backend URL: `http://127.0.0.1:8000`

API Documentation: `http://127.0.0.1:8000/docs`

### Step 5: Install Frontend Dependencies

Open another terminal:

```powershell
cd frontend
npm install
```

### Step 6: Start Frontend

```powershell
npm run dev
```

Frontend URL: `http://localhost:5173`

### Step 7: Start Local AI Model

Make sure Ollama is installed and Gemma is available.

```powershell
ollama run gemma3:1b
```

The backend uses the local Ollama API for AI-generated research summaries.

---

## Machine Learning Methodology

### TF-IDF (Term Frequency-Inverse Document Frequency)

Converts research observation text into numerical features that can be processed by machine learning algorithms.

### K-Means Clustering

Groups similar research observations based on their text features.

These groups represent exploratory text similarity only. They do not represent clinical risk categories, medical predictions, or causation.

---

## AI and RAG Methodology

The Retrieval-Augmented Generation module retrieves relevant text passages from local educational documents.

The retrieved passages are supplied to the Gemma language model through Ollama.

The model generates an educational research summary based on the retrieved information.

The AI component is instructed not to:

- Invent unsupported facts.
- Diagnose patients.
- Recommend personalized vaccine doses.
- Present reported events as proven causation.

---

## Limitations and Responsible AI

- All patient records are synthetic.
- Biomarker categories are fictional labels, not measured clinical values.
- Machine learning results are exploratory.
- Text similarity does not establish medical accuracy.
- AI-generated summaries can contain errors.
- Educational research documents are not independently verified clinical references.
- Regulatory dosage entries require verification against current official product-specific documents.
- Reported adverse events do not independently establish causation.

This platform must not be used to make clinical decisions.

---

## Expected Outcomes

The completed prototype demonstrates:

- Full-stack web application development.
- REST API integration.
- Synthetic healthcare dataset analysis.
- Machine learning implementation.
- Retrieval-Augmented Generation.
- Local Large Language Model integration.
- Evidence-aware AI summarization.
- Automated research report generation.

---

## Future Enhancements

- Integration of verified official regulatory documents.
- Improved source verification and document management.
- Expanded automated testing.
- More detailed research analytics.
- Enhanced report export and visualization.
- Improved evidence traceability.

---

## Conclusion

The mRNA Vaccine Clinical Intelligence Platform demonstrates how full-stack development, machine learning, document retrieval, and locally executed AI can be combined to support educational clinical research exploration.

The project emphasizes transparency, evidence limitations, and responsible AI usage.

---

**Project Type:** Academic / Educational Research Prototype

**Project Name:** Modern mRNA Vaccine Clinical Safety and Dosage Intelligence Platform