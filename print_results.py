#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def print_results(results_dic, results_stats_dic, model, 
                  print_incorrect_dogs=False, print_incorrect_breed=False):
    """
    Imprime resumen de resultados y (opcionalmente) casos mal clasificados
    de perro/no-perro y de raza.
    """
    # --------- Encabezado y conteos ---------
    print("\n\n*** Results Summary for CNN Model Architecture:", model.upper(), "***")
    print("N Images:", results_stats_dic.get('n_images', 0),
          " N Dog Images:", results_stats_dic.get('n_dogs_img', 0),
          " N NotDog Images:", results_stats_dic.get('n_notdogs_img', 0))

    # --------- Porcentajes clave ---------
    # Imprime todos los porcentajes; se recomienda prefijo 'pct_' en las keys
    pct_labels = {
        'pct_match': 'Pct Match',
        'pct_correct_dogs': 'Pct Corr DOG',
        'pct_correct_breed': 'Pct Corr BREED',
        'pct_correct_notdogs': 'Pct Corr NOTDOG'
    }
    for k, label in pct_labels.items():
        if k in results_stats_dic:
            print(f"{label}: {results_stats_dic[k]:6.1f}")

    # --------- Errores perro/no-perro ---------
    # Solo si el usuario lo pide y realmente hubo errores globales perro/no-perro
    if print_incorrect_dogs:
        n_images        = results_stats_dic.get('n_images', 0)
        n_correct_dogs  = results_stats_dic.get('n_correct_dogs', 0)
        n_correct_ndogs = results_stats_dic.get('n_correct_notdogs', 0)
        if (n_correct_dogs + n_correct_ndogs) != n_images:
            print("\nINCORRECT Dog/NotDog Assignments:")
            for fname, data in results_dic.items():
                # Suma de flags perro/no-perro de verdad y clasificador
                # == 1 → uno dice perro y el otro no-perro
                if sum(data[3:]) == 1:
                    pet_label, clf_label = data[0], data[1]
                    print(f" - {fname}\n   Real='{pet_label}'  Clf='{clf_label}'")
        else:
            print("\nNo incorrect Dog/NotDog assignments found.")

    # --------- Errores de raza ---------
    # Solo si el usuario lo pide y hubo errores de raza (perro detectado, raza incorrecta)
    if print_incorrect_breed:
        n_correct_dogs  = results_stats_dic.get('n_correct_dogs', 0)
        n_correct_breed = results_stats_dic.get('n_correct_breed', 0)
        if n_correct_dogs != n_correct_breed:
            print("\nINCORRECT Breed Assignments (Dog detected, wrong breed):")
            for fname, data in results_dic.items():
                # sum(data[3:]) == 2 → ambos dicen "perro"
                # data[2] == 0 → pero la raza no coincide
                if (sum(data[3:]) == 2) and (data[2] == 0):
                    pet_label, clf_label = data[0], data[1]
                    print(f" - {fname}\n   Real='{pet_label}'  Clf='{clf_label}'")
        else:
            print("\nNo incorrect breed assignments found.")
