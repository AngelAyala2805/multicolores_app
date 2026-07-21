# 🎨 Multicolores S.A.C. — Sistema de Optimización de Fórmulas de Pintura

> Capa clásica de un sistema híbrido (computación clásica + computación cuántica) que genera, evalúa y filtra combinaciones de pigmentos, exportándolas en formato **QUBO** para su posterior optimización mediante el algoritmo **QAOA** en **IBM Quantum Platform (QCaaS)**.

Proyecto desarrollado para el curso de **Teoría de la Computación**.

---

## 📌 Descripción

Multicolores S.A.C. es una empresa ficticia de pinturas industriales y decorativas que necesita encontrar la combinación óptima de pigmentos para fabricar un color específico, cumpliendo simultáneamente cuatro criterios:

- 🎯 **Tonalidad** correcta
- ✨ **Brillo** adecuado
- 🛡️ **Resistencia** suficiente
- 💰 **Costo** de producción bajo

Dado que el número de combinaciones posibles puede llegar a miles, revisarlas manualmente es inviable. Esta aplicación automatiza ese proceso:

1. Registra los pigmentos disponibles y sus propiedades.
2. Genera automáticamente todas las combinaciones posibles según el tamaño de fórmula definido.
3. Evalúa cada combinación con una **función de puntaje multicriterio ponderada**.
4. Filtra y ordena las combinaciones según un umbral de puntaje mínimo.
5. Exporta las mejores candidatas en un archivo **JSON estructurado en formato QUBO**, listo para ser enviado a un módulo de computación cuántica (IBM Quantum + QAOA), que se encargaría de determinar la combinación globalmente óptima.

> ⚛️ **Nota:** este repositorio implementa únicamente la **capa clásica** de la solución híbrida. La capa cuántica (envío del QUBO a IBM Quantum y ejecución de QAOA) es un servicio externo y no forma parte del código aquí incluido; el archivo JSON exportado representa el punto de integración entre ambas capas.

---

## 🖥️ Flujo de uso

1. El laboratorista abre la aplicación web y **registra los pigmentos** disponibles (nombre, tonalidad, brillo, resistencia y costo).
2. Define los **parámetros de búsqueda**: tamaño mínimo/máximo de la fórmula, tonalidad objetivo, costo máximo, brillo mínimo y umbral de puntaje.
3. Presiona **"Generar Combinaciones"**: el sistema calcula todas las combinaciones posibles, las puntúa y descarta las que no cumplen el umbral.
4. Revisa la **tabla de resultados**, ordenada de mayor a menor puntaje.
5. Presiona **"Exportar archivo QUBO"** para generar el `.json` listo para el módulo cuántico.

---

## ⚙️ Función de puntaje multicriterio

Cada combinación recibe un puntaje de 0 a 100, calculado como una suma ponderada de cuatro subpuntajes:

| Criterio     | Peso  | Regla de evaluación                                                      |
|--------------|-------|---------------------------------------------------------------------------|
| Tonalidad    | 35%   | `100 - |tonalidad - tonalidad_objetivo|` (más cercano al objetivo, mejor) |
| Brillo       | 25%   | Puntaje proporcional si `brillo >= brillo_minimo`, de lo contrario 0      |
| Resistencia  | 25%   | Valor directo de la resistencia (0–100)                                   |
| Costo        | 15%   | `100 * (1 - costo_total / costo_maximo)` si no excede el máximo, de lo contrario 0 |

Las combinaciones con puntaje por debajo del **umbral configurado** (40 por defecto) se descartan.

---

## 🧱 Arquitectura y tecnologías

**Capa clásica (implementada en este repositorio):**

- **Python 3.x** — lógica de backend
- **Flask** — servidor web y manejo de rutas HTTP
- **SQLite** — base de datos local de pigmentos
- **itertools** — generación de combinaciones
- **json** — exportación del archivo QUBO
- **HTML5 + CSS3** (embebido) — interfaz de usuario

