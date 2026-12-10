# SPM-Kit · Fathom

SPM-Kit is an open-source numerical toolkit for AFM, KPFM, force spectroscopy
and related scanning probe microscopy. Fathom is its interactive desktop
workspace, built on the same core used by the Python API and CLI. Use the
software to inspect acquisitions, declare preprocessing and calibration,
and retain the evidence needed to reproduce an analysis.

![Fathom showing an experimental AFM topography, line profile, and roughness statistics](docs/assets/worked-examples/fathom_image_real.png)

*Experimental AFM input by S. Jarvis and R. Young, Lancaster University, CC BY.*
[Media provenance](docs/assets/worked-examples/README.md)

## Install and start

The development source is `0.1.5.dev0`. The current GitHub tag is `0.1.4`, and
PyPI distributes `0.1.2`. For the development workflows on this page, run the
following from a clean clone in a Python 3.11+ virtual environment.

```bash
python -m pip install -e ".[gui]"
spmkit --version
spmkit gui
```

Install with `python -m pip install -e .` for headless Python and CLI use.
The core requires NumPy ≥2.0 and SciPy ≥1.14. Reader and export extras are
listed in the [installation guide](docs/getting-started/installation.md).

## Workflows

| Task | Start with |
|---|---|
| Level topography, compute roughness and export a profile | [Offline quick start and experimental AFM scan](docs/getting-started/first-analysis.md) |
| Route an acquisition, inspect a channel or save a project | [Fathom quick start](docs/getting-started/fathom-quick-start.md) |
| Review adhesion, annotate a step and export individual curves | [Public NID force example](docs/getting-started/nid-review.md) |
| Trace JPK calibration and integrate signed acquisition-path work | [ForceScan 2.0 reader](examples/jpk_forcescan2_reader_golden_path.md) · [Path work](examples/force_path_work_real_curve.md) |
| Work with force models, resonance, KPFM, grains, spectra or batch outputs | [Tutorial index](docs/getting-started/tutorials.md) · [Full manual](docs/user-guide.md) |

Use the [format matrix](docs/FILE_FORMATS.md) for native readers and optional
adapters. See the [API](docs/api.md), [architecture](docs/ARCHITECTURE.md),
[capability ledger](docs/parity/CAPABILITY_LEDGER.md) and
[scientific status](docs/scientific-status.md) for operation-specific scope.
The [consolidation report](docs/ecosystem/consolidation-20261121.md) gives the
integration and verification history.

[Complete project README in Spanish](README.md) · [Spanish overview](README.es.md) ·
[How to cite](CITATION.cff) · [Acknowledgements](docs/ACKNOWLEDGEMENTS.md) · [MIT licence](LICENSE)
