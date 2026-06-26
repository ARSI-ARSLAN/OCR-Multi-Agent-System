# state.py
from typing import TypedDict, Optional, List, Dict, Any
 
 
class OCRState(TypedDict):
    # Input
    image_path: str
    output_path: str
    mode: str
 
    # Agent outputs
    preprocessed_image: Optional[Any]       # numpy array from cv2
    page_width: Optional[int]
    ocr_results: Optional[List[tuple]]      # [(bbox, text, conf), ...]
    paragraphs: Optional[List[Dict]]        # structured paragraph dicts
    docx_saved: Optional[bool]
 
    # Metadata / tracing
    agent_log: List[str]
    error: Optional[str]