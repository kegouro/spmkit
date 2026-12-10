# Referencia CLI

spmkit expone una CLI construida con [Typer](https://typer.tiangolo.com/) y [Rich](https://github.com/Textualize/rich).

```bash
spmkit --help
```

---

Los comandos de imagen usan el registro compacto (`.nid`, `.nhf`, `.gwy` y
el `.npz` de SPM-Kit). Los comandos de fuerza usan la ruta que indica cada
sección. Véase la [matriz de formatos](FILE_FORMATS.md).

## Opciones globales

| Opción | Descripción |
|--------|-------------|
| `--version`, `-V` | Muestra la versión y sale |
| `--help` | Muestra ayuda |

---

## `spmkit info`

Muestra metadatos y canales del archivo.

```bash
spmkit info FILE
```

**Argumentos:**

| Argumento | Descripción |
|-----------|-------------|
| `FILE` | Archivo del registro compacto de imagen |

**Ejemplo:**

```bash
spmkit info scan.nid
```

Salida (tabla Rich):

```
          scan.nid  ·  formato nid
┌──────────────────┬───────────┬───────────┬────────┬────────────────┐
│ Canal            │ Dirección │ Forma     │ Unidad │ Tamaño X·Y     │
├──────────────────┼───────────┼───────────┼────────┼────────────────┤
│ Z-Axis           │ forward   │ 256×256   │ m      │ 5.00×5.00 µm   │
│ Z-Axis           │ backward  │ 256×256   │ m      │ 5.00×5.00 µm   │
│ Phase            │ forward   │ 256×256   │ °      │ 5.00×5.00 µm   │
│ CPD              │ forward   │ 256×256   │ V      │ 5.00×5.00 µm   │
└──────────────────┴───────────┴───────────┴────────┴────────────────┘
```

---

## `spmkit roughness`

Calcula parámetros de rugosidad areal (ISO 25178).

```bash
spmkit roughness FILE [OPTIONS]
```

**Argumentos:**

| Argumento | Descripción |
|-----------|-------------|
| `FILE` | Archivo `.nid` o `.nhf` |

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Z-Axis` | Canal a analizar |
| `--level`, `-l` | `plane` | Nivelación: `plane` \| `poly` \| `none` |

**Ejemplo:**

```bash
spmkit roughness scan.nid -c Z-Axis --level plane
```

Salida:

```
   Rugosidad · Z-Axis (m)
┌───────────┬──────────────┐
│ Parámetro │        Valor │
├───────────┼──────────────┤
│ Sa        │    2.388e-08 │
│ Sq        │    3.901e-08 │
│ Sz        │    2.205e-07 │
│ Ssk       │       2.4395 │
│ Sku       │       8.2629 │
└───────────┴──────────────┘
```

---

## `spmkit analyze`

Pipeline completo: rugosidad (+ KPFM si hay canal CPD) → CSV + JSON.

```bash
spmkit analyze FILE [OPTIONS]
```

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--output`, `-o` | `./results` | Carpeta de salida |
| `--channel`, `-c` | `Z-Axis` | Canal de topografía |
| `--cpd-channel` | `CPD` | Canal KPFM |
| `--level`, `-l` | `plane` | Nivelación |
| `--tip-wf` | — | Función de trabajo de la punta (eV) |

**Ejemplo:**

```bash
spmkit analyze scan.nid --output ./out --tip-wf 4.8
```

Genera:

- `out/scan_roughness.csv` y `out/scan_roughness.json`
- `out/scan_run_manifest.json` con SHA-256, versión, parámetros y avisos
- `out/scan_kpfm.csv` y `out/scan_kpfm.json` (si existe canal CPD)

---

## `spmkit nanomech`

Ajusta una curva fuerza-distancia a partir del canal de espectroscopía de
un NID. Para JPK y el pipeline por curvas, usa [`forcecurve`](#spmkit-forcecurve).

```bash
spmkit nanomech FILE [OPTIONS]
```

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Deflection` | Canal de fuerza (N) |
| `--curve` | `-1` | Índice de curva (`-1` = la del centro) |
| `--tip-radius` | `10e-9` | Radio de punta (m) |
| `--model` | `sphere` | Modelo: `sphere` \| `paraboloid` \| `cone` |
| `--spring-constant` | — | Constante de resorte del cantiléver (N/m) |

**Ejemplo:**

```bash
spmkit nanomech spec.nid --tip-radius 10e-9 --model dmt --contact-method rov
```

Salida *(valores ilustrativos con datos de ejemplo)*:

```
     Nanomecánica · curva 50/100 · dmt
┌──────────────────────┬────────────────────┐
│ Parámetro            │              Valor │
├──────────────────────┼────────────────────┤
│ Módulo de Young      │   4.50 ± 0.08 MPa  │
│ R²                   │            0.99921 │
│ Punto de contacto    │           12.45 nm │
│ Adhesión             │            3.21 nN │
│ RMSE                 │          1.234e-11 │
│ Puntos ajustados     │                214 │
└──────────────────────┴────────────────────┘
```

`--model` acepta `sphere`, `paraboloid`, `cone` y `dmt` (Hertz con adhesión);
`--contact-method` acepta `threshold` (rápido) o `rov` (robusto al ruido).

---

## `spmkit grains`

Detecta granos o partículas y muestra estadísticas de tamaño.

```bash
spmkit grains FILE [OPTIONS]
```

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Z-Axis` | Canal de topografía |
| `--threshold`, `-t` | auto | Umbral de altura en unidades del canal |
| `--min-size` | `4` | Tamaño mínimo del grano en píxeles |
| `--relative-height` | `0.5` | Fracción para umbral automático (0..1] |

**Ejemplo:**

```bash
spmkit grains scan.nid --min-size 10
```

---

## `spmkit batch`

Procesa todos los archivos SPM de una carpeta y genera una tabla resumen CSV.

```bash
spmkit batch FOLDER [OPTIONS]
```

**Argumentos:**

| Argumento | Descripción |
|-----------|-------------|
| `FOLDER` | Carpeta con archivos `.nid`, `.nhf` o `.gwy` |

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Z-Axis` | Canal a procesar |
| `--output`, `-o` | `batch_summary.csv` | Archivo CSV de salida |

**Ejemplo:**

```bash
spmkit batch ./medidas/ --output summary.csv
```

---

## `spmkit figure`

Exporta una figura de publicación con barra de escala y colormap científico.

```bash
spmkit figure FILE [OPTIONS]
```

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Z-Axis` | Canal a visualizar |
| `--output`, `-o` | `figure.png` | Archivo de salida (`.png`, `.svg`, `.pdf`) |
| `--colormap` | `gold` | Colormap (colormaps Crameri disponibles) |
| `--title` | (nombre del canal) | Título de la figura |

**Ejemplo:**

```bash
spmkit figure scan.nid -c Z-Axis -o topografia.svg --colormap tokyo
```

---

## `spmkit convert`

Convierte entre formatos (`.nid` → `.gwy`, `.nid` → `.h5`, etc.).

```bash
spmkit convert INPUT OUTPUT
```

**Formatos de salida soportados:**

| Extensión | Formato |
|-----------|---------|
| `.gwy` | Gwyddion (abre en Gwyddion directamente) |
| `.h5`, `.hdf5` | HDF5 |

**Ejemplo:**

```bash
spmkit convert scan.nid scan.gwy
```

---

## `spmkit evaporation`

Sensado de masa por evaporación: sigue f(t) → masa y tasa de evaporación. Ajusta la ley d² (evaporación limitada por difusión).

```bash
spmkit evaporation FOLDER [OPTIONS]
```

**Argumentos:**

| Argumento | Descripción |
|-----------|-------------|
| `FOLDER` | Carpeta con espectros de thermal tuning (archivos `.nid`) |

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--spring-constant`, `-k` | (del archivo) | Constante de resorte (N/m) |
| `--position`, `-x` | `1.0` | Posición de carga x/L |
| `--output`, `-o` | — | CSV de salida |

**Ejemplo:**

```bash
spmkit evaporation ./tuning_series/ -k 0.3 --output evap.csv
```

---

## `spmkit profile`

Extrae un perfil bilineal. Los puntos de entrada son `(x, y)` en píxeles desde
cero, con `x` en la columna e `y` en la fila. El CSV conserva distancia ya
escalada, valores del canal y las unidades del perfil. Especifica el nivelado
aplicado y, si el nombre se repite, la dirección o el grupo.

```bash
spmkit profile scan.nid -c Z-Axis --x0 5 --y0 10 --x1 45 --y1 32 --n 80 -o profile.csv
```

## `spmkit psd`

Análisis espectral: dimensión fractal, exponente de Hurst y longitud de correlación.

```bash
spmkit psd FILE [OPTIONS]
```

**Opciones:**

| Opción | Por defecto | Descripción |
|--------|-------------|-------------|
| `--channel`, `-c` | `Z-Axis` | Canal a analizar |

**Ejemplo:**

```bash
spmkit psd scan.nid -c Z-Axis
```

Salida:

```
   Espectral · Z-Axis · scan.nid
┌────────────────────────────┬───────────┐
│ Parámetro                  │     Valor │
├────────────────────────────┼───────────┤
│ Dimensión fractal D        │    2.3142 │
│ Exponente de Hurst H       │    0.6858 │
│ Pendiente β (PSD)          │   -2.3716 │
│ R² (ajuste log-log)        │    0.9921 │
│ Longitud de correlación    │  312.45 nm│
└────────────────────────────┴───────────┘
```

---

## `spmkit gui`

Lanza la interfaz gráfica (requiere el extra `gui`).

```bash
spmkit gui
```

!!! tip
    Si ves `ImportError`, instala el extra: `pip install "spmkit[gui]"`

---

## `spmkit verify`

`spmkit verify scan.nid` audita la estructura, el alcance de bytes y las
propiedades numéricas de los canales NID. Devuelve un código distinto de cero
si falla una comprobación. Conserva el archivo original y el diagnóstico.

## `spmkit workspace`

`spmkit workspace [FILE]` abre Fathom directamente. La opción de compatibilidad
`spmkit gui --legacy` abre la interfaz anterior.

## `spmkit forcecurve`

`spmkit forcecurve FILE --curve 0 --model sphere --tip-radius 5e-6` ajusta una
curva de fuerza mediante un pipeline. La selección de curva empieza en cero.
Usa el radio medido en metros y revisa calibración, eje y calidad de ajuste.
La tabla muestra módulo en kPa, adhesión en nN y, cuando se calcula, disipación en fJ.

## `spmkit forcemap`

`spmkit forcemap FILE --tip-radius 5e-6 -o modulus.csv -f properties.png`
calcula propiedades de un volumen. El CSV contiene el mapa de Young en Pa.
`--pipeline` elige la receta por curva. El motor vectorizado `--fast`
requiere ramas de aproximación con igual número de muestras.
Para la ruta rápida usa `--backend cpu` o `--backend gpu` con CuPy y CUDA
compatibles. Contrasta los conteos de curvas resultantes con los de adquisición.

## `spmkit forcereport`

`spmkit forcereport FILE --tip-radius 5e-6 --formats html,latex -o report`
produce el informe de fuerza a partir de un lector compatible.
`--formats html,pdf` es el valor predeterminado. El PDF requiere una cadena
LaTeX disponible. Instala el extra `report`.

## `spmkit forceexport`

`spmkit forceexport FILE --tip-radius 5e-6 -o export --no-report` escribe un
paquete con mapas, tabla por curva y resumen. Esta ruta rápida requiere
ramas de aproximación de igual longitud. Omite `--no-report` para solicitar
HTML/PDF. [Guía de fuerza y recetas](force-spectroscopy.md)

## `spmkit force-steps`

`spmkit force-steps annotations.csv > steps.jsonl` procesa columnas
`source,curve,branch,cycle,boundary,window`. La ruta de origen se resuelve
respecto del CSV. Los índices empiezan en cero. La frontera es la primera
muestra posterior al salto. Conserva todas las filas, incluido el motivo de
cualquier rechazo. El comando sale con código 1 si alguna fila fue rechazada.
[Ejercicio con el NID público](getting-started/nid-review.md#3-try-a-reproducible-annotated-force-step-measurement)

## `spmkit fbatch`

`spmkit fbatch FOLDER --tip-radius 5e-6 -o batch.csv` aplica una receta de
fuerza y conserva un resultado por archivo. Usa `--recipe` para cargar YAML
o `--parallel` con el extra `parallel`. Revisa curvas válidas y errores por
adquisición antes de comparar medianas.

## `spmkit jkr`

`spmkit jkr FILE --curve 0 --tip-radius 5e-6 --poisson 0.3` ejecuta el
modelo adhesivo experimental que usa la CLI. Requiere una curva calibrada
y devuelve el módulo y el trabajo de adhesión bajo los supuestos de JKR.
Consulta su alcance en el [estado científico](scientific-status.md).
