---
name: orca-visualization
description: Create user-requested structure or cube images from exact accepted ORCA artifacts, using Avogadro 2 or the standardized renderer.
---
# ORCA visualization

Visualization is opt-in. Use it only when the user asks to view, draw, render, save images, or generate cube data. It must not change an otherwise complete calculation.

## Select the source

- Use an exact user-supplied local path or run-local artifact when that is what the user wants to view.
- For computed results, select the intended normally terminated job with `resolve_orca_result_artifacts`, or give the visualization tool an explicit run plus input/job/molecule selector.
- Never infer a result from the newest file, `last_xyz_artifact`, an input sidecar, a failed job, or a superseded retry.
- An optimized-structure image requires optimization-convergence evidence and its corresponding result XYZ.

For several structures, prefer `save_structure_images_batch`; it performs accepted-result resolution and renders sequentially. Use `save_structure_image_avogadro` for native Avogadro PNG, `save_structure_image` for the headless renderer, and `open_structure_in_avogadro` only for interactive viewing.

## Cube workflow

If the original request needs ORCA orbitals or densities, call `prepare_orca_cube_plots` on the exact input before remote submission and request only the needed plot types. Do not overwrite an existing `%plots` block automatically. Open-shell frontier orbitals must remain alpha/beta labelled; spin density is not meaningful for a closed-shell request.

After successful execution, resolve cubes from the accepted job. Prefer `save_cube_images_standardized_batch` for several comparable report images and `save_cube_image_standardized` for one; both record fixed profile/isovalue/color provenance. Use Avogadro cube rendering when a native Avogadro scene is specifically wanted. Do not pre-resolve each item before a batch call unless resolving ambiguity.

The default standardized profile in `configs/visualization.avogadro.json` is a project reporting convention, not a universal physical constant. Record any justified override. Never silently rescale an isovalue outside the data range or collapse open-shell alpha/beta orbitals into an unlabeled image.

ORCA 6.0 `%plots` supports the configured frontier-orbital, electron-density, and spin-density paths. Automated ESP cube production is not currently validated; report that boundary instead of manufacturing ESP data. A valid one-dataset ORCA cube may use negative `NATOMS` plus `DSET_IDS`; a local parser rejection is a visualization compatibility issue, not a reason to rerun a valid calculation.

## Evidence boundary

All ORCA-derived numerical data must come from the configured remote ORCA execution and be downloaded as run artifacts. Local tools may select, parse, and render those artifacts, but may not replace missing calculations. If a requested cube was never produced and the needed wavefunction was not retained, state that new remote work is required.

Saved images and JSON provenance belong under the run's registered `artifacts/images/` directory. If only cube files were requested, do not add PNGs. If visualization is requested later, reuse existing accepted artifacts whenever possible.

A successful render, isovalue, voxel extremum, or mesh-face count proves only that a surface was produced. It does not establish orbital identity, atomic localization, bonding, or the number of radical centers; inspect the image and combine it with quantitative electronic-structure evidence before making those claims.
