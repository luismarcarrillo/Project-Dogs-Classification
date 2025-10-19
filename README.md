# 🧠 Project: Pet Image Classification with Convolutional Neural Networks (CNN)

**Author:** luismar carrillo  
**Year:** 2025

---

## 📋 Overview

This project implements an automatic pet image classification system using pretrained CNN models from TorchVision. The main objectives are:

1. Identify correctly whether an image is a dog or not.
2. Correctly classify the breed when the image is a dog.

Three architectures were evaluated: ResNet, AlexNet, and VGG.

---

## ⚙️ Execution Environment

- **Python:** 3.11  
- **Virtual environment:** `.venv`  
- **Main dependencies:**
```bash
pip install pillow torch torchvision
```

- **Operating system:** Linux (Ubuntu/Mint)  
- **Recommended editor:** VS Code (use the venv interpreter)

### 🔧 Create and activate the environment

```bash
cd ~/Documents/project_directory
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install pillow torch torchvision
```

To deactivate the environment: `deactivate`

---

## 🧱 Project Structure

```
project_directory/
├── check_images.py              # Main script for the full workflow
├── classifier.py                # classifier() function using torchvision
├── classify_images.py           # Classification logic
├── get_pet_labels.py            # Generates true labels from filenames
├── adjust_results4_isadog.py    # Determines dog / not-dog flags
├── calculates_results_stats.py  # Computes metrics and percentages
├── print_results.py             # Prints summary and optional details
├── dognames.txt                 # List of valid breeds (223 names)
├── pet_images/                  # Test images (40)
├── uploaded_images/             # User-uploaded images (4)
├── run_models_batch.sh          # Runs the three models on pet_images
├── run_models_batch_uploaded.sh # Runs the three models on uploaded_images
├── results/                     # Classified results folder
│   ├── pet_images/
│   └── uploaded_images/
└── Resource/
    └── Summarize.md             # Comparative results table
```

---

## 🚀 Workflow and Usage

### 1️⃣ Activate virtual environment

```bash
source .venv/bin/activate
```

### 2️⃣ Run with a specific architecture (example: vgg)

```bash
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt
```

This will:

- Generate true labels.
- Classify images with the chosen model.
- Compute metrics and display results.
- Print matches and errors.

### 3️⃣ Batch processing (three CNN models)

```bash
sh run_models_batch.sh
```

Generates:

```
resnet_pet-images.txt
alexnet_pet-images.txt
vgg_pet-images.txt
```

### 4️⃣ Classify uploaded images

Place 4 images in `uploaded_images/`:

- `Dog_01.jpg`, `Dog_02.jpg` (rotated or flipped)
- `Animal_Name_01.jpg`
- `Object_Name_01.jpg`

Run:

```bash
sh run_models_batch_uploaded.sh
```

Generates:

```
resnet_uploaded-images.txt
alexnet_uploaded-images.txt
vgg_uploaded-images.txt
```

### 5️⃣ Organize results

```bash
mkdir -p results/pet_images results/uploaded_images

# PET images
mv *pet-images.txt results/pet_images/ 2>/dev/null || true

# Uploaded images
mv *uploaded-images.txt results/uploaded_images/ 2>/dev/null || true
```

Verify:

```bash
ls results/pet_images/
ls results/uploaded_images/
```

If the files do not yet exist, the commands will not fail due to `|| true`.

---

## 🧮 Internal Flow Description

| Stage                   | File                          | Description                                              |
|------------------------:|-------------------------------|----------------------------------------------------------|
| Argument parsing        | `get_input_args.py`           | Defines `--dir`, `--arch`, `--dogfile`.                  |
| Label generation        | `get_pet_labels.py`           | Extracts breed name from filename.                       |
| Classification          | `classify_images.py`          | Uses `classifier()` and produces model labels.           |
| Dog / not-dog check     | `adjust_results4_isadog.py`   | Flags if the image and classification are dog or not.    |
| Metrics calculation     | `calculates_results_stats.py` | Computes counts, percentages and global metrics.         |
| Results printing        | `print_results.py`            | Prints summary and optional misclassification details.   |

---

## 📊 Project Results

Results obtained using the 40 test images and 4 uploaded images, comparing the three CNN architectures.

### 📈 Summary Table (from `Resource/Summarize.md`)

| Model      | % Dogs Correct | % Non-Dogs Correct | % Breed Correct | Total Images | Notes                                                            |
|-----------:|---------------:|-------------------:|----------------:|-------------:|------------------------------------------------------------------|
| ResNet     |         93.3%   |            100%    |         88.7%   |           40 | Good breed classification, does not reach 100% on dog detection  |
| AlexNet    |        100%     |            100%    |         85.7%   |           40 | Correct dog/non-dog detection, lower breed accuracy              |
| VGG        |        100%     |            100%    |       **93.3%** |           40 | Best overall performance, high breed accuracy                    |

According to the results, VGG was the most balanced and accurate model for both objectives.

---

## 🧠 Analysis of Uploaded Images

- Dog_01.jpg was classified correctly by all three architectures with the same breed.
- Dog_02.jpg (flipped) maintained consistent classification with Dog_01.
- Animal_Name_01.jpg and Object_Name_01.jpg were correctly detected as non-dogs.
- Overall, VGG showed the greatest stability and accuracy.

---

## 🧾 Conclusions

- All three architectures perform well on dog / not-dog classification.
- VGG provides the best balance between accuracy and consistency (93.3% breed accuracy and 100% dog/non-dog).
- AlexNet is lighter but less accurate on breeds.
- ResNet improves breed classification but does not reach 100% on the binary classification.

The project meets the defined objectives, is modular, reproducible, and easily extensible.

---

## 🧰 Result Files

After running the scripts, results are organized as:

```
results/
├── pet_images/
│   ├── resnet_pet-images.txt
│   ├── alexnet_pet-images.txt
│   └── vgg_pet-images.txt
└── uploaded_images/
    ├── resnet_uploaded-images.txt
    ├── alexnet_uploaded-images.txt
    └── vgg_uploaded-images.txt
```

Each file includes:

- Overall metrics (images, dogs, breeds)
- Matches / mismatches
- Misclassifications (if enabled)
- Accuracy percentages

---

## 🧾 Grading Rubric / Deliverables

| Item                               | Status | Description                                           |
|----------------------------------- |:------:|-------------------------------------------------------|
| Functional code (`*.py`)           | ✅     | All functions implemented and tested successfully     |
| Classification `pet_images/`       | ✅     | 40 images processed correctly                         |
| Classification `uploaded_images/`  | ✅     | 4 images classified by all three architectures        |
| Organized results (`results/`)     | ✅     | 6 TXT files generated                                 |
| Uploaded images responses          | ✅     | Included in `check_images.txt`                        |
| Final report (this README)         | ✅     | Explains structure, workflow, execution, and results  |

---

## 📌 Notes and Recommendations

- If you see `ModuleNotFoundError: No module named 'PIL'`, install Pillow in the virtual environment:

  ```bash
  pip install pillow
  ```

- TorchVision warnings about `weights` are not errors.
- Always use the activated virtual environment for reproducibility.
- Run `print_results.py` to display each model's summary.

---

## 📚 Credits

**Author:** luismar carrillo  
**Course:** AI Programming with Python (Udacity / AWS Educate)  
**Frameworks:** PyTorch, TorchVision, PIL (Pillow)  
**Dataset:** Base images from Udacity

---

This README summarizes the complete solution: structure, execution, results, and final analysis.
