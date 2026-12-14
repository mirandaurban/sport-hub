# Guía de tests

Documentación de referencia para ejecutar y mantener los tests de la integración
con Garmin. Se utiliza `pytest` + `pytest-recording` (VCR.py) para grabar las
respuestas reales de la API una vez para verificar su funcionalidad y poder acceder a las respuestas aún sin conexión.

---

## 1. Requisitos previos

### Entorno virtual

Los tests deben ejecutarse **siempre** dentro del entorno virtual del proyecto:

```bash
# Desde la raíz del repo
source .venv/bin/activate

# Linux / macOS
.venv\Scripts\activate
```

### Dependencias de test

Instaladas en el grupo `dev` de `backend/pyproject.toml`:

```bash
cd backend
pip install -e ".[dev]"
```

Incluye: `pytest`, `pytest-recording`, `vcrpy`, `pytest-env`.

### Variables de entorno

El archivo `.env` debe existir (ver `.env.example` como plantilla):

```bash
GARMIN_PERSONAL_API_KEY=HERE_ADD_YOUR_API_KEY
```

## 2. Comandos de ejecución

Todos los comandos se ejecutan desde `backend/`.

### 2.1. Modo normal (reproducir desde cassettes)

```bash
cd backend
python -m pytest test/test_garmin.py -v
```

- No hace llamadas reales a Garmin.
- No necesita red ni credenciales válidas.
- Es el comando por defecto para desarrollo y CI.

### 2.2. Grabar respuestas nuevas (o regrabar)

```bash
cd backend
python -m pytest --record-mode=once test/test_garmin.py -v
```

- Si el cassette **no existe** → hace la llamada real y lo graba.
- Si el cassette **ya existe** → lo reproduce (no llama a Garmin).
- Requiere credenciales válidas en `.env` y conexión a internet.

> Usa `python -m pytest` en lugar de `pytest` para evitar conflictos con
> intérpretes de IPython u otros entornos que puedan tener un `pytest`
> distinto en el `PATH`.

### 2.3. Regrabar forzando sobrescritura

```bash
cd backend
python -m pytest --record-mode=rewrite test/test_garmin.py -v
```

Útil cuando la API cambia su esquema y quieres refrescar todos los cassettes.

### 2.4. Regrabar un solo endpoint

```bash
cd backend
# Opción A: borrar el cassette y volver a grabar
rm test/cassettes/test_garmin/test_get_hrv.yaml
python -m pytest --record-mode=once test/test_garmin.py::test_get_hrv -v

# Opción B: forzar rewrite solo de ese test
python -m pytest --record-mode=rewrite test/test_garmin.py::test_get_hrv -v
```

### 2.5. Filtrar por nombre

```bash
cd backend
python -m pytest -k "heart or hrv" test/test_garmin.py -v
```

### 2.6. Parar en el primer fallo

```bash
cd backend
python -m pytest test/test_garmin.py -x
```

---

## 3. Cómo funciona la grabación (VCR)

Cuando un test lleva `@pytest.mark.vcr`:

1. **Ejecución con cassette ausente** (y `--record-mode=once`):
   VCR intercepta cada request HTTP, deja que salga a la red, y guarda
   request + response en `test/cassettes/<test_file>/<test_name>.yaml`.

2. **Ejecución con cassette presente**:
   VCR intercepta la request, la busca en el YAML y devuelve la response
   guardada. **No hay tráfico de red.**

3. **Si la request no coincide con ninguna grabada**:
   El test falla con `CannotOverwriteExistingCassetteException`. Esto es
   intencional: significa que el código cambió la URL / headers / params y
   necesitas regrabar.

### Ver qué devolvió la API

Abre el YAML del cassette directamente:

```bash
cat test/cassettes/test_garmin/test_get_hrv.yaml
```

Contiene la request (URL, headers, body) y la response completa (status,
headers, body). Es la forma más rápida de "ver qué responde la API".

Alternativa: añade `print(...)` o `assert "campo" in data` en el test y
ejecuta con `-s` para ver el output:

```bash
python -m pytest test/test_garmin.py::test_get_hrv -s
```

---

## 4. Configuración (pyproject.toml)

Referencia mínima esperada en `backend/pyproject.toml`:

```toml
[tool.pytest.ini_options]
testpaths = ["test"]
addopts = "-ra"

[tool.pytest_env]
env_files = ["../.env"]
```

> Si `pytest-env` no carga `.env` correctamente según tu versión, la
> alternativa es cargarlo manualmente en `conftest.py`:

```python
# conftest.py
from dotenv import load_dotenv
load_dotenv()
```

---

## 5. Añadir un test para un endpoint nuevo

1. Añade el método al `HealthAPI` / `ActivitiesAPI`.
2. Añade el test en `test_garmin.py`:

```python
@pytest.mark.vcr
def test_get_body_battery(health):
    data = health.get_body_battery(DATE)
    assert data is not None
```

3. Graba el cassette:

```bash
cd backend
python -m pytest --record-mode=once test/test_garmin.py::test_get_body_battery -v
```

4. Revisa el YAML generado (sin secretos), commitéalo junto con el test.

---

## 6. Generar `shapes.json` (estructura de las respuestas)

Para tener una referencia persistente de **qué devuelve cada endpoint**
(tipos, claves, longitudes), hay un script que recorre todas las APIs,
ejecuta cada método con argumentos de ejemplo y vuelca un resumen estructural
en `test/out/shapes.json`.

### 6.1. Qué contiene

Un objeto con la forma:

```json
{
  "activities": {
    "get_activities": {
      "ok": true,
      "shape": {
        "type": "list",
        "length": 5,
        "items": [
          {
            "type": "dict",
            "keys": ["activityId", "activityName", "activityType", "..."],
            "values": {
              "activityId": {"type": "int", "value": 25043824747}
            }
          }
        ]
      }
    }
  },
  "health": { ... },
  "womens_health": { ... },
  "user": { ... }
}
```
