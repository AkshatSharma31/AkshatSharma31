<div align="center">
  <img src="assets/assets/hero.svg" alt="Akshat Sharma — Statistical & Molecular Complexity" width="100%" />
</div>

<br>

<div align="center">
  <a href="https://github.io">
    <img src="https://shields.io" alt="Website" />
  </a>
  <a href="https://google.com">
    <img src="https://shields.io" alt="Google Scholar" />
  </a>
  <a href="https://orcid.org">
    <img src="https://shields.io" alt="ORCID" />
  </a>
  <a href="https://github.com">
    <img src="https://shields.io" alt="CV PDF" />
  </a>
  <a href="https://linkedin.com">
    <img src="https://shields.io" alt="LinkedIn" />
  </a>
  <a href="mailto:as23ms078@iiserkol.ac.in">
    <img src="https://shields.io" alt="Email" />
  </a>
</div>

<br>

<div align="center">
  <img src="assets/assets/trajectory.svg" alt="Research Trajectory" width="100%" />
</div>

<br>

## `01` · Active Research & Publications

| Year | Venue | Work & Key Contribution | Access |
| :--- | :--- | :--- | :--- |
| **2026** | **J. Mol. Model.** *32, 444* | **Quantifying the physical complexity of chemical architectures through electron-density topology** — Formulated the parameter-free *Quantum Assembly Index* ($A_\rho$) from QTAIM real-space electron density. | [DOI](https://doi.org) |
| **2026** | **arXiv Preprint** *(CMMSSP '26)* | **A Unified Discrete and Continuous Theory of Core–Halo Complexity Maximizers** — Proved that complexity-maximizing distributions universally organize into a localized core + diffuse halo. | [arXiv:2607.17907](http://arxiv.org) |
| **Active** | *Manuscript in Prep* | **Thermodynamic Variance Extrema & Core–Halo Complexity in Confined Polyelectrolytes** — Linking the Manning condensation threshold ($\xi = 1$) to variational complexity extrema and DNA MD. | — |

<div align="center">
  <img src="assets/assets/divider.svg" alt="Divider" width="100%" />
</div>

## `02` · Computational & Theoretical Modules

* **`[01]` DNA Manning Condensation Pipeline (`GROMACS` · `MDAnalysis` · `Python`)**  
  Explicit-solvent MD of 12-bp B-DNA across thermal ($300\text{–}320\text{ K}$), $\text{NaCl}$, and $\text{MgCl}_2$ regimes with vectorized per-frame curvilinear helical-axis fitting to extract cylindrical counterion profiles $\rho(r,z)$.
* **`[02]` Core–Halo & Polyelectrolyte Solvers (`SciPy` · `NumPy` · `C`)**  
  Variational optimization and asymptotic boundary solvers for Shannon/Rényi complexity functionals and confined logarithmic-potential counterion models ($M=1$).
* **`[03]` Quantum Assembly Index ($A_\rho$) (`ORCA 6.0` · `Multiwfn` · `Python`)**  
  DFT electronic-structure and QTAIM topological partitioning workflow benchmarking continuous electron-density complexity against discrete molecular assembly measures.
* **`[04]` Information-Theoretic Protein Dynamics (`GROMACS` · `Python`)**  
  Conformational trajectory analysis of lysozyme mapping Rényi-entropy descriptors onto a probability simplex.

<div align="center">
  <img src="assets/assets/divider.svg" alt="Divider" width="100%" />
</div>

## `03` · Interactive Thought Experiments

<details>
<summary><b>Lab I · Counterion Condensation Around B-DNA (Manning Threshold ξ = 1)</b></summary>
<br>
When a polyelectrolyte's linear charge density parameter $\xi = \ell_B / b$ exceeds $1$, thermal fluctuations can no longer delocalize all counterions. A fraction $1 - 1/\xi$ condenses into a tightly bound <b>core</b> around the DNA duplex while the remaining ions form a diffuse <b>halo</b>—matching the exact two-level geometry predicted by variational complexity maximization.
</details>

<details>
<summary><b>Lab II · Why Do Complex Systems Form Core–Halo Structures?</b></summary>
<br>
Both complete order (zero entropy) and complete randomness (maximum entropy) have zero statistical complexity. Extremizing a generalized entropy–disequilibrium functional over continuous or discrete spaces universally forces probability mass into a concentrated <b>core</b> coexisting with a uniform diffuse <b>halo</b>.
</details>

<div align="center">
  <img src="assets/assets/divider.svg" alt="Divider" width="100%" />
</div>

## `04` · Technical Arsenal

* **Theory & Physics:** Statistical Mechanics · Information Theory & Geometry · Variational Methods · Polyelectrolyte & Soft-Matter Field Theory · QTAIM Topology
* **Simulation & QM:** GROMACS · MDAnalysis · ORCA 6.0 · xTB · Multiwfn · Avogadro
* **Programming & Data:** Python (NumPy, SciPy, Matplotlib) · C · Linux / Bash · $\LaTeX$ · Origin
* **Experimental & Structural:** Polyoxometalate ($\text{Mo}_{132}, \text{Mo}_{154}$) & Air-Sensitive Synthesis · SAXS · DLS · Mueller Matrix Polarimetry · NMR · PXRD / SCXRD (Olex2, CrysAlisPro, Mercury)
