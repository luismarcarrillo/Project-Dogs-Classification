#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/adjust_results4_isadog.py

def adjust_results4_isadog(results_dic, dogfile):
    """
    Ajusta results_dic añadiendo:
      - index 3: 1 si la etiqueta real es perro; 0 si no
      - index 4: 1 si la etiqueta del clasificador es perro; 0 si no
    Args:
        results_dic (dict): { filename: [pet_label, classifier_label, match] }
        dogfile (str): ruta a dognames.txt (una raza por línea)
    """
    # 1) Cargar nombres de perro en un diccionario (o set) para búsqueda O(1)
    dognames_dic = dict()
    with open(dogfile, "r", encoding="utf-8") as f:
        for line in f:
            name = line.rstrip().lower()
            if not name:
                continue
            if name in dognames_dic:
                # Advertencia opcional por duplicados
                # print(f"** Warning: duplicate dog name in {dogfile}: '{name}'")
                pass
            dognames_dic[name] = 1

    # 2) Recorrer resultados y marcar perro/no-perro
    for fname, data in results_dic.items():
        pet_label = data[0]           # ya en minúsculas (de TODO 2)
        clf_label = data[1]           # puede traer comas con sinónimos

        # ¿Etiqueta real es perro?
        is_dog_truth = 1 if pet_label in dognames_dic else 0

        # ¿Clasificador dice perro? (puede venir como "a, b, c")
        is_dog_clf = 0
        for term in clf_label.split(","):
            term_norm = term.strip().lower()
            if term_norm in dognames_dic:
                is_dog_clf = 1
                break

        # 3) Añadir índices 3 y 4
        data.extend([is_dog_truth, is_dog_clf])