**Capa cuántica (servicio externo, no incluido en el código):**

- **IBM Quantum Platform** vía QCaaS (Quantum Computing as a Service)
- **Algoritmo QAOA** (Quantum Approximate Optimization Algorithm)
- **SDK Qiskit**

---

## 📂 Estructura del proyecto

```
multicolores_app/
│
├── app.py                  # Servidor Flask y definición de rutas (endpoints)
├── database.py             # Conexión a SQLite y funciones CRUD de pigmentos
├── combinaciones.py        # Generación de combinaciones y cálculo de propiedades
├── filtrado.py             # Función de puntaje y filtrado multicriterio
├── qubo_export.py          # Construcción y exportación del archivo QUBO (JSON)
│
├── templates/
│   └── index.html          # Interfaz web (HTML + CSS embebido)
│
├── exports/                 # Archivos .json generados al exportar (se crea en tiempo de ejecución)
│
├── requirements.txt         # Dependencias del proyecto
└── pigmentos.db             # Base de datos SQLite (se genera automáticamente)
```

> 💡 `pigmentos.db` y los archivos dentro de `exports/` se generan automáticamente al ejecutar la aplicación, por lo que no es necesario crearlos manualmente.

---

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/AngelAyala2805/multicolores_app.git
cd multicolores_app
```

### 2. Crear un entorno virtual (opcional pero recomendado)

```bash
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Ejecutar la aplicación

```bash
python app.py
```

### 5. Abrir en el navegador

```
http://localhost:5000
```

Al iniciar por primera vez, la aplicación crea automáticamente el archivo `pigmentos.db` y la carpeta `exports/`.

---

## 🧪 Datos de prueba sugeridos

| Nombre           | Tonalidad | Brillo | Resistencia | Costo (S/.) |
|------------------|-----------|--------|--------------|-------------|
| Rojo Carmín      | 85        | 70     | 90           | 4.50        |
| Amarillo Limón   | 30        | 85     | 75           | 3.20        |
| Azul Marino      | 15        | 60     | 95           | 5.80        |
| Blanco Titanio   | 5         | 95     | 80           | 2.10        |
| Negro Marfil     | 95        | 40     | 88           | 3.90        |

**Parámetros de generación sugeridos:** fórmulas de 2 a 3 pigmentos, tonalidad objetivo 50, costo máximo 10, brillo mínimo 60, umbral de puntaje 30.

---

## 📄 Ejemplo de salida (formato QUBO)

El archivo exportado en `exports/` sigue esta estructura:

```json
{
  "metadata": {
    "sistema": "Multicolores S.A.C. — Optimizacion de Formulas de Pintura",
    "algoritmo_destino": "QAOA — IBM Quantum Platform (QCaaS)",
    "fecha_exportacion": "2026-07-21 10:00:00",
    "parametros_usuario": { "...": "..." },
    "total_candidatos": 12
  },
  "variables": [
    {
      "id": 0,
      "pigmentos": ["Rojo Carmín", "Amarillo Limón"],
      "propiedades": { "tonalidad": 57.5, "brillo": 77.5, "resistencia": 82.5, "costo_total": 7.7 },
      "puntaje_previo": 85.4
    }
  ],
  "funcion_objetivo": "Maximizar puntaje multicriterio ponderado...",
  "tipo_problema": "QUBO — Quadratic Unconstrained Binary Optimization",
  "notas": "Archivo generado por la capa clasica de la solucion hibrida..."
}
```

---

## 👤 Autor

**Angel Ayala**
GitHub: [@AngelAyala2805](https://github.com/AngelAyala2805)

---

## 📚 Contexto académico

Proyecto elaborado como parte del curso de **Teoría de la Computación**, en el marco del análisis de propuestas de computación cuántica aplicadas a problemas de optimización combinatoria en la era **NISQ** (Noisy Intermediate-Scale Quantum).
