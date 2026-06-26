# agents.py
import cv2
import easyocr
from state import OCRState
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH


# ─────────────────────────────────────────────
# Agent 1 — Preprocessor
# ─────────────────────────────────────────────
def preprocessor_agent(state: OCRState) -> OCRState:
    """Reads the image, converts to grayscale, applies blur + adaptive threshold."""
    log = state.get("agent_log", [])
    try:
        image = cv2.imread(state["image_path"])
        if image is None:
            return {**state, "error": "Could not read image file.", "agent_log": log + ["❌ Preprocessor: failed to load image"]}

        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        blur = cv2.GaussianBlur(gray, (5, 5), 0)
        thresh = cv2.adaptiveThreshold(
            blur, 255,
            cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
            cv2.THRESH_BINARY, 11, 2
        )
        page_width = image.shape[1]

        return {
            **state,
            "preprocessed_image": thresh,
            "page_width": page_width,
            "agent_log": log + [f"✅ Preprocessor: image loaded ({page_width}px wide), threshold applied"]
        }
    except Exception as e:
        return {**state, "error": str(e), "agent_log": log + [f"❌ Preprocessor: {e}"]}


# ─────────────────────────────────────────────
# Agent 2 — OCR
# ─────────────────────────────────────────────
def ocr_agent(state: OCRState) -> OCRState:
    """Runs EasyOCR on the original image path and filters low-confidence results."""
    log = state.get("agent_log", [])
    if state.get("error"):
        return state
    try:
        reader = easyocr.Reader(['en'], gpu=False)
        results = reader.readtext(state["image_path"])

        # Filter by confidence threshold
        filtered = [(bbox, text, conf) for bbox, text, conf in results if conf >= 0.5]

        return {
            **state,
            "ocr_results": filtered,
            "agent_log": log + [f"✅ OCR: detected {len(filtered)} text regions (conf ≥ 0.5)"]
        }
    except Exception as e:
        return {**state, "error": str(e), "agent_log": log + [f"❌ OCR: {e}"]}


# ─────────────────────────────────────────────
# Agent 3 — Formatter
# ─────────────────────────────────────────────
def formatter_agent(state: OCRState) -> OCRState:
    """
    Converts raw OCR results into structured paragraph dicts.
    Uses bounding-box x-position + page_width to infer LEFT / CENTER / RIGHT alignment.
    Groups consecutive lines that are vertically close into the same paragraph.
    """
    log = state.get("agent_log", [])
    if state.get("error"):
        return state
    try:
        results = state["ocr_results"]
        page_width = state["page_width"] or 800
        mode = state.get("mode", "printed")

        LINE_GAP_THRESHOLD = 30   # px — lines closer than this → same paragraph

        paragraphs = []
        current_para_lines = []
        prev_bottom_y = None

        for bbox, text, conf in results:
            # bbox: [[x1,y1],[x2,y1],[x2,y2],[x1,y2]]
            x1 = bbox[0][0]
            x2 = bbox[1][0]
            y_top = bbox[0][1]
            y_bottom = bbox[2][1]
            width = x2 - x1
            center_x = x1 + width / 2

            # Alignment
            if center_x < page_width * 0.38:
                alignment = "LEFT"
            elif center_x > page_width * 0.62:
                alignment = "RIGHT"
            else:
                alignment = "CENTER"

            # Bold heuristic: tall text blocks
            height = y_bottom - y_top
            is_bold = height > 25 and mode == "printed"

            word_entry = {"text": text, "bold": is_bold, "italic": False}

            # New paragraph if vertical gap is large
            if prev_bottom_y is not None and (y_top - prev_bottom_y) > LINE_GAP_THRESHOLD:
                if current_para_lines:
                    paragraphs.append({
                        "alignment": alignment,
                        "lines": current_para_lines
                    })
                    current_para_lines = []

            current_para_lines.append([word_entry])
            prev_bottom_y = y_bottom

        # Flush last paragraph
        if current_para_lines:
            paragraphs.append({"alignment": "LEFT", "lines": current_para_lines})

        return {
            **state,
            "paragraphs": paragraphs,
            "agent_log": log + [f"✅ Formatter: structured {len(paragraphs)} paragraph(s)"]
        }
    except Exception as e:
        return {**state, "error": str(e), "agent_log": log + [f"❌ Formatter: {e}"]}


# ─────────────────────────────────────────────
# Agent 4 — DOCX Writer
# ─────────────────────────────────────────────
def docx_writer_agent(state: OCRState) -> OCRState:
    """Writes the structured paragraphs into a .docx file."""
    log = state.get("agent_log", [])
    if state.get("error"):
        return state
    try:
        paragraphs = state["paragraphs"]
        output_path = state["output_path"]

        doc = Document()

        align_map = {
            "CENTER": WD_ALIGN_PARAGRAPH.CENTER,
            "RIGHT":  WD_ALIGN_PARAGRAPH.RIGHT,
            "LEFT":   WD_ALIGN_PARAGRAPH.LEFT,
        }

        for para in paragraphs:
            p = doc.add_paragraph()
            p.alignment = align_map.get(para["alignment"], WD_ALIGN_PARAGRAPH.LEFT)

            for line_index, line in enumerate(para["lines"]):
                if line_index > 0:
                    p.add_run().add_break()
                for word in line:
                    run = p.add_run(word["text"] + " ")
                    run.bold = word["bold"]
                    run.italic = word["italic"]

        doc.save(output_path)

        return {
            **state,
            "docx_saved": True,
            "agent_log": log + [f"✅ DOCX Writer: saved → {output_path}"]
        }
    except Exception as e:
        return {**state, "error": str(e), "docx_saved": False, "agent_log": log + [f"❌ DOCX Writer: {e}"]}