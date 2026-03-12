import os, time

dir = "CS_Spring_2025/syllabi/"
out_dir = "output/"

with os.scandir(dir) as files: 
    for file in files: 
        start = time.perf_counter()
        baseName = os.path.splitext(file.name)[0]
        print(f"output/{baseName}.md")