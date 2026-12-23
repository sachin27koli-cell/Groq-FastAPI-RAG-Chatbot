from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch

pdf = SimpleDocTemplate(
    "data/sample_document.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
content = []

title = Paragraph(
    "Generative AI and Backend Development",
    styles["Title"]
)
content.append(title)
content.append(Spacer(1, 0.3 * inch))

sections = [
    ("1. Generative AI", "Generative AI creates new content such as text, images, audio, video, and code."),
    ("2. LangChain", "LangChain is a framework for developing applications powered by Large Language Models."),
    ("3. Embeddings", "Embeddings convert text into numerical vectors that represent semantic meaning."),
    ("4. Retrieval-Augmented Generation", "RAG retrieves relevant information from documents and uses it as context for an LLM."),
    ("5. FAISS", "FAISS is a library used for efficient similarity search and vector storage."),
    ("6. FastAPI", "FastAPI is a Python framework for building fast and reliable REST APIs."),
    ("7. Groq", "Groq provides fast inference for Large Language Models through its API.")
]

for heading, description in sections:
    content.append(Paragraph(heading, styles["Heading2"]))
    content.append(Paragraph(description, styles["BodyText"]))
    content.append(Spacer(1, 0.2 * inch))

pdf.build(content)

print("PDF created successfully: data/sample_document.pdf")