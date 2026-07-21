from flask import Flask, render_template, request, redirect, url_for, session

from database      import init_db, insertar_pigmento, obtener_pigmentos, eliminar_pigmento
from combinaciones import generar_combinaciones, formatear_combinaciones
from filtrado      import filtrar_combinaciones, ordenar_por_puntaje
from qubo_export   import construir_qubo, exportar_json, generar_resumen

app = Flask(__name__)
app.secret_key = 'multicolores_sac_clave_secreta_2024'

@app.route('/')
def index():
    pigmentos           = obtener_pigmentos()
    resultados          = session.get('resultados', [])
    params              = session.get('params', {})
    mensaje_exportacion = session.pop('mensaje_exportacion', None)

    return render_template(
        'index.html',
        pigmentos           = pigmentos,
        resultados          = resultados,
        params              = params,
        mensaje_exportacion = mensaje_exportacion
    )

@app.route('/pigmento/agregar', methods=['POST'])
def agregar_pigmento():
    nombre      = request.form.get('nombre', '').strip()
    tonalidad   = float(request.form.get('tonalidad',   0))
    brillo      = float(request.form.get('brillo',      0))
    resistencia = float(request.form.get('resistencia', 0))
    costo       = float(request.form.get('costo',       0))

    if nombre:
        insertar_pigmento(nombre, tonalidad, brillo, resistencia, costo)

    return redirect(url_for('index'))

@app.route('/pigmento/eliminar/<int:id>', methods=['POST'])
def eliminar(id):
    eliminar_pigmento(id)
    return redirect(url_for('index'))

@app.route('/generar', methods=['POST'])
def generar():

    tam_min             = int(float(request.form.get('tam_min',             2)))
    tam_max             = int(float(request.form.get('tam_max',             3)))
    tonalidad_objetivo  = float(request.form.get('tonalidad_objetivo',     50))
    costo_maximo        = float(request.form.get('costo_maximo',           10))
    brillo_minimo       = float(request.form.get('brillo_minimo',          60))
    umbral              = float(request.form.get('umbral',                 40))

    params = {
        'tonalidad_objetivo': tonalidad_objetivo,
        'costo_maximo'      : costo_maximo,
        'brillo_minimo'     : brillo_minimo,
        'umbral'            : umbral,
        'tam_min'           : tam_min,
        'tam_max'           : tam_max
    }

    pigmentos = obtener_pigmentos()

    if not pigmentos:
        session['resultados'] = []
        session['params']     = params
        return render_template(
            'index.html',
            pigmentos   = pigmentos,
            resultados  = [],
            params      = params,
            advertencia = 'No hay pigmentos registrados. Agrega al menos dos pigmentos para generar combinaciones.'
        )

    combos_raw       = generar_combinaciones(pigmentos, tam_min, tam_max)
    combos_format    = formatear_combinaciones(combos_raw)
    combos_filtradas = filtrar_combinaciones(combos_format, params, umbral)
    combos_ordenadas = ordenar_por_puntaje(combos_filtradas)

    session['resultados'] = combos_ordenadas
    session['params']     = params

    return render_template(
        'index.html',
        pigmentos  = pigmentos,
        resultados = combos_ordenadas,
        params     = params,
        info       = f'Se generaron {len(combos_raw)} combinaciones. {len(combos_ordenadas)} pasaron el filtro.'
    )

@app.route('/exportar', methods=['POST'])
def exportar():
    combinaciones = session.get('resultados', [])
    params        = session.get('params', {})

    if not combinaciones:
        session['mensaje_exportacion'] = 'No hay combinaciones generadas para exportar.'
        return redirect(url_for('index'))

    estructura_qubo = construir_qubo(combinaciones, params)
    ruta            = exportar_json(estructura_qubo)
    mensaje         = generar_resumen(ruta, len(combinaciones))

    session['mensaje_exportacion'] = mensaje

    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
