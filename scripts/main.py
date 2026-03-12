import torch
from docling.document_converter import DocumentConverter
from docling_core.types.doc import ImageRefMode
import os, time

print(f"CUDA available: {torch.cuda.is_available()}")

dir = "CS_Spring_2025/syllabi/"
out_dir = "output/"
already_done = []
converter = DocumentConverter()

for file in os.scandir(out_dir): 
    already_done.append(os.path.splitext(file.name)[0])

with os.scandir(dir) as files: 
    for file in files: 
        baseName = os.path.splitext(file.name)[0]
        if baseName not in already_done: 
            start = time.perf_counter()

            result = converter.convert(file.path)
            markdown_output = result.document.export_to_markdown()
            result.document.save_as_markdown(f"output/{baseName}.md", image_mode=ImageRefMode.EMBEDDED)

            runtime = time.perf_counter() - start
            print(f"{file.name} took {runtime} seconds")