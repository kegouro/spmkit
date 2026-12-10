"""Generate documentation figures with SPM-Kit and the public worked-example inputs."""

from __future__ import annotations

import argparse
from pathlib import Path
from shutil import copyfile
from tempfile import TemporaryDirectory

import numpy as np
from matplotlib import pyplot as plt

from spmkit.core.adhesion_review import review_maps
from spmkit.core.analysis import leveling, roughness
from spmkit.core.export.manifest import file_sha256
from spmkit.core.io import load_any
from spmkit.core.viz.window_figures import export_batch_figures

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs/assets/worked-examples"
NID = ROOT / "tests/validation/fixtures/force_foundation/spectroscopy.nid"
SCAN_HASH = "9cc2ec3dc70224d11adf30a1d14c3428d34447e6d79acaff1d77ad4229a5a49f"
NID_HASH = "4b1503292b0c3cf3b5ebda3688293e609b2512d8cce9263efe21f9f8110dd06a"


def topography(path: Path, output: Path) -> None:
    if file_sha256(path) != SCAN_HASH:
        raise ValueError("Expected the Lancaster Figure 2b scan identified in the media notes")
    data, _ = load_any(path, kind="image")
    raw = data["Height"]
    levelled = leveling.plane_fit(raw)
    residual = roughness.statistics(levelled)
    extent = (0, raw.x_range * 1e9, 0, raw.y_range * 1e9)
    # Centre both panels for display, keeping a single symmetric colour range.
    heights = [(ch.data - np.mean(ch.data)) * 1e9 for ch in (raw, levelled)]
    limit = max(float(np.max(np.abs(panel))) for panel in heights)

    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.65), layout="constrained")
    fig.suptitle("AFM topography before and after plane subtraction")
    for ax, values, title in zip(
        axes[:2], heights, ("As acquired", "Plane subtracted"), strict=True
    ):
        image = ax.imshow(
            values, origin="upper", extent=extent, cmap="RdBu_r", vmin=-limit, vmax=limit
        )
        ax.set_title(title, fontsize=11)
        ax.set_xlabel("x (nm)")
    axes[0].set_ylabel("y (nm)")
    fig.colorbar(image, ax=axes[:2], label="Shared height scale (nm)", shrink=0.76)
    detail_limit = float(np.max(np.abs(heights[1])))
    detail = axes[2].imshow(
        heights[1],
        origin="upper",
        extent=extent,
        cmap="RdBu_r",
        vmin=-detail_limit,
        vmax=detail_limit,
    )
    axes[2].set_title("Levelled height · rescaled", fontsize=11)
    axes[2].set_xlabel("x (nm)")
    fig.colorbar(detail, ax=axes[2], label="Detail scale (nm)", shrink=0.76)
    fig.savefig(output / "afm-plane-leveling.png", dpi=200)
    plt.close(fig)
    print(
        "Plane-subtracted Sa, Sq, Sz (nm):", residual.Sa * 1e9, residual.Sq * 1e9, residual.Sz * 1e9
    )


def adhesion(output: Path) -> None:
    if file_sha256(NID) != NID_HASH:
        raise ValueError("The bundled Nanosurf input differs from its documented checksum")
    maps, volume = review_maps([NID])
    if volume is None:
        raise ValueError(maps[0].error)
    for row in maps[0].curves:
        row.included = row.index == 0
    with TemporaryDirectory() as directory:
        run = export_batch_figures(maps, Path(directory))
        copyfile(run / "mapa_001/curva_00000.png", output / "nid-adhesion-curve.png")
    print("NID grid, curve 0 pull-off (N):", volume.grid_shape, maps[0].curves[0].adhesion_n)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--topography", type=Path, help="Lancaster Figure 2b .spm scan")
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if args.topography:
        topography(args.topography, args.output)
    adhesion(args.output)


if __name__ == "__main__":
    main()
