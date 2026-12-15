# Laboratorio-OSINT

[![Tests](https://github.com/yio2020/Laboratorio-OSINT/actions/workflows/tests.yml/badge.svg)](https://github.com/yio2020/Laboratorio-OSINT/actions/workflows/tests.yml)

**Versión:** 0.1.0
**Estado:** Prototipo funcional en desarrollo
**Licencia:** MIT

Laboratorio educativo de código abierto para el aprendizaje
de Open Source Intelligence (OSINT), análisis de información
pública y visualización de redes mediante Python.

## Objetivos

- Aprender técnicas de investigación digital responsable.
- Desarrollar herramientas de análisis de información pública.
- Explorar relaciones entre datos mediante grafos.
- Documentar experimentos reproducibles con Python.
- Promover el uso ético y responsable de la tecnología.

## Tecnologías utilizadas

- Python
- NetworkX
- Matplotlib
- Git
- GitHub
- Unittest

## Funcionalidades implementadas

- Creación y análisis de grafos.
- Identificación de nodos y conexiones.
- Cálculo de densidad de redes.
- Centralidad de grado.
- Centralidad de intermediación.
- Visualización gráfica de relaciones.
- Exportación de resultados en formato CSV.
- Generación de imágenes PNG.
- Pruebas unitarias.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/yio2020/Laboratorio-OSINT.git
cd Laboratorio-OSINT
```

Crear un entorno virtual:

```bash
python3 -m venv .venv
```

Activar el entorno en macOS o Linux:

```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución

```bash
python analizador_grafos.py
```

## Pruebas unitarias

```bash
python -m unittest test_analizador -v
```

Resultados de la validación inicial:

- Pruebas ejecutadas: 6
- Pruebas aprobadas: 6
- Errores: 0
- Plataforma validada: macOS

## Resultados del ejemplo

- Nodos: 6
- Conexiones: 8
- Densidad: 0.533
- Mayor centralidad de grado: nodo A (0.8)
- Mayor intermediación: nodo A (0.35)

## Archivos del proyecto

| Archivo | Descripción |
| --- | --- |
| analizador_grafos.py | Motor de análisis |
| test_analizador.py | Pruebas unitarias |
| requirements.txt | Dependencias |
| README.md | Documentación |
| LICENSE | Licencia MIT |

## Archivos generados

- grafo.png: visualización de la red.
- resultados.csv: métricas de los nodos.

## Hoja de ruta

- [x] Creación del repositorio.
- [x] Implementación del analizador.
- [x] Visualización de grafos.
- [x] Exportación CSV.
- [x] Pruebas unitarias.
- [ ] Integración de archivos CSV de entrada.
- [ ] Análisis de conjuntos de datos públicos.
- [ ] Visualización interactiva.
- [ ] Detección de comunidades.
- [ ] Integración continua.
- [ ] Documentación técnica avanzada.

## Uso ético y responsable

Este proyecto tiene fines educativos y de investigación
responsable.

Actualmente utiliza datos ficticios para demostrar sus
funcionalidades.

No está diseñado para acceder a información privada,
realizar vigilancia no autorizada, acosar personas
ni vulnerar sistemas informáticos.

Los usuarios deben respetar la privacidad, la legislación
aplicable y las condiciones de uso de las fuentes de datos.

## Contribuciones

Las contribuciones, sugerencias y reportes de errores
son bienvenidos mediante Issues y Pull Requests.

## Mantenimiento

GitHub: yio2020

## Licencia

Distribuido bajo la licencia MIT.
Consultar el archivo LICENSE para más información.
