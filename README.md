# OCR Multi-Agent System

A multi-agent document intelligence pipeline that extracts text from images and exports it as a formatted Word document. Built with **LangGraph**, **EasyOCR**, and **Streamlit**.

---

## Demo

Upload any scanned document or image → the pipeline runs four specialized AI agents in sequence → download a structured `.docx` file.

---

## Architecture

The system is orchestrated by a **LangGraph** state graph. Each node is an independent agent with a single responsibility:

```
Image Upload
    │
    ▼
┌─────────────────┐
│  Preprocessor   │  Grayscale → Gaussian Blur → Adaptive Threshold
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│      OCR        │  EasyOCR text detection (confidence ≥ 0.5)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   Formatter     │  Bounding-box alignment inference + paragraph grouping
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   DOCX Writer   │  Writes structured paragraphs to .docx
└─────────────────┘
         │
         ▼
    Download DOCX
```

The graph uses **conditional edges** — if any agent encounters an error, execution stops immediately and the error is surfaced in the UI.

---

## Agents

| Agent | File | Description |
|---|---|---|
| **Preprocessor** | `agents.py` | Loads the image with OpenCV, converts to grayscale, applies Gaussian blur and adaptive thresholding |
| **OCR** | `agents.py` | Runs EasyOCR on the original image, filters results below 0.5 confidence |
| **Formatter** | `agents.py` | Infers LEFT/CENTER/RIGHT alignment from bounding box positions, groups lines into paragraphs based on vertical proximity |
| **DOCX Writer** | `agents.py` | Converts structured paragraph dicts into a `.docx` file using python-docx |

---

## Project Structure

```
.
├── app.py              # Streamlit UI
├── graph.py            # LangGraph pipeline definition
├── agents.py           # All four agent functions
├── state.py            # Shared OCRState TypedDict
├── requirements.txt    # Python dependencies
└── README.md
```

---

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ocr-multi-agent.git
cd ocr-multi-agent
```

### 2. Create a virtual environment

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

> **Note:** EasyOCR will download its language models (~100 MB) on first run.

### 4. Run the app

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## Usage

1. Upload a `.png`, `.jpg`, or `.jpeg` image of a document
2. Set an output filename (default: `output.docx`)
3. Click **Run AI Pipeline**
4. Watch the pipeline progress in real time
5. Download the generated `.docx` when complete

---

## Dependencies

| Package | Purpose |
|---|---|
| `streamlit` | Web UI |
| `langgraph` | Agent orchestration / state graph |
| `easyocr` | OCR engine |
| `opencv-python` | Image preprocessing |
| `Pillow` | Image I/O |
| `python-docx` | Word document generation |

---

## Team

| Student ID |
|---|
| 22I-0613 |
| 22I-0599 |
| 22I-0549 |

---

## License

This project was developed as part of a university course (PPIT). All rights reserved by the authors.
