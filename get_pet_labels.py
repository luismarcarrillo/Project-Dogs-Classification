#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_pet_labels.py
#
# PROGRAMMER: luismar carrillo 
# DATE CREATED: 2025-10-1
# REVISED DATE: 2025-10-18
# PURPOSE:
#   Build a dict mapping filename -> [pet label] extracted from filename.
#   Label rules:
#     - lowercase
#     - only alphabetic words
#     - single spaces between words
#     - strip leading/trailing whitespace
#
from os import listdir
import os

def get_pet_labels(image_dir):
    """
    Creates a dictionary of pet labels (results_dic) from the filenames in image_dir.
    Args:
        image_dir (str): path to the folder of images to classify
    Returns:
        dict: results_dic where
              key   = filename (str)
              value = [pet label (str)]
    """
    # Diccionario de resultados
    results_dic = dict()

    # Listar archivos en el directorio
    try:
        filenames = listdir(image_dir)
    except FileNotFoundError as e:
        print(f"[ERROR] Directorio no encontrado: {image_dir}")
        return results_dic

    for fname in filenames:
        # Ignora archivos ocultos/sin nombre válido
        if fname.startswith("."):
            continue

        # (Opcional) Si quieres garantizar que sea archivo:
        fpath = os.path.join(image_dir, fname)
        if not os.path.isfile(fpath):
            continue

        # 1) Minúsculas
        low = fname.lower()
        # 2) Partir por "_" y quedarnos solo con palabras alfabéticas
        words = low.split("_")
        label_words = [w for w in words if w.isalpha()]
        # 3) Unir con un solo espacio y recortar extremos
        pet_label = " ".join(label_words).strip()

        # Manejo de duplicados
        if fname not in results_dic:
            results_dic[fname] = [pet_label]
        else:
            print(f"** Advertencia: la clave '{fname}' ya existe con valor {results_dic[fname]}")

    return results_dic
