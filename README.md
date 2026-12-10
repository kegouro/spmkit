<div align="center">

<img src="docs/images/brand/spmkit_banner_final.png" alt="SPM-Kit" width="100%">

# SPM-Kit · Fathom

**Motor numérico abierto y *workspace* interactivo para Microscopía de Sonda de Barrido (SPM)**

*Nanomecánica, espectroscopía de fuerza de molécula única, metrología de imagen y sensado de masa por resonancia — con evidencia numérica publicada por capacidad.*

[![CI](https://github.com/kegouro/spmkit/actions/workflows/ci.yml/badge.svg)](https://github.com/kegouro/spmkit/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://pypi.org/project/spmkit/)
[![Licencia: MIT](https://img.shields.io/badge/licencia-MIT-yellow.svg)](LICENSE)
[![DOI](https://zenodo.org/badge/1270254374.svg)](https://zenodo.org/badge/latestdoi/1270254374)

**Español** · [English](README.en.md)

> **Validación externa:** Sa, Sq y Sz fueron contrastados mediante un protocolo congelado contra Gwyddion 2.71: 18/18 comparaciones conformes sobre seis superficies sintéticas. Alcance limitado, `LEVEL 3 CROSS_VALIDATED`. Véase el [registro canónico de la campaña](https://github.com/kegouro/spmkit-validation/blob/2a3d6c780722a79cb19c079cec0476969267b10b/evidence/phase01e-gwyddion/gate-results.json).
>
> **Cobertura de verificación:** véase el [registro fechado de consolidación](docs/ecosystem/consolidation-20261121.md): 2244 pruebas no gráficas aprobadas en la base integrada, verificaciones posteriores focalizadas y una suite GUI separada. Las comparaciones externas tienen alcance y tolerancias propios; no constituyen validación física general.

[Sinopsis](#sinopsis) · [Características](#características) · [Perspectivas](#galería-de-perspectivas) · [Instalación](#instalación) · [Tutoriales](#tutoriales) · [Arquitectura](#arquitectura) · [Extender](#extensibilidad) · [Validación](#validación-científica)

<img src="docs/images/brand/fathom_banner_new.jpeg" alt="Fathom Workspace" width="100%">
<br><br>
<img src="docs/assets/worked-examples/fathom_image_real.png" alt="Fathom muestra una topografía AFM, el perfil de línea y los parámetros de rugosidad de un escaneo experimental" width="100%">

<sub>Fathom en la perspectiva Imagen sobre un escaneo AFM de S. Jarvis y R. Young (Universidad de Lancaster, CC BY). <a href="docs/assets/worked-examples/README.md">Fuente y reproducción</a> · <a href="docs/images/fathom_tour.gif">Recorrido histórico</a>.</sub>

</div>

---

<details>
<summary><b>Índice</b></summary>

- [Sinopsis](#sinopsis)
- [Características](#características)
- [Galería de perspectivas](#galería-de-perspectivas)
- [Instalación](#instalación)
- [Inicio rápido](#inicio-rápido)
- [Tutoriales](#tutoriales)
- [Referencia de la línea de comandos](#referencia-de-la-línea-de-comandos)
- [Atajos de teclado](#atajos-de-teclado)
- [Dónde está cada función](#dónde-está-cada-función)
- [Arquitectura](#arquitectura)
- [Formatos soportados](#formatos-soportados)
- [Extensibilidad](#extensibilidad)
- [Validación científica](#validación-científica)
- [Desarrollo y calidad](#desarrollo-y-calidad)
- [Agradecimientos](#agradecimientos)
- [Reproducir los medios](#reproducir-los-medios-de-este-readme)
- [Citar](#citar)

</details>

---

## Sinopsis

**SPM-Kit** es un *toolkit* riguroso y de código abierto (MIT) para decodificar, analizar y visualizar datos de microscopía de sonda de barrido —**AFM, KPFM y espectroscopía de fuerza**— desarrollado independientemente por José Labarca Baeza en el contexto académico del SPM Lab de la Universidad Técnica Federico Santa María (UTFSM). Nace de una premisa simple: el análisis científico debe ser **trazable, reproducible y honesto**, sin depender de software propietario ni de cajas negras.

Se organiza en dos capas con una frontera estricta entre ellas:

| Capa | Rol | Instalación |
|------|-----|-------------|
| **`spmkit.core`** | El **motor numérico** puro, sin interfaz gráfica: lectores de formato, análisis con evidencia por capacidad y exportación. Python, NumPy y SciPy. | `python -m pip install -e .` desde el clon |
| **Fathom** | El **workspace interactivo** (PyQt6) construido sobre ese motor, diseñado como una alternativa abierta para flujos de trabajo habitualmente realizados con Nanosurf ANA y JPK Data Processing. | `python -m pip install -e ".[gui]"` desde el clon |

Esa separación no es cosmética: **`core/` no importa ninguna capa de interfaz**, y una prueba de arquitectura lo hace cumplir. Todo el análisis es scriptable, corre *headless* en un servidor o clúster, y la GUI es un panel de control transparente hacia el mismo código.

```bash
spmkit workspace scan.nid     # abre Fathom sobre un archivo
```

---

## Características

**Nanomecánica cuantitativa**
- Ajuste de contacto: **Hertz esférico**, **paraboloide**, **Sneddon cónico**, **DMT** y **JKR adhesivo**.
- Detección de contacto por **ajuste conjunto** (variable projection), con una alternativa al umbral k·σ cuando el ruido de línea base dificulta elegir el contacto.
- **Incertidumbre por Monte Carlo** propagada desde la calibración (InVOLS, constante de resorte).
- Calibración de la palanca: InVOLS y **k por el método de ruido térmico** (equipartición).
- Ventanas de ajuste manual estilo JPK, con selección de región en vivo.

**Espectroscopía de fuerza de molécula única (SMFS)**
- Detección de eventos de ruptura por **prominencia** con piso de altura k·σ sobre la línea base para filtrar candidatos de baja amplitud.
- Ajuste de cadena polimérica por evento: **WLC** (Marko-Siggia / Bouchiat) y **FJC** (Langevin).
- Control de calidad (descarta ajustes de R² bajo) e **histograma de longitudes de contorno** de población.

**Mapas de force-volume**
- Mapea propiedades locales (módulo, adhesión, disipación) a coordenadas espaciales.
- Motor **vectorizado CPU/GPU** (NumPy / CuPy) para los modelos compatibles con la ruta rápida. La ruta por curva admite una receta y parámetros diferentes.
- *Linked brushing* interactivo entre el mapa, el histograma y la curva individual.

**Resonancia y sensado de masa**
- **Sintonía térmica**: ajuste del oscilador armónico (SHO) al espectro de ruido térmico → **f₀, Q, k**.
- **Serie de evaporación**: sigue el desplazamiento de resonancia f(t) → masa añadida Δm(t), tasa de evaporación y ajuste de la **ley d²**.

**Metrología de imagen**
- Rugosidad **ISO 25178** (Sa, Sq, Sz…), perfiles de línea interactivos, nivelado (plano / polinómico / por filas).
- **KPFM / CPD** con función de trabajo de la muestra, detección de granos, análisis espectral (PSD radial, dimensión fractal, longitud de correlación).

**Operaciones recientes para fuerza e imagen**

- **NID en Fathom.** Longitud adquirida por rama, inspección por muestra, zoom rectangular, ejes y estilos de curva ajustables. El revisor de adhesión permite decidir inclusiones y exportar trazas completas. Ventanas automáticas propone escalones o contacto Hertz por curva y genera figuras indexadas con SHA-256. [Flujo NID](docs/getting-started/nid-review.md)
- **Fuerza en el núcleo.** Calibración, separación, línea base, detección de contacto por consenso, ajuste con diagnóstico de fiabilidad, viscoelasticidad temporal y herramientas SMFS. El trabajo firmado sigue el orden de adquisición y conserva los retrocesos de la coordenada. [API de fuerza](docs/api.md#force-data) · [Semántica de coordenadas](docs/architecture/FORCE_COORDINATE_SEMANTICS.md)
- **Imagen.** Familias de procesado comparadas por operación con Gwyddion 2.71, incluidas variantes de nivelación, corrección de filas y cicatrices, estimación de fondo, filtros de vecindad y derivadas. [Registro de capacidades y evidencia](docs/parity/CAPABILITY_LEDGER.md)
- **Procedencia.** `analyze` genera un manifiesto de ejecución con SHA-256, parámetros, versiones y avisos. Fathom conserva recetas de análisis en exportaciones compatibles y verifica la identidad de la adquisición guardada en proyectos con hash. [Flujo reproducible](docs/getting-started/first-analysis.md)

**Ingeniería y confianza**
- **Parámetros visibles** en los flujos que los exponen: selección de canal, modelo, geometría de punta, ventanas y umbrales.
- **Exportación con fidelidad científica**: tablas de curvas, mapas, figuras, recetas y metadatos según el flujo. Conserva los avisos, las celdas ausentes y el denominador de curvas.
- **Extensibilidad por *entry-points***: formatos, análisis y perspectivas nuevos se registran **sin tocar el núcleo**.
- **Personalización visual**: temas con presets (Grafito, Papel, NanoSurf oro, Nord, Dracula, Solarized, Gruvbox), acento y tipografía, con vista previa en vivo.

---

## Galería de perspectivas

Fathom expone **doce perspectivas**. Cada una es una vista completa —paneles, controles y lienzos— enfocada en una tarea. Se cambia de perspectiva desde la barra superior o con la paleta de comandos (`Ctrl+K`).

<table>
<tr>
<td width="50%"><img src="docs/assets/worked-examples/fathom_force.png" alt="Fathom muestra un ajuste de contacto sobre curvas sintéticas, con residuos y módulo"></td>
<td width="50%"><img src="docs/assets/worked-examples/fathom_map.png" alt="Mapa de módulo sobre un volumen sintético de 16 por 16 curvas y su histograma"></td>
</tr>
<tr>
<td align="center"><b>Curva de fuerza</b> — ajuste de contacto con módulo, incertidumbre, residuos y exportación científica.</td>
<td align="center"><b>Mapa</b> — mapa de módulo de un force-volume con histograma de población y colormap perceptual.</td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/worked-examples/fathom_resonance.png" alt="Pico de resonancia en un espectro térmico sintético en Fathom"></td>
<td width="50%"><img src="docs/assets/worked-examples/fathom_evaporation.png" alt="Series sintéticas de frecuencia de resonancia y masa añadida en Fathom"></td>
</tr>
<tr>
<td align="center"><b>Sintonía térmica</b> — ajuste SHO del ruido térmico → f₀, Q y k.</td>
<td align="center"><b>Evaporación</b> — sensado de masa por desplazamiento de frecuencia: f(t), Δm(t) y ley d².</td>
</tr>
<tr>
<td width="50%"><img src="docs/assets/worked-examples/fathom_adhesion.png" alt="Fathom muestra las curvas del NID, la referencia de adhesión y las decisiones de inclusión"></td>
<td width="50%"><img src="docs/assets/worked-examples/fathom_grains.png" alt="Segmentación de partículas sobre una topografía sintética en Fathom"></td>
</tr>
<tr>
<td align="center"><b>Adhesión por curva</b> — revisión de retracción en el NID público, con avisos y decisiones de inclusión.</td>
<td align="center"><b>Granos</b> — detección de partículas con estadística (conteo, diámetro, cobertura).</td>
</tr>
</table>

La captura de Imagen de la portada usa el escaneo público de Lancaster. La
revisión de adhesión usa la adquisición Nanosurf de NSFopen. Las otras vistas
de la tabla usan entradas sintéticas deterministas.
[Ejemplo de adhesión y figura exportada](docs/getting-started/nid-review.md) ·
[Ventanas automáticas en Fathom](docs/getting-started/fathom-quick-start.md#force-map-windows)

<details>
<summary><b>Las doce perspectivas, en una tabla</b></summary>

| Perspectiva | Para qué sirve |
|-------------|----------------|
| **Imagen** | Topografía: nivelado (plano/polinomio/filas), colormap, perfil de línea, rugosidad ISO 25178 y KPFM. |
| **Granos** | Detección de partículas con estadística (conteo, diámetro, cobertura, densidad). |
| **Espectral** | PSD radial, dimensión fractal y longitud de correlación. |
| **Sintonía térmica** | Resonancia por ruido térmico → f₀, Q, k por ajuste SHO y equipartición. |
| **Evaporación** | Serie temporal de sensado de masa: f(t) → Δm, tasa de evaporación, ley d². |
| **Curva de fuerza** | Ajuste de contacto (Hertz…JKR) con incertidumbre, residuos y exportación. |
| **SMFS** | Eventos de ruptura + ajuste de cadena WLC/FJC por evento, con QC e histograma. |
| **Mapa** | Mapas de propiedades de un force-volume + histograma + exportación. |
| **Batch** | Procesa carpetas de curvas **y** mapas de fuerza → tabla resumen científica. |
| **Figura** | Editor WYSIWYG de figuras de publicación (anotaciones, barra de escala, colorbar). |
| **Vista 3D** | Superficie con iluminación (*hillshade*) y exageración Z visual. |
| **Simulador** | Gemelo digital educativo del cantiléver (espectro de ruido térmico). |

</details>

---

## Instalación

El código de este repositorio declara `0.1.5.dev0`. La última versión etiquetada
en GitHub es `0.1.4`, y PyPI distribuye `0.1.2`. Para reproducir las funciones de
esta página, instala desde el clon y registra su revisión Git. Requisitos del
núcleo: Python ≥ 3.11, NumPy ≥ 2.0 y SciPy ≥ 1.14.

```bash
git clone https://github.com/kegouro/spmkit.git
cd spmkit
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[gui]"    # núcleo, CLI y Fathom
spmkit --version
spmkit --help
```

Para un servidor sin escritorio usa `python -m pip install -e .`. En Windows
PowerShell, activa con `.venv\Scripts\Activate.ps1`. Usa `".[all]"` para el
conjunto de extras enumerado por el proyecto. El paralelismo Joblib y la
exportación a DataFrame tienen extras propios. La ruta GPU requiere CuPy
instalado en un entorno CUDA compatible.
[Versiones, opciones y verificación](docs/getting-started/installation.md)

Las dependencias pesadas son **extras opcionales**, de modo que el motor base queda liviano:

| Extra | Habilita |
|-------|----------|
| `gui` | Fathom (PyQt6, pyqtgraph, matplotlib). |
| `afm` | Lectores de la cola larga vía `afmformats` (JPK QI, `.ibw`, HDF5, NT-MDT…). |
| `jpk` | Curvas de fuerza JPK en formato TIFF (`tifffile`). |
| Núcleo | Detección de granos y ajustes SHO con SciPy, incluido en la instalación base. |
| `parallel`, `pandas` | Joblib para el pipeline por curvas y exportación a DataFrame, respectivamente. |
| `hdf5` | Lectura/escritura HDF5 (`h5py`). |
| `gwy` | Interoperabilidad con Gwyddion (`.gwy`). |
| `report` | Reportes HTML/PDF (`jinja2` + `viz`). |
| `viz` | Figuras de publicación (`matplotlib`, `cmcrameri`, *scalebars*). |

[Guía de usuario](docs/user-guide.md) · [PDF imprimible](docs/user-guide.pdf)

---

## Inicio rápido

**Como biblioteca de Python**

```python
from spmkit import load
from spmkit.core.analysis import roughness, leveling

data = load("scan.nid")                   # → SPMData (canales en unidades físicas)
ch = leveling.plane_fit(data["Z-Axis"])   # corrige la inclinación
print(roughness.statistics(ch))           # Sa, Sq, Sz… (ISO 25178)
```

```python
from spmkit.core.io import load_any
from spmkit.core.analysis import forcecurve

vol, kind = load_any("indent.jpk-force", kind="force")
assert kind == "force"
seg = vol.curve(0).extend                  # segmento de aproximación
# Ejemplo para una curva JPK con fuerza y separación calibradas.
assert seg.force is not None and seg.separation is not None
fit = forcecurve.fit_force_curve(seg.separation, seg.force, model="dmt", tip_radius=5e-6)
print(fit.young_modulus, fit.r_squared)   # módulo de Young y bondad de ajuste
```

**Como aplicación de escritorio**

```bash
spmkit workspace scan.nid     # abre Fathom en el archivo indicado
```

**Desde la línea de comandos**

```bash
spmkit info scan.nid                     # metadatos del instrumento
spmkit forcecurve indent.jpk-force --tip-radius 5e-6  # radio en metros, usa el de tu sonda
spmkit forcemap volume.jpk-qi-data --pipeline -o mapa.csv    # mapa de módulo de un force-volume
spmkit evaporation ./serie_termica/      # sensado de masa por evaporación
spmkit convert scan.nid scan.gwy         # transcribe a Gwyddion
```

---

## Tutoriales

| Etapa | Material | Datos y salida |
|---|---|---|
| 1 · Primer análisis | [CLI sin datos externos y AFM experimental](docs/getting-started/first-analysis.md) | NPZ sintético y un `.spm` público. Rugosidad, perfil, manifiesto y comparación visual del nivelado. |
| 2 · Primeros pasos en Fathom | [Inicio de Fathom](docs/getting-started/fathom-quick-start.md) | Elección de canal, ruta del lector, proyecto y exportación. |
| 3 · Fuerza NID | [Escalones manuales](docs/getting-started/escalones-nid-fathom.md) · [Guía P0 (PDF)](docs/getting-started/guia-p0-nid.pdf) · [Adhesión, batch y figuras](docs/getting-started/nid-review.md) | NID de NSFopen con 100 curvas. Selección de muestras, JSONL de escalones, adhesión en nN y trazabilidad por curva. |
| 4 · Fuerza JPK | [ForceScan 2.0 y calibración](examples/jpk_forcescan2_reader_golden_path.md) · [Trabajo firmado](examples/force_path_work_real_curve.md) | Curva CC0 de hidrogel PAAm. Inspección de calibración y cálculo de trabajo en julios por trayectoria. |
| 5 · Flujos avanzados | [Manual](docs/user-guide.md#8-endtoend-workflows) · [Flujos del ecosistema](docs/ecosystem/workflows/index.md) · [Contrastes públicos de fuerza](docs/validation/force-steps-public/README.md) | Resonancia, evaporación, KPFM, PSD, lotes, comparación externa y extensiones. |

[Índice completo de tutoriales](docs/getting-started/tutorials.md)

![Topografía AFM experimental antes y después de sustraer un plano, con una vista ampliada de la escala de alturas residuales](docs/assets/worked-examples/afm-plane-leveling.png)

*Topografía experimental de Lancaster, canal Height. Los dos primeros paneles
comparten escala en nm. El tercero muestra las alturas residuales en una escala
más fina.* [Datos, unidades y código de reproducción](docs/getting-started/first-analysis.md)


<details>
<summary><b>1. Analizar una curva de fuerza (módulo de Young)</b></summary>

1. `spmkit workspace indent.jpk-force` (o **Abrir…** en Fathom). El archivo se rutea a la perspectiva **Curva de fuerza**.
2. En el panel **Parámetros** (panel lateral en la vista actual) elige el **modelo** de contacto (Hertz esférico, DMT, JKR…), el **radio de punta** y el método de **contacto** (Conjunto o umbral).
3. El **Inspector** (derecha) muestra el módulo de Young, R², punto de contacto, adhesión e incertidumbre ± (Monte Carlo).
4. Para restringir el ajuste, activa **Región** y arrastra la ventana sobre la rama de carga.
5. **Exportar curva…** genera un CSV con el ajuste, unidades y la tabla separación/fuerza.

En la CLI, usa `spmkit forcecurve indent.jpk-force --model dmt --tip-radius 5e-6` para un radio medido de 5 µm. Documenta el eje de separación y la ventana; la receta de la CLI puede diferir de la sesión gráfica.
</details>

<details>
<summary><b>2. Mapa de módulo de un force-volume</b></summary>

1. Abre un force-volume (`.jpk-qi`, `.nid` de espectroscopía). Cambia a la perspectiva **Mapa**.
2. Elige la **Propiedad** (Módulo E, adhesión, disipación…), el **motor** (CPU rápido / pipeline) y el **colormap**.
3. **Calcular mapa** aplica el motor seleccionado al volumen. Las ramas de largo variable necesitan la ruta por curva. El **histograma** resume la población (mediana ± desviación).
4. Seleccionar un píxel del mapa muestra su curva individual en el Inspector (*linked brushing*).
5. **Exportar datos…** vuelca el mapa por punto con unidades y metadatos de la receta.

Equivale a: `spmkit forcemap volume.jpk-qi-data --pipeline -o mapa.csv`.
</details>

<details>
<summary><b>3. Constante de resorte por ruido térmico (Sintonía térmica)</b></summary>

1. Abre un espectro de sintonía térmica (`.nid`). Cambia a **Sintonía térmica**.
2. El ajuste **SHO** recupera **f₀** y **Q** del pico térmico; el instrumento suele traer sus propios valores para contraste.
3. Acota el **rango de frecuencia** alrededor del pico si hay modos vecinos.
4. **Calcular k (térmico)** integra ⟨x²⟩ = ∫ ASD² df sobre el rango y aplica equipartición con el factor de forma de modo χ editable.

> La comparación con una sintonía instrumental sirve para comprobar el ajuste
> en esa adquisición. La calibración experimental depende de las unidades de ASD,
> la banda integrada, la temperatura y el factor de modo.
> [Ejemplo SHO y alcance del método](docs/user-guide.md#84-thermal-tune-and-cantilever-calibration)
</details>

<details>
<summary><b>4. Sensado de masa por evaporación (serie temporal)</b></summary>

1. Cambia a la perspectiva **Evaporación** y pulsa **Abrir serie…**; elige una carpeta de espectros de sintonía térmica (uno por instante).
2. Fathom sigue la resonancia f(t) y deriva la **masa añadida** Δm(t) (arriba f, abajo Δm).
3. Ajusta la **posición de carga x/L** (de micrografías) y la **constante de resorte k**; todo recalcula en vivo.
4. El readout reporta Δm₀, k, f₀ desnuda, r₀, τ y el R² de la **ley d²** (evaporación limitada por difusión).
5. **Exportar CSV…** para el análisis posterior.

Equivale a: `spmkit evaporation ./serie_termica/ -o evaporacion.csv`.
</details>

---

## Referencia de la línea de comandos

```bash
spmkit --help
```

| Comando | Qué hace |
|---------|----------|
| `info` | Metadatos e inventario de canales del registro compacto de imagen. |
| `roughness` | Sa, Sq, Sz, Ssk y Sku del canal seleccionado. |
| `profile` | Perfil de línea entre dos coordenadas de píxel. |
| `psd` | Densidad espectral radial y estimaciones de rugosidad autoafín. |
| `grains` | Segmentación y estadísticas de partículas. |
| `analyze` | Análisis de imagen (rugosidad, KPFM…) de un canal. |
| `nanomech` | Ajuste de contacto de una curva de fuerza. |
| `forcecurve` | Ajusta un modelo de contacto a una curva via el lector de fuerza. |
| `force-steps` | Cuantifica escalones anotados en CSV y escribe una fila JSON por anotación. |
| `forcemap` | Mapa de propiedades de un force-volume. |
| `forcereport` | Reporte HTML/PDF de un force-volume. |
| `forceexport` | Exporta curvas/mapas de fuerza con fidelidad científica. |
| `fbatch` | Lote de curvas de fuerza de una carpeta → CSV. |
| `batch` | Lote de imágenes de una carpeta → CSV. |
| `jkr` | Ajuste JKR adhesivo (experimental, validado por recuperación). |
| `evaporation` | Serie de evaporación: f(t) → masa y tasa. |
| `figure` | Figura de publicación de un canal (PNG/SVG/PDF). |
| `convert` | Transcribe entre formatos (p. ej. `.nid` → `.gwy`). |
| `verify` | Verificación de trazabilidad byte a byte de un `.nid`. |
| `workspace` / `gui` | Abre Fathom. |

---

## Atajos de teclado

Toda acción está en la **paleta de comandos** (`Ctrl/⌘ + K`, búsqueda difusa). Los atajos más usados:

| Acción | Windows / Linux | macOS |
|--------|-----------------|-------|
| Paleta de comandos | `Ctrl + K` | `⌘ K` |
| Abrir curva o imagen | `Ctrl + O` | `⌘ O` |
| Guardar proyecto | `Ctrl + S` | `⌘ S` |
| Calcular mapa de propiedades | `Ctrl + M` | `⌘ M` |
| Exportar resultados (JSON) | `Ctrl + E` | `⌘ E` |
| Generar informe (HTML/PDF) | `Ctrl + Shift + R` | `⌘ ⇧ R` |
| Copiar resultados | `Ctrl + Shift + C` | `⌘ ⇧ C` |
| Fijar curva actual | `Ctrl + P` | `⌘ P` |
| Curva anterior / siguiente | `Ctrl + ←` / `Ctrl + →` | `⌘ ←` / `⌘ →` |
| Primera / última curva | `Ctrl + Home` / `Ctrl + End` | `⌘ Home` / `⌘ End` |
| Alternar tema claro/oscuro | `Ctrl + Shift + L` | `⌘ ⇧ L` |
| Personalizar apariencia | `Ctrl + Shift + A` | `⌘ ⇧ A` |

> En macOS, Qt mapea `Ctrl` a `⌘` automáticamente; los atajos se declaran una sola vez en [`gui/app_workspace.py`](src/spmkit/gui/app_workspace.py) y [`gui/shell/workspace.py`](src/spmkit/gui/shell/workspace.py).

---

## Dónde está cada función

Cada análisis del núcleo tiene un control visible en una perspectiva. Este mapa conecta la **función**, su **ubicación en la UI** y el **módulo del `core`** donde vive (para buscarlo en el repositorio):

| Función | Perspectiva · control | Módulo del núcleo |
|---------|-----------------------|-------------------|
| Nivelado (plano/polinomio/filas) | Imagen · dropdown *Nivelado* | [`core/analysis/leveling.py`](src/spmkit/core/analysis/leveling.py) |
| Rugosidad ISO 25178 | Imagen · panel *Análisis* | [`core/analysis/roughness.py`](src/spmkit/core/analysis/roughness.py) |
| Perfil de línea | Imagen · ROI en el lienzo | [`core/analysis/profiles.py`](src/spmkit/core/analysis/profiles.py) |
| KPFM / CPD | Imagen · canal en V + Φ de la punta | [`core/analysis/kpfm.py`](src/spmkit/core/analysis/kpfm.py) |
| Detección de granos | Granos · umbral | [`core/analysis/grains.py`](src/spmkit/core/analysis/grains.py) |
| PSD radial / fractal / correlación | Espectral · rango q | [`core/analysis/spectral.py`](src/spmkit/core/analysis/spectral.py) |
| Ajuste de contacto (Hertz…JKR) | Curva de fuerza · panel *Pipeline* | [`core/analysis/forcecurve.py`](src/spmkit/core/analysis/forcecurve.py) |
| JKR adhesivo | Curva de fuerza · modelo JKR | [`core/analysis/experimental.py`](src/spmkit/core/analysis/experimental.py) |
| SMFS (WLC / FJC) | SMFS · selector de modelo + umbrales | [`core/analysis/chain.py`](src/spmkit/core/analysis/chain.py) |
| Mapa de módulo (CPU/GPU) | Mapa · *Calcular mapa* | [`core/analysis/forcevolume_fast.py`](src/spmkit/core/analysis/forcevolume_fast.py) |
| Sintonía térmica (f₀ / Q) | Sintonía térmica · rango + *Calcular k* | [`core/analysis/resonance.py`](src/spmkit/core/analysis/resonance.py) |
| Calibración (InVOLS, k térmico) | Sintonía térmica / Pipeline · *Calcular* | [`core/analysis/calibration.py`](src/spmkit/core/analysis/calibration.py) |
| Serie de evaporación (Δm, ley d²) | Evaporación · *Abrir serie* | [`core/analysis/resonance.py`](src/spmkit/core/analysis/resonance.py) |
| Simulador del cantiléver | Simulador | [`core/analysis/simulation.py`](src/spmkit/core/analysis/simulation.py) |
| Figura de publicación | Figura · formulario del panel | [`core/viz/figure.py`](src/spmkit/core/viz/figure.py) |
| Exportación científica (CSV) | *Exportar…* en cada perspectiva | [`core/export/writers.py`](src/spmkit/core/export/writers.py) |
| Lote de carpetas (curvas / mapas) | Batch · *Abrir carpeta* | [`core/forcebatch.py`](src/spmkit/core/forcebatch.py) |

---

## Arquitectura

Tres capas estrictamente separadas. **`core/` es Python puro sin imports de interfaz**; `cli/` y `gui/` solo orquestan y presentan, e importan la API pública de `core`. Una prueba (`tests/test_architecture.py`) **hace cumplir** esta regla.

```mermaid
graph TD
    subgraph P["Presentación"]
        CLI["cli · línea de comandos"]
        GUI["gui · Fathom / PyQt6"]
    end
    subgraph N["spmkit.core · Python puro"]
        IO["io · lectores de formato"]
        ANALYSIS["analysis · operaciones numéricas"]
        MODELS["models · SPMData / ForceVolume"]
        EXPORT["export · CSV / JSON / HDF5"]
    end
    CLI --> ANALYSIS
    GUI --> ANALYSIS
    IO --> MODELS
    ANALYSIS --> MODELS
    ANALYSIS --> EXPORT
```

**Flujo de datos** — de un archivo de instrumento a un resultado trazable:

```mermaid
flowchart LR
    F["archivo .nid/.jpk/.gwy"] --> L["load_any · inspecciona y carga"]
    L --> M["SPMData / ForceVolume<br/>(unidades físicas)"]
    M --> A["analysis · dataclass inmutable de resultado"]
    A --> V["viz · figura de publicación"]
    A --> X["export · CSV con unidades"]
```

**Pipeline de una curva de fuerza** — la forma cerrada que comparten el ajuste escalar y el mapa vectorizado:

```mermaid
flowchart LR
    R["fuerza cruda"] --> B["orientar + corregir línea base"]
    B --> C["gate de contacto (k·σ)"]
    C --> D["punto de contacto por ajuste conjunto"]
    D --> E["ajuste F = A·δⁿ"]
    E --> Y["módulo de Young + R² + incertidumbre"]
```

**Modelo de datos** ([`core/models`](src/spmkit/core/models)):

- **`SPMChannel`** — un canal 2D en unidades físicas: `.data`, `.unit`, `.x_range`/`.y_range` (metros), `.direction`, `.metadata`.
- **`SPMData`** — colección de canales; acceso por nombre `data["Height"]`.
- **`ForceVolume`** / **`ForceCurve`** / **`ForceSegment`** — la jerarquía de espectroscopía de fuerza, calibrable y picklable.

**Registro de módulos de la GUI** (MVVM) — una perspectiva es un `ModuleSpec` (ViewModel observable + panel Qt) descubierto por *entry-points*; ver [Extensibilidad](#extensibilidad).

---

## Formatos soportados

| Extensión | Origen | Soporte |
|-----------|--------|---------|
| `.nid` | NanoSurf clásico | Imagen y fuerza en variantes demostradas. Incluye comparaciones de orientación, trazabilidad byte a byte y comparación de fuerza/altura con NSFopen sobre el NID público. |
| `.gwy` | Gwyddion | Lectura y escritura nativa. |
| `.nhf` | NanoSurf HDF5 | Lectura (experimental). |
| `.spm` / `.00N` | Bruker / Nanoscope | Imagen Nanoscope III `.spm` — soporte **parcial**; seis archivos demostrados contra Gwyddion 2.71 a precisión de matriz. `.00N` no fue evaluado en este hito. |
| `.jpk-force`, `.jpk` | JPK Instruments | Lector nativo de curvas. Incluye ForceScan 2.0 con perfil `lcd-info`. |
| `.jpk-qi-data`, `.jpk-force-map`, `.jpk-qi-series` | JPK Instruments | Mapas de fuerza vía `afmformats` (extra `afm`). |
| JPK-TIFF | JPK (exportación TIFF) | Curvas de fuerza detectadas **por contenido** (extra `jpk`). |
| `.ibw` | Asylum / Igor Binary Wave | Lector nativo limitado a imágenes IBW v5 little-endian FP32 2D con el perfil admitido. Otros casos pueden usar el adaptador `afmformats`. |
| `.npz` | SPM-Kit Phantoms | Intercambio sintético con claves y unidades declaradas. |
| HDF5, NT-MDT y otros | Varios | Rutas experimentales vía `afmformats` (extra `afm`). |

La API compacta `spmkit.load` y la CLI de imagen admiten `.nid`, `.nhf`,
`.gwy` y el `.npz` de SPM-Kit. Para detección por contenido, `.spm`, `.ibw`
nativo y fuerza, usa `spmkit.core.io.inspect_any` y `load_any` o Fathom.
Mantén adquisiciones de laboratorio y descargas en un directorio de trabajo.
El NID público de NSFopen se conserva como fixture con su licencia.
[Matriz de formatos](docs/FILE_FORMATS.md)

---

## Extensibilidad

Fathom está diseñado para que **añadir capacidades sea un trámite corto**, sin tocar el núcleo. Tres puntos de extensión, cada uno por *entry-points* en tu propio paquete. Guía completa: **[docs/extending.md](https://kegouro.github.io/spmkit/extending/)**.

### 1. Un formato de archivo nuevo

```python
# mi_plugin/lector.py
from spmkit.core.models import SPMData, SPMChannel

class MiLector:
    extensions = (".miext",)
    def inspect(self, path): ...            # capacidades (imagen/fuerza) — barato
    def load(self, path, kind=None):        # → SPMData / ForceVolume
        return SPMData(channels=(SPMChannel(name="Z", data=z, unit="m",
                                            x_range=1e-6, y_range=1e-6),))
```

```toml
# pyproject.toml de tu plugin
[project.entry-points."spmkit.plugins.v1"]
mi_formato = "mi_plugin.lector:MiLector"
```

### 2. Un análisis nuevo

Va en `core/analysis/` (Python puro, **sin UI**) y devuelve un dataclass inmutable. Si es un modelo físico, **entra con su prueba de recuperación** (ver [Validación](#validación-científica)).

### 3. Una perspectiva nueva

**Añadir una perspectiva = añadir un `ModuleSpec`:**

```python
from spmkit.gui.extensions import ModuleSpec, PanelSpec, PerspectiveSpec

MI_MODULO = ModuleSpec(
    name="mi_modulo",
    panels=(PanelSpec("mi_panel", "Mi análisis", _fabrica_del_panel),),
    perspectives=(PerspectiveSpec("mi", "Mi análisis", ("navigator", "mi_panel")),),
)
```

```toml
[project.entry-points."spmkit.gui.modules"]
mi_modulo = "mi_plugin.gui:MI_MODULO"
```

Al instalar tu plugin, la perspectiva aparece en la barra de Fathom **sin modificar spmkit**. Este es el mecanismo que convierte a `spmkit` en un *host* multi-física y a Fathom en una de sus extensiones.

---

## Validación científica

Los modelos cuentan con pruebas de recuperación numérica de alcance específico: se generan datos sintéticos con parámetros conocidos y ruido controlado, y se comparan los ajustes dentro de tolerancias declaradas. El nivel de evidencia de cada capacidad se registra por separado ([`tests/validation/test_recovery.py`](tests/validation/test_recovery.py)).

| Modelo / análisis | Se recupera | Tolerancia |
|-------------------|-------------|-----------|
| Contacto (Hertz / DMT) | Módulo de Young | < 2 % con 1 % de ruido |
| WLC / FJC | Longitud de contorno, persistencia / Kuhn | < 1 % |
| JKR adhesivo | E\*, trabajo de adhesión | < 2 % (E\*), límite Hertz w = 0 |
| Relajación SLS | Tiempo característico τ | < 4 % |
| Sintonía térmica (SHO) | f₀, Q, k | Pruebas numéricas y comparación instrumental acotada. [Alcance](docs/theory/resonance.md) |

Además del *round-trip* de formatos (correlación de **precisión de máquina** contra Gwyddion), el lector `.nid` incluye **trazabilidad byte a byte** (`spmkit verify`). La integración continua cubre pruebas de núcleo, validación y GUI (esta última *offscreen*) en Python 3.11 y 3.12; la reproducción local completa requiere los extras correspondientes.

### Hito Nanoscope SPM v0.1

El lector nativo limitado para Nanoscope III `.spm` reprodujo contra Gwyddion 2.71
las matrices de seis archivos experimentales demostrados (cuatro `DEVELOPMENT` y
dos `EXTERNAL_CONFIRMATION`) con delta máximo y RMS de píxel de `0.0 nm`. Las
comparaciones Sa/Sq/Sz fueron 12/12 y 6/6 dentro de la tolerancia congelada. Es
evidencia `LEVEL 2 NUMERICALLY_VERIFIED` para este alcance limitado, no soporte
universal del formato ni validación física. La confirmación Lancaster fue
prerregistrada pero no ciega porque el *preflight* expuso métricas antes de la
implementación; no hay un blind holdout. Véase la [auditoría final](https://github.com/kegouro/spmkit-validation/blob/1fdc21b45841434758d256ea3b4be77910b74073/docs/campaigns/nanoscope_spm_parser_pilot_v0.1_audit.md).

### Hito de validación cruzada Gwyddion v0.1

El wheel publicado de SPMKit 0.1.4 fue evaluado como sistema bajo prueba mediante
un arnés externo y un protocolo congelado. Se ejecutaron seis superficies
sintéticas `binary64` de campo completo tanto con SPMKit como con una referencia
basada en las bibliotecas de Gwyddion 2.71, instalada desde su release upstream
verificada en un prefijo aislado.

Las métricas Sa, Sq y Sz produjeron 18/18 comparaciones conformes, sin fallos,
errores ni resultados inconclusos. La repetición local reprodujo los 18 valores,
resultados, unidades y hashes de entrada. Los tests negativos de independencia
pasaron 8/8 y los tests de manipulación pasaron 7/7.

| Campaña | Sistema de referencia | Casos | Comparaciones | Resultado | Claim |
| --- | --- | ---: | ---: | ---: | --- |
| Rugosidad sintética v0.1 | Gwyddion 2.71 | 6 | 18 | 18 PASS | Level 3 |
| Nanoscope SPM v0.1 | Gwyddion 2.71 | 6 archivos experimentales demostrados | 18 | 18 dentro de tolerancia | Level 2 |

Esto respalda claims limitadas `LEVEL 3 CROSS_VALIDATED` para Sa, Sq y Sz dentro
del alcance sintético evaluado. No constituye validación física, validación con
datos reales, blind holdout, Level 5, autenticidad criptográfica ni equivalencia
general con Gwyddion. La referencia usa las bibliotecas de Gwyddion mediante un
wrapper congelado escrito por el harness; la acumulación de Sa reside en ese
wrapper. Esta campaña no accedió a datos reales ni holdout. La campaña Nanoscope
sí trabajó con seis archivos experimentales demostrados, pero tuvo
`ACCIDENTAL_PRE_FREEZE_UNBLINDING` y no es blind holdout; el Level 3 nuevo no
corresponde al parser Nanoscope general. Véase el
[registro canónico de la campaña](https://github.com/kegouro/spmkit-validation/blob/2a3d6c780722a79cb19c079cec0476969267b10b/evidence/phase01e-gwyddion/gate-results.json).

---

## Desarrollo y calidad

```bash
make dev        # instalación editable con extras dev + gui + hdf5 y hooks de pre-commit
make check      # lint + tipos + pruebas; CI añade formato, GUI y documentación
make gui        # lanza Fathom
```

- **Tipos**: `mypy` estricto sobre `core` (`disallow_untyped_defs`). **Estilo**: `black` y `ruff` a 100 columnas.
- **Pruebas**: `tests/core/` (unitarias), `tests/validation/` (trazabilidad científica), `tests/gui/` (offscreen, requieren los extras `gui` + `test-gui`).
- **Convención**: todo análisis numérico vive en `src/spmkit/core/`; `cli/` y `gui/` solo lo invocan. Ver [Arquitectura](docs/ARCHITECTURE.md) y [Contribuir](CONTRIBUTING.md).

## Agradecimientos

Tomás Corrales y el SPM Lab de la Universidad Técnica Federico Santa María proporcionaron datasets experimentales seleccionados y contexto de laboratorio durante el desarrollo y la evaluación de SPM-Kit.

María Saavedra Fredes y Benjamin Schleyer ayudaron a localizar y compartir datasets candidatos para la campaña de validación.

### Reproducir los medios de este README

Los medios actuales combinan el NID público de NSFopen, el escaneo AFM público
de Lancaster y entradas sintéticas deterministas. Los generadores usan lectores,
análisis, gráficos y vistas de SPM-Kit. Instala `".[gui]"` desde el clon.

```bash
scan=/ruta/a/figure2b_04231728.0_00001.spm
MPLBACKEND=Agg python scripts/gen_worked_figures.py --topography "$scan"
QT_QPA_PLATFORM=offscreen python scripts/gen_docs_media.py --topography "$scan"
```

[Inventario, licencias, sumas SHA-256 y medios históricos](docs/assets/worked-examples/README.md)

---

## Citar

Si usas SPM-Kit o Fathom en una publicación, cítalo según [`CITATION.cff`](CITATION.cff).

<br>
<div align="center">

[![DOI](https://zenodo.org/badge/1270254374.svg)](https://zenodo.org/badge/latestdoi/1270254374)

<sub>Estructurado bajo el <b><a href="https://kegouro.github.io">Pharos Project</a></b> — infraestructura científica sin barreras computacionales.</sub>
<br>
<sub>José Labarca Baeza · Proyecto independiente en el contexto del SPM Lab, UTFSM · Licencia MIT © 2026</sub>

</div>


Install from a clean clone on macOS/Linux: [portable setup](docs/getting-started/macos.md).
Recovered capabilities and scoped verification: [consolidation report](docs/ecosystem/consolidation-20261121.md).
