# visualize_graph.py
from graph import ocr_graph

# Save as PNG
png_bytes = ocr_graph.get_graph().draw_mermaid_png()
with open("graph.png", "wb") as f:
    f.write(png_bytes)

print("✅ Saved as graph.png")