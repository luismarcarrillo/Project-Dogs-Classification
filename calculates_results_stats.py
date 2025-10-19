#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/calculates_results_stats.py

def calculates_results_stats(results_dic):
    """
    Calcula conteos y porcentajes a partir de results_dic y retorna
    un diccionario con estadísticas (keys 'n_*' y 'pct_*').
    """
    # -------- Conteos base --------
    n_images = len(results_dic)

    n_match = 0                # etiquetas iguales (idx2 == 1)
    n_dogs_img = 0             # imágenes cuyo pet_label es perro (idx3 == 1)
    n_correct_dogs = 0         # pet es perro y clasificador dice perro (idx3==1 & idx4==1)
    n_correct_notdogs = 0      # pet NO es perro y clasificador NO perro (idx3==0 & idx4==0)
    n_correct_breed = 0        # pet es perro y etiquetas coinciden (idx3==1 & idx2==1)

    for _, data in results_dic.items():
        pet_label, clf_label, match, is_dog_truth, is_dog_clf = data

        # A: matches de etiqueta (indep. de ser perro)
        if match == 1:
            n_match += 1

        # B: contar perros en verdad
        if is_dog_truth == 1:
            n_dogs_img += 1
            # E: razas correctas (si es perro y match)
            if match == 1:
                n_correct_breed += 1
            # A (correct dogs): si clasificador también dijo perro
            if is_dog_clf == 1:
                n_correct_dogs += 1
        else:
            # D/C: no-perros
            if is_dog_clf == 0:
                n_correct_notdogs += 1

    # D: número de no-perros
    n_notdogs_img = n_images - n_dogs_img

    # -------- Porcentajes (con guardas de división por cero) --------
    pct_match = (n_match / n_images * 100.0) if n_images > 0 else 0.0
    pct_correct_dogs = (n_correct_dogs / n_dogs_img * 100.0) if n_dogs_img > 0 else 0.0
    pct_correct_breed = (n_correct_breed / n_dogs_img * 100.0) if n_dogs_img > 0 else 0.0
    pct_correct_notdogs = (n_correct_notdogs / n_notdogs_img * 100.0) if n_notdogs_img > 0 else 0.0

    # -------- Diccionario de estadísticas --------
    results_stats_dic = {
        # Conteos
        'n_images': n_images,
        'n_dogs_img': n_dogs_img,
        'n_notdogs_img': n_notdogs_img,
        'n_match': n_match,
        'n_correct_dogs': n_correct_dogs,
        'n_correct_notdogs': n_correct_notdogs,
        'n_correct_breed': n_correct_breed,

        # Porcentajes
        'pct_match': pct_match,
        'pct_correct_dogs': pct_correct_dogs,
        'pct_correct_breed': pct_correct_breed,
        'pct_correct_notdogs': pct_correct_notdogs,
    }

    return results_stats_dic
