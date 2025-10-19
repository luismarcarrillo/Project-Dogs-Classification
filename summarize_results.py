#!/usr/bin/env python3
import re
from pathlib import Path

SETS = [("pet_images", "pet-images"), ("uploaded_images", "uploaded-images")]
METRICS = [
    ("Pct Match:", "Pct Match"),
    ("Pct Corr DOG:", "Pct Corr DOG"),
    ("Pct Corr BREED:", "Pct Corr BREED"),
    ("Pct Corr NOTDOG:", "Pct Corr NOTDOG"),
]

def parse_file(fp: Path):
    text = fp.read_text(errors="ignore")
    out = {}
    for needle, col in METRICS:
        m = re.search(rf"{re.escape(needle)}\s*([0-9]+(?:\.[0-9]+)?)", text)
        out[col] = f"{float(m.group(1)):.1f}" if m else ""
    return out

def model_from(name: str):
    n = name.lower()
    if "resnet" in n: return "ResNet"
    if "alexnet" in n: return "AlexNet"
    if "vgg" in n:    return "VGG"
    return name

def make_table(rows, title):
    head = (f"### {title}\n\n"
            "| CNN Model Architecture | % Not-a-Dog Correct | % Dogs Correct | % Breeds Correct | % Match Labels |\n"
            "|---|---:|---:|---:|---:|\n")
    body = ""
    for model, m in rows:
        body += f"| {model} | {m['Pct Corr NOTDOG']}% | {m['Pct Corr DOG']}% | {m['Pct Corr BREED']}% | {m['Pct Match']}% |\n"
    return head + body + "\n"

def main():
    root = Path("results"); md = []
    for subdir, suffix in SETS:
        files = sorted((root / subdir).glob(f"*{suffix}.txt"))
        rows = [(model_from(f.name), parse_file(f)) for f in files]
        title = "Final Results (pet_images)" if subdir == "pet_images" else "Uploaded Images – Results"
        md.append(make_table(rows, title))
    out = (root / "SUMMARY.md"); out.write_text("\n".join(md))
    print(f"\nSummary written to {out}\n")

if __name__ == "__main__":
    main()
