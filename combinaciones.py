from itertools import combinations

def generar_combinaciones(pigmentos, tam_min, tam_max):
    if not pigmentos:
        return []

    if tam_min > tam_max:
        return []

    tam_max = min(tam_max, len(pigmentos))
    tam_min = max(tam_min, 1)

    combos_raw = []
    for tam in range(tam_min, tam_max + 1):
        for combo in combinations(pigmentos, tam):
            combos_raw.append(combo)

    return combos_raw

def calcular_propiedades(combo):
    n = len(combo)

    tonalidad   = sum(p['tonalidad']   for p in combo) / n
    brillo      = sum(p['brillo']      for p in combo) / n
    resistencia = sum(p['resistencia'] for p in combo) / n
    costo_total = sum(p['costo']       for p in combo)

    return {
        'tonalidad'   : round(tonalidad,   2),
        'brillo'      : round(brillo,      2),
        'resistencia' : round(resistencia, 2),
        'costo_total' : round(costo_total, 2)
    }

def formatear_combinaciones(combos_raw):
    combos_formateadas = []

    for combo in combos_raw:
        nombres     = [p['nombre'] for p in combo]
        propiedades = calcular_propiedades(combo)

        combo_dict = {
            'pigmentos'   : nombres,
            'tonalidad'   : propiedades['tonalidad'],
            'brillo'      : propiedades['brillo'],
            'resistencia' : propiedades['resistencia'],
            'costo_total' : propiedades['costo_total'],
            'puntaje'     : 0
        }

        combos_formateadas.append(combo_dict)

    return combos_formateadas
