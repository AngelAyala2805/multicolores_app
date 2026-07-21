PESO_TONALIDAD   = 0.35
PESO_BRILLO      = 0.25
PESO_RESISTENCIA = 0.25
PESO_COSTO       = 0.15

def puntuar_combinacion(combo, params):
    tonalidad_objetivo = params['tonalidad_objetivo']
    costo_maximo       = params['costo_maximo']
    brillo_minimo      = params['brillo_minimo']

    diferencia_tono  = abs(combo['tonalidad'] - tonalidad_objetivo)
    puntaje_tono     = max(0.0, 100.0 - diferencia_tono)

    if combo['brillo'] >= brillo_minimo:
        puntaje_brillo = min(100.0, combo['brillo'])
    else:
        puntaje_brillo = 0.0

    puntaje_resistencia = min(100.0, max(0.0, combo['resistencia']))

    if costo_maximo <= 0:
        puntaje_costo = 0.0
    elif combo['costo_total'] <= costo_maximo:
        puntaje_costo = 100.0 * (1.0 - combo['costo_total'] / costo_maximo)
    else:
        puntaje_costo = 0.0

    puntaje_final = (
        puntaje_tono        * PESO_TONALIDAD   +
        puntaje_brillo      * PESO_BRILLO      +
        puntaje_resistencia * PESO_RESISTENCIA +
        puntaje_costo       * PESO_COSTO
    )

    return round(puntaje_final, 2)

def filtrar_combinaciones(lista_combos, params, umbral=40):
    combos_filtradas = []

    for combo in lista_combos:
        puntaje = puntuar_combinacion(combo, params)
        combo['puntaje'] = puntaje

        if puntaje >= umbral:
            combos_filtradas.append(combo)

    return combos_filtradas

def ordenar_por_puntaje(combos_filtradas):
    return sorted(combos_filtradas, key=lambda x: x['puntaje'], reverse=True)
