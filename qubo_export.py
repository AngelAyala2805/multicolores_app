import json
import os
from datetime import datetime

def construir_qubo(combos_filtradas, params):
    variables = []

    for i, combo in enumerate(combos_filtradas):
        variable = {
            'id'         : i,
            'pigmentos'  : combo['pigmentos'],
            'propiedades': {
                'tonalidad'   : combo['tonalidad'],
                'brillo'      : combo['brillo'],
                'resistencia' : combo['resistencia'],
                'costo_total' : combo['costo_total']
            },
            'puntaje_previo': combo['puntaje']
        }
        variables.append(variable)

    estructura_qubo = {
        'metadata': {
            'sistema'            : 'Multicolores S.A.C. — Optimizacion de Formulas de Pintura',
            'algoritmo_destino'  : 'QAOA — IBM Quantum Platform (QCaaS)',
            'fecha_exportacion'  : datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'parametros_usuario' : {
                'tonalidad_objetivo': params['tonalidad_objetivo'],
                'costo_maximo'      : params['costo_maximo'],
                'brillo_minimo'     : params['brillo_minimo'],
                'umbral_puntaje'    : params.get('umbral', 40)
            },
            'total_candidatos'   : len(combos_filtradas)
        },
        'variables'         : variables,
        'funcion_objetivo'  : (
            'Maximizar puntaje multicriterio ponderado (tonalidad 35%, '
            'brillo 25%, resistencia 25%, costo 15%) sujeto a restricciones '
            'de costo maximo, brillo minimo y tonalidad objetivo.'
        ),
        'tipo_problema'     : 'QUBO — Quadratic Unconstrained Binary Optimization',
        'notas'             : (
            'Archivo generado por la capa clasica de la solucion hibrida. '
            'Cada variable representa una combinacion candidata de pigmentos. '
            'El modulo cuantico (QAOA via IBM Quantum) determinara la '
            'combinacion optima global entre los candidatos presentados.'
        )
    }

    return estructura_qubo

def exportar_json(estructura_qubo):
    os.makedirs('exports', exist_ok=True)

    timestamp   = datetime.now().strftime('%Y%m%d_%H%M%S')
    nombre      = f'qubo_{timestamp}.json'
    ruta        = os.path.join('exports', nombre)

    with open(ruta, 'w', encoding='utf-8') as archivo:
        json.dump(estructura_qubo, archivo, indent=2, ensure_ascii=False)

    return ruta

def generar_resumen(ruta, total_combos):
    fecha = datetime.now().strftime('%d/%m/%Y %H:%M:%S')
    resumen = (
        f'Exportacion exitosa — {total_combos} combinaciones candidatas exportadas. '
        f'Archivo: {ruta} — Generado el {fecha}.'
    )
    return resumen
