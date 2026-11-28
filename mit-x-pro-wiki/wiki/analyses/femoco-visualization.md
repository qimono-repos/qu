# FeMoco molecular visualization

Use experimentally determined coordinates from [RCSB PDB 3U7Q](https://www.rcsb.org/structure/3U7Q), Spatzal et al. 2011, [DOI](https://doi.org/10.1126/science.1215283). The ICS ligand is the Fe7MoS9C core; homocitrate and coordinating protein residues are separate selections. Do not use older 1M1N central nitrogen assignment as modern ground truth. This structure is not the exact computational active-space model in Reiher or Zhai.

- [ICS component](https://www.rcsb.org/ligand/ICS), [PDB coordinate download](https://files.rcsb.org/download/3U7Q.cif).
- [Mol* viewer](https://molstar.org/viewer/) for interactive rotation and selection; [movie export](https://molstar.org/viewer-docs/tips/movie-export/) supports camera spin.
- [3Dmol.js](https://3dmol.csb.pitt.edu/doc/) for a browser-based embedded viewer with spin controls.
- Python/Matplotlib or Blender for deterministic offline rotation. Sample angles 360*k/N for k=0..N-1; do not duplicate endpoint. For Vega prefer offline MP4 playback via [official media API](https://developer.amazon.com/docs/vega/latest/media-player-hello-world), or native projected SVG with remote controls after SDK verification. Browser WebGL support is not assumed on Vega.

Source inspection: structure and documentation metadata reviewed 2026-11-28; coordinates not downloaded or rendered. No animation implemented yet. Related: [[papers/reiher-2017-nitrogenase-quantum-reaction-mechanisms]], [[papers/zhai-2026-femoco-classical-chemical-accuracy]], [[analyses/reflect-rev-draft-003]].
