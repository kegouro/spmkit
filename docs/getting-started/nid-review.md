# Review force curves from a public NID acquisition

Use the repository's `tests/validation/fixtures/force_foundation/spectroscopy.nid`
to practise Nanosurf force review. Nanosurf AG published the input with NSFopen
2.2.4 (MIT). This example reads 100 paired approach/retract curves in a 10 × 10
inferred acquisition grid. The fixture records force in N and sensor height in m.
Its first curve has 1,024 acquired samples in each branch. The first pair has no
paired separation channel. [Data attribution and checksum](../assets/worked-examples/README.md)

## 1. Read the force route explicitly

```python
from pathlib import Path
from spmkit.core.io import load_any
from spmkit.core.adhesion_review import measure_retract

path = Path("tests/validation/fixtures/force_foundation/spectroscopy.nid")
volume, kind = load_any(path, kind="force")
curve = volume.curve(0)
assert kind == "force"
print(volume.grid_shape, volume.n_curves)
for segment in curve.segments:
    print(segment.direction, len(segment), segment.state)
result = measure_retract(curve, 0)
print(f"Pull-off = {result.adhesion_n * 1e9:.2f} nN at sample {result.minimum_index}")
```

The measured pull-off for curve 0 is **189.35 nN** at sample 886 with this method. The method
subtracts the minimum retract force from the median of the final 10% of samples
(with at least five samples) and floors the result at zero. Confirm the force sign
and that the tail represents the detached probe before using the metric on your
own instrument data.

## 2. Review inclusions and export

With the `gui` extra, run `spmkit workspace`, open the fixture and choose
**Mapa de curvas** if prompted. In **Curva de fuerza**, select
**Adhesión del mapa…**. Select the first row and inspect the minimum and tail
reference. If a common separation axis is unavailable, choose **Altura del sensor**.
Use **Revisar siguiente aviso…** or the **Incluir** checkbox to record decisions.
Export the decisions, summary or full traces before closing.

![Fathom adhesion review showing the curve table, inferred acquisition grid, and approach and retract traces on sensor height](../assets/worked-examples/fathom_adhesion.png)

*The red marker identifies the retract minimum. Row and curve indices start at zero.*

Use **Figuras… → Adhesión de las curvas incluidas…** to export PNGs at 300 dpi.
`indice.csv` records each curve's filename, index and source SHA-256.
`seleccion.csv` records the review decisions for the run.

![Fathom per-curve export showing full NID branches, the retract minimum, and an inset near pull-off](../assets/worked-examples/nid-adhesion-curve.png)

*Curve 0 from the public fixture. The full view and detail both use sensor height. The export records the local noise warning,
so this pull-off magnitude warrants review before interpretation.*

## 3. Try a reproducible annotated force-step measurement

The annotation below selects a demonstration boundary in the fixture. The
calculation is a local force difference at the same sensor height. Candidate
identity requires experimental evidence.

```sh
mkdir -p example-results
cat > example-results/nid-annotations.csv <<'CSV'
source,curve,branch,cycle,boundary,window
../tests/validation/fixtures/force_foundation/spectroscopy.nid,0,extend,0,120,8
CSV
spmkit force-steps example-results/nid-annotations.csv > example-results/nid-steps.jsonl
```

The fixture returns `measured` and about +0.0167 nN at this demonstration
boundary. The neighbouring estimates and residuals are included in the output.
Check the output status and reason. A measured row includes signed
`delta_force_n`, left and right residual RMS in N and sensitivity at neighbouring
boundaries. Retain rejected rows when analysing a full experiment. Use the
[Spanish operator guide](escalones-nid-fathom.md) to choose a boundary visually
and the [automatic-window guide](fathom-quick-start.md#force-map-windows) to
compare batch proposals with your own annotations.

To practise property-map export on this same file, use
`spmkit forcemap PATH --pipeline -o example-results/modulus.csv`, replacing
`PATH` with the fixture path. The default `--fast` route requires equal
approach lengths and rejects this acquisition. The per-curve route can return an apparent fit on the available axis.
Use this run to inspect the export and acquisition counts.
