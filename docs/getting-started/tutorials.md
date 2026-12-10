# Tutorials and worked examples

Start with installation and image inspection. Move to force work after you can
identify the acquisition channel, physical units and source of calibration.
Run commands from the repository root unless a guide gives a different location.

| Stage | Tutorial | Input and expected result |
|---|---|---|
| Install | [Installation](installation.md) · [Clean-clone macOS/Linux setup](macos.md) | Python 3.11+ and the proper extras. Verify version and one numerical calculation. |
| First image | [First analysis](first-analysis.md) | Start offline with an NPZ bundle, then level the public Lancaster AFM scan. Compare raw and levelled height and inspect Sa, Sq and Sz. |
| First desktop session | [Fathom quick start](fathom-quick-start.md) · [Perspective gallery](../ecosystem/fathom.md#current-interface-gallery) | `gui` extra and the image or NID below. Select the reader route, inspect a channel or branch, save a project. |
| Force and indentation | [Contact fit and force-volume tutorials](../user-guide.md#8-endtoend-workflows) · [Force recipes](../force-spectroscopy.md) | Supported NID/JPK files, real probe geometry and acquisition calibration. Inspect Young's modulus, fit diagnostics and map eligibility. |
| NID inspection | [Medir escalones en Fathom](escalones-nid-fathom.md) · [P0 lab guide (PDF)](guia-p0-nid.pdf) | Spanish operator guides. The P0 practice files belong to the separate lab distribution. The bundled public NID can exercise reading and annotation controls. A lab NID and reviewed events are needed for experimental interpretation. |
| NID adhesion and batches | [Worked NID example](nid-review.md) | Bundled 100-curve NSFopen acquisition. Review pull-off values, quantify an annotated step, preserve approvals and export a figure with a source index. |
| JPK reader and path work | [ForceScan 2.0 reader](https://github.com/kegouro/spmkit/blob/main/examples/jpk_forcescan2_reader_golden_path.md) · [Signed acquisition-path work](https://github.com/kegouro/spmkit/blob/main/examples/force_path_work_real_curve.md) | CC0 PAAm hydrogel `.jpk-force` from the versioned Figshare record. Inspect the calibration chain, diagnose backtracking and integrate work in joules. |
| Thermal tune and mass sensing | [Thermal calibration and evaporation](../user-guide.md#84-thermal-tune-and-cantilever-calibration) | A thermal spectrum or chronological series and experimental cantilever parameters. Fit f₀ and Q, recover a thermal spring constant or estimate added mass. |
| Image interpretation and publication | [KPFM, grains, spectra, batch and publication figures](../user-guide.md#86-kpfm) · [Python API](../api.md) | Declared image channel, appropriate units and optional `viz` extra. Export numeric results or a labelled figure. |
| External evidence and extensions | [Ecosystem workflows A–E](../ecosystem/workflows/index.md) · [Public force comparisons](../validation/force-steps-public/README.md) | Experimental intake, known synthetic truth, external discovery, independent comparison, or a new plugin with supporting evidence. |

The repository includes Markdown walkthroughs, recipe files and demonstration
scripts. Use [the user manual](../user-guide.md), [theory](../theory/index.md) and
[format maturity](../FILE_FORMATS.md) for domain assumptions and reader coverage.
