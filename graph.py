# graph.py
from langgraph.graph import StateGraph, END
from state import OCRState
from agents import (
    preprocessor_agent,
    ocr_agent,
    formatter_agent,
    docx_writer_agent,
)


def should_continue(state: OCRState) -> str:
    """Edge condition: stop the graph early if any agent raised an error."""
    if state.get("error"):
        return "stop"
    return "continue"


def build_graph() -> StateGraph:
    graph = StateGraph(OCRState)

    # Register nodes
    graph.add_node("Preprocessor", preprocessor_agent)
    graph.add_node("OCR",          ocr_agent)
    graph.add_node("Formatter",    formatter_agent)
    graph.add_node("DOCX Writer",  docx_writer_agent)

    # Entry point
    graph.set_entry_point("Preprocessor")

    # Conditional edges — bail out early on errors
    for src, dst in [
        ("Preprocessor", "OCR"),
        ("OCR",          "Formatter"),
        ("Formatter",    "DOCX Writer"),
    ]:
        graph.add_conditional_edges(
            src,
            should_continue,
            {"continue": dst, "stop": END}
        )

    graph.add_edge("DOCX Writer", END)

    return graph.compile()


# Singleton — import this in app.py
ocr_graph = build_graph()