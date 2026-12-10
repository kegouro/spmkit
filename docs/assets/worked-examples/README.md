# Worked-example media and provenance

The figures and Fathom captures in this directory were generated on macOS
(Apple Silicon), with Python 3.12 and SPM-Kit `0.1.5.dev0` at source revision
`6adac74`. The workspace captures use Qt's offscreen platform. Window size,
fonts and image encoding may differ on another host.

| Output | Input | Processing |
|---|---|---|
| `afm-plane-leveling.png` | Experimental Lancaster AFM scan, Figure 2b | Native Nanoscope reader, `Height` channel, least-squares plane subtraction. The first two panels share a colour range. The third shows the same levelled array on a finer range. Heights are relative to the field mean. |
| `fathom_image_real.png` | Same experimental AFM scan | Fathom's normal image file route and the Imagen perspective. |
| `nid-adhesion-curve.png` | Bundled Nanosurf NSFopen example, zero-based curve 0 | Per-curve retract-tail adhesion review and Fathom's 300 dpi figure export. The CSV selections used during rendering include only curve 0. |
| `fathom_adhesion.png` | Same Nanosurf example, all 100 curves | Current Fathom adhesion dialog with curve 0 displayed. Its acquisition grid is inferred and requires separate scan geometry for spatial interpretation. |
| `fathom_windows.png` | Same Nanosurf example | Fathom's automatic step-window review on retract, with the first candidate selected. |
| `fathom_force.png`, `fathom_map.png` | Deterministic synthetic Hertz curves | Current force-fit and property-map workspace views. |
| `fathom_grains.png` | Deterministic synthetic topography | Current Granos perspective. |
| `fathom_resonance.png`, `fathom_evaporation.png` | Deterministic synthetic spectrum or frequency series | Current thermal-tune and evaporation views. |

## Input attribution and regeneration

- **Lancaster AFM scan.** S. Jarvis (creator) and R. Young (contributor), 2026,
  *Research data deposit for “Single atom chemical identification of TMD defects
  in ambient conditions”*, Lancaster University, CC BY. Extract
  `figure2b_04231728.0_00001.spm` from `AFM_raw_data_files.zip`.
  File SHA-256 `9cc2ec3dc70224d11adf30a1d14c3428d34447e6d79acaff1d77ad4229a5a49f`.
  The derived images show this scan with SPM-Kit display and preprocessing settings.
  [Lancaster dataset and licence](https://doi.org/10.17635/lancaster/researchdata/743)
- **Nanosurf force example.** Nanosurf AG, © 2021, MIT, bundled here as a reader
  fixture from NSFopen 2.2.4. File SHA-256
  `4b1503292b0c3cf3b5ebda3688293e609b2512d8cce9263efe21f9f8110dd06a`.
  [NSFopen release and licence](https://pypi.org/project/NSFopen/2.2.4/)

Run from a clone using the local development source:

```bash
python -m pip install -e ".[gui]"
scan=/path/to/figure2b_04231728.0_00001.spm
MPLBACKEND=Agg python scripts/gen_worked_figures.py --topography "$scan"
QT_QPA_PLATFORM=offscreen python scripts/gen_docs_media.py --topography "$scan"
```

Omit `--topography` to run offline with the bundled NID and synthetic workspace
inputs. Use `--output` to regenerate into a separate directory for comparison.
`gen_docs_media.py --tour` also produces a synthetic GIF. These measurements
and captures illustrate the named operations on the supplied data. See the
[scientific status](../../scientific-status.md) for validation scope.

## Retained visual assets

The source revision contains 77 tracked standalone images, including 3 PR
illustrations, 44 site assets and 30 images from the README and older
documentation. The Windows P0 operator PDF also contains five embedded
illustrations tied to its portable distribution. Use that PDF with the matching
lab bundle. [P0 context and checkout-based alternative](../../getting-started/fathom-quick-start.md)

The former README gallery in `docs/images/` and the former site gallery in
`docs/assets/ecosystem/fathom/` show earlier workspace builds. The original
screenshots, GIF, legacy tab captures and `figure_demo.png` remain available
as historical assets. Twelve groups of byte-identical originals include
the earlier screenshot pairs, copied banners and marks. The renewed
[Phantoms catalog](../../ecosystem/phantoms.md#surface-catalog) uses the same
generators with readable labels. Its original plots remain in the asset manifest.
Canonical branding, responsive derivatives, theory schematics and companion
artwork retain their roles. See the [ecosystem asset inventory](../ecosystem/ASSETS.md) and
[brand guidance](../../BRAND.md).
