import torch
import os
import time
from docling.document_converter import DocumentConverter, PdfFormatOption
from docling.datamodel.base_models import InputFormat
from docling.datamodel.pipeline_options import PdfPipelineOptions, EasyOcrOptions
from docling_core.types.doc import ImageRefMode

print(f"CUDA available: {torch.cuda.is_available()}")

pipeline_options = PdfPipelineOptions()
pipeline_options.generate_picture_images = True
pipeline_options.ocr_options = EasyOcrOptions(use_gpu=True)

converter = DocumentConverter(
    format_options={
        InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
    }
)

dir_path = "CS_Spring_2025/syllabi/"
out_dir = "output_v2/"
already_done = []

for file in os.scandir(out_dir): 
    already_done.append(os.path.splitext(file.name)[0])

with os.scandir(dir_path) as files: 
    for file in files: 
        baseName = os.path.splitext(file.name)[0]
        if baseName not in already_done and file.name.endswith(".pdf"): 
            start = time.perf_counter()

            result = converter.convert(file.path)
            result.document.save_as_markdown(f"{out_dir}{baseName}.md", image_mode=ImageRefMode.EMBEDDED)

            runtime = time.perf_counter() - start
            print(f"{file.name} took {runtime:.2f} seconds")