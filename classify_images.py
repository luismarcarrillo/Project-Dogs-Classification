#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py

from classifier import classifier  # función ya provista por el proyecto
import os

def classify_images(images_dir, results_dic, model):
    """
    Crea las etiquetas del clasificador con classifier(), compara contra la
    etiqueta real (índice 0) y añade:
      - índice 1: classifier_label (str, lower+strip)
      - índice 2: match (int: 1 si pet_label está 'in' classifier_label, si no 0)
    """
    for filename in results_dic.keys():
        image_path = os.path.join(images_dir, filename)

        # 1) Etiqueta del clasificador
        raw = classifier(image_path, model)
        classifier_label = raw.lower().strip() if isinstance(raw, str) else ""

        # 2) Etiqueta real (formateada en TODO 2)
        pet_label = results_dic[filename][0]

        # 3) Comparación (regla del proyecto: subcadena con 'in')
        match = 1 if pet_label in classifier_label else 0

        # 4) Guardar resultados
        results_dic[filename].extend([classifier_label, match])
