from src.ingestion.pdf_loader import load_pdf

pdf_path = "data/raw_pdfs/sample.pdf"
elements = load_pdf(pdf_path)
print(f"Ingested {len(elements)} elements")
