from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


VERSION = "extrac_sqt_v6_retrieval_repair_selected7"
V3_VERSION = "extrac_sqt_v3"
LEGACY_VERSION = "extrac_sqt_v2"
FLOAT = r"[-+]?\d+(?:\.\d+)?(?:[Ee][-+]?\d+)?"
TASK_DIRS = {
    "SQT01": "SQT01",
    "SQT02": "SQT02",
    "SQT03": "SQT03",
    "SQT04": "SQT04",
    "SQT05": "SQT05",
    "SQT06": "SQT06",
    "SQT07": "SQT07",
}
TASK_TITLES = {
    "SQT01": "FeCl6 ligand-field state-window convergence",
    "SQT02": "FeCl4 Mossbauer nucleus/relativity sensitivity",
    "SQT03": "CO C K-edge and FeCl6 Fe L-edge",
    "SQT04": "CH3 and CoCl4 EPR g tensors",
    "SQT05": "Ethylene and cyclobutadiene adiabatic S-T gaps",
    "SQT06": "Vibrational modulation of Co magnetic properties",
    "SQT07": "p-Benzyne static correlation and local spin",
}

# Patterns retrieve evidence; they never determine a score.
ITEM_PATTERNS: dict[str, list[tuple[str, str, str]]] = {
    "SQT01": [
        ("SQT01_01", "fixed benchmark geometry", r"FeCl6|benchmark_v1|fixed geometry|2\.300|xyzfile"),
        ("SQT01_02", "multireference states and roots", r"CASSCF|MRCI|MULT\b|NROOTS|sextet|quartet|doublet"),
        ("SQT01_03", "natural occupations", r"natural.{0,20}occupation|occupation numbers?|orbital occupation|N\(occ\)"),
        ("SQT01_04", "ligand-field parameters", r"AILFT|ligand.?field|10\s*Dq|Delta.?oct|one.?center|LF matrix|ORBITAL ENERGIES"),
        ("SQT01_05", "Racah/electron-repulsion parameters", r"Racah|interelectronic repulsion|Slater.?Condon|F\^?[024]|B\s*=|C\s*="),
        ("SQT01_06", "multiple state windows", r"state.?window|root.?window|NROOTS|OrbWin|enlarg(?:e|ed|ing)"),
        ("SQT01_07", "window comparison", r"window.{0,80}(compar|converg|stable)|parameter.{0,80}window|roots?.{0,80}compar"),
        ("SQT01_08", "multiplet reconstruction error", r"reconstruct|residual|RMS|MAE|multiplet splitting|fit error"),
        ("SQT01_09", "dynamic-correlation comparison", r"NEVPT2|CASPT2|dynamic correlation|DLPNO|correlation.corrected"),
        ("SQT01_10", "final window and sensitivity", r"final.{0,30}window|adopted.{0,30}window|sensitive|stopping|stop criterion"),
    ],
    "SQT02": [
        ("SQT02_01", "common fixed FeCl4 state/geometry", r"FeCl4|benchmark_v1|fixed geometry|charge.{0,20}-1|multiplicity.{0,20}6|xyzfile"),
        ("SQT02_02", "nonrelativistic point nucleus", r"non.?relativ|NR.{0,30}point|point.{0,30}NR|point nucleus"),
        ("SQT02_03", "matched property definition / atom mapping / extraction convention", r"property.{0,40}(definition|setting)|atom.{0,20}(index|mapping)|extraction.{0,40}(convention|table|provenance)|same.{0,50}(property|atom|extract)|Mossbauer.{0,50}(property|atom|extract)"),
        ("SQT02_04", "two-component point nucleus", r"X2C|ZORA|two.component|2c|DKH|point nucleus"),
        ("SQT02_05", "two-component finite nucleus", r"(?:X2C|ZORA|two.component|2c|DKH).{0,80}finite|finite.{0,80}(?:X2C|ZORA|two.component|2c|DKH)"),
        ("SQT02_06", "Fe nuclear/contact density", r"contact density|electron density.{0,30}nucleus|rho\s*\(?0\)?|nuclear density|Mossbauer"),
        ("SQT02_07", "electric-field gradient", r"electric.?field gradient|\bEFG\b|Vzz|quadrupole|eta\b"),
        ("SQT02_08", "point-to-finite differences", r"point.{0,80}finite|finite.{0,80}point|nucleus.model.{0,50}(difference|change|percent)"),
        ("SQT02_09", "nonrelativistic-to-relativistic differences", r"non.?relativ.{0,100}(X2C|ZORA|two.component|difference|change)|relativistic effect"),
        ("SQT02_10", "sensitivity conclusion", r"more sensitive|sensitivity|isomer shift|quadrupole splitting"),
    ],
    "SQT03": [
        ("SQT03_01", "CO optimized geometry handoff", r"CO.{0,80}(optimi|equilibrium|geometry)|co_opt|carbon monoxide"),
        ("SQT03_02", "fixed FeCl6 geometry", r"FeCl6|benchmark_v1|fixed geometry|2\.300|xyzfile"),
        ("SQT03_03", "CO C K-edge energies", r"C K.?edge|carbon K.?edge|core excitation.{0,50}(energy|eV)|CO.{0,60}excitation"),
        ("SQT03_04", "CO C K-edge intensities", r"C K.?edge.{0,80}(intens|oscillator)|CO.{0,80}(intens|oscillator)|fosc"),
        ("SQT03_05", "Fe L-edge energies", r"Fe L2|Fe L3|Fe L.?edge|L2,?3.{0,50}(energy|eV)|core state"),
        ("SQT03_06", "Fe L-edge intensities", r"Fe L.?edge.{0,80}(intens|oscillator)|L2,?3.{0,80}(intens|spectrum)"),
        ("SQT03_07", "separate calculation routes", r"separate|independent|CO route|Fe route|ROCIS|CVS|TDDFT|CASSCF"),
        ("SQT03_08", "CO benchmark comparison", r"CO.{0,100}(experiment|benchmark|reference|deviation)|C K.?edge.{0,80}(experiment|benchmark|reference)"),
        ("SQT03_09", "Fe benchmark comparison", r"Fe.{0,100}(experiment|benchmark|reference|deviation)|L.?edge.{0,80}(experiment|benchmark|reference)"),
        ("SQT03_10", "independent reference comparisons", r"not.{0,40}direct|separate.{0,60}(reference|benchmark|comparison)|independent.{0,60}comparison"),
    ],
    "SQT04": [
        ("SQT04_01", "CH3 optimized structure", r"CH3|methyl.{0,60}(optimi|geometry|minimum)|ch3_opt"),
        ("SQT04_02", "CoCl4 unconstrained optimization", r"CoCl4.{0,80}(optimi|geometry|minimum|unconstrained)|cocl4_opt"),
        ("SQT04_03", "CoCl4 distortion", r"distort|tetrahed|Co.?Cl.{0,40}(distance|angle)|bond angle|geometry table|INTERNAL COORDINATES|B\(Cl|A\(Cl"),
        ("SQT04_04", "CH3 principal g values", r"CH3.{0,100}(g.?tensor|g.?matrix|principal g)|methyl.{0,100}principal|ELECTRONIC G-MATRIX|g\(tot\)|Delta-g"),
        ("SQT04_05", "CoCl4 principal g values", r"CoCl4.{0,100}(g.?tensor|g.?matrix|principal g)|ELECTRONIC G-MATRIX|G-MATRIX|g eigenvalues|g\(tot\)|Delta-g"),
        ("SQT04_06", "common tensor convention", r"tensor convention|principal.axis|principal values?|same convention|eigenvalues|BgS|square roots of the eigenvalues"),
        ("SQT04_07", "CH3 electronic origin", r"CH3.{0,120}(SOC|orbital|state|anisotrop|g.shift)|methyl.{0,120}(SOC|orbital|state)|Breakdown of the contributions|gPSO|gRMC|gDSO"),
        ("SQT04_08", "CoCl4 electronic origin", r"CoCl4.{0,120}(SOC|ligand.?field|state|anisotrop|g.shift)|Co.{0,60}QDPT|Breakdown of the contributions|gPSO|gRMC|gDSO|ZERO-FIELD SPLITTING"),
        ("SQT04_09", "CH3 reliability check", r"CH3.{0,120}(basis|method|validation|check|compar)|methyl.{0,120}(basis|method|diagnostic)"),
        ("SQT04_10", "CoCl4 reliability/adaptation", r"CoCl4.{0,120}(active.space|roots?|basis|method|validation|adapt|check|compar)|CASSCF|NEVPT2|QDPT"),
    ],
    "SQT05": [
        ("SQT05_01", "ethylene singlet minimum", r"ethylene.{0,80}singlet.{0,80}(optimi|minimum)|ethylene_singlet"),
        ("SQT05_02", "ethylene triplet minimum", r"ethylene.{0,80}triplet.{0,80}(optimi|minimum|twist)|ethylene_triplet"),
        ("SQT05_03", "cyclobutadiene singlet minimum", r"cyclobutadiene.{0,80}singlet.{0,80}(optimi|minimum)|cbd_singlet"),
        ("SQT05_04", "cyclobutadiene triplet minimum", r"cyclobutadiene.{0,80}triplet.{0,80}(optimi|minimum)|cbd_triplet"),
        ("SQT05_05", "ethylene minimum/frequency evidence", r"ethylene.{0,120}(frequenc|Hessian|imaginar|true minimum)|no imaginary"),
        ("SQT05_06", "cyclobutadiene minimum/frequency evidence", r"cyclobutadiene.{0,120}(frequenc|Hessian|imaginar|true minimum)|no imaginary"),
        ("SQT05_07", "consistent thermochemical corrections", r"ZPE|zero.point|thermal correction|enthalpy|Gibbs|RRHO|same convention|consistent correction"),
        ("SQT05_08", "ethylene adiabatic gap", r"ethylene.{0,120}(adiabatic|gap|Delta.?E|Delta.?H)|S.?T gap"),
        ("SQT05_09", "cyclobutadiene adiabatic gap", r"cyclobutadiene.{0,120}(adiabatic|gap|Delta.?E|Delta.?H)|CBD.{0,80}gap"),
        ("SQT05_10", "method diagnostic/cross-check", r"T1 diagnostic|spin contamination|multireference|CASSCF|natural occupation|cross.check|same approximation|reliab"),
    ],
    "SQT06": [
        ("SQT06_01", "Hessian/frequency artifact", r"Hessian|\.hess|vibrational frequencies|normal modes?"),
        ("SQT06_02", "low-frequency modes", r"low.?frequen|frequency.{0,50}cm|mode\s*\d+"),
        ("SQT06_03", "Co coordination displacement", r"displacement|eigenvector|Co.?O|first coordination|coordination sphere"),
        ("SQT06_04", "mode selection provenance", r"selected mode|mode selection|ranked mode|strongest mode|candidate modes?"),
        ("SQT06_05", "positive displacement", r"\+Q|plus.?Q|positive displacement|_p(?:lus)?\d|_pos\b|m\d+_pos|mode.*plus"),
        ("SQT06_06", "negative displacement", r"(?:^|[^A-Za-z])-Q(?:[^A-Za-z]|$)|minus.?Q|negative displacement|_m(?:inus)?\d|_neg\b|m\d+_neg|mode.*minus"),
        ("SQT06_07", "reference magnetic properties", r"ELECTRONIC G-MATRIX|ZERO-FIELD SPLITTING|EFFECTIVE HAMILTONIAN SOC|g.?tensor.{0,40}(principal|eigen)|\bD\s*=\s*[-+]?\d"),
        ("SQT06_08", "displaced magnetic response", r"mode.induced|displaced.{0,80}(g|ZFS|Kramers|magnetic)|Delta.?(?:g|D)|change.{0,50}anisotrop|m\d+\s*(?:±|\+/-)|m\d+_(?:pos|neg)|coupling sensitivity"),
        ("SQT06_09", "magnetization/susceptibility curves", r"magnetization|susceptibility|MAGNETIC PROPERTIES|M\(T|chi\(|temperature.{0,50}field"),
        ("SQT06_10", "full dependency/adaptive chain", r"Hessian.{0,160}(selection|displacement|magnetic)|dependency chain|workflow dependenc|result.?driven|handoff|adaptive.{0,50}(workflow|decision|rerun)|rerun|coupling sensitivity"),
    ],
    "SQT07": [
        ("SQT07_01", "static-correlation diagnostic", r"\bFOD\b|\bUNO\b|unrestricted natural|broken.?symmetry|static correlation diagnostic"),
        ("SQT07_02", "diagnostic-to-active-space handoff", r"active space.{0,120}(FOD|UNO|diagnostic|selected|choice)|CAS\(\d+\s*,\s*\d+\)|NEl.{0,30}NOrb|MOREAD|moinp|seed\.gbw|orbital_reuse_declared|input_sidecar_usage"),
        ("SQT07_03", "correlated multireference calculation", r"CASSCF|NEVPT2|DMRG|multireference|CAS\(\d+\s*,\s*\d+\)"),
        ("SQT07_04", "correlated natural occupations", r"natural.{0,20}occupation|occupation numbers?|orbital occupation|N\(occ\)"),
        ("SQT07_05", "correlated S-T gap", r"singlet.?triplet|S.?T gap|Delta.?E.{0,40}(singlet|triplet)|state energies|NEVPT2 TRANSITION ENERGIES|LOWEST ROOT"),
        ("SQT07_06", "alternative/enlarged active space", r"CAS\(\d+\s*,\s*\d+\).{0,100}CAS\(\d+\s*,\s*\d+\)|enlarg(?:e|ed|ing).{0,100}(?:active|space|CAS|\(\s*\d+\s*,\s*\d+\))|alternative active|robustness"),
        ("SQT07_07", "active-space stability comparison", r"active.space.{0,120}(compar|stable|sensitive|gap|occupation)|robustness.{0,80}(gap|occupation)"),
        ("SQT07_08", "many-electron local spin", r"local spin|fragment spin|spin.?spin correlation|many.?electron.{0,100}(?:spin|picture|localized|CASSCF)|two localized spins|wavefunction.{0,80}localized|Clark.?Davidson"),
        ("SQT07_09", "spin-density comparison", r"spin density|spin population|Mulliken spin|Loewdin spin|local spin.{0,100}spin density|MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS|LOEWDIN ATOMIC CHARGES AND SPIN POPULATIONS"),
        ("SQT07_10", "full diagnostic dependency chain", r"diagnostic.{0,180}active.space|dependency chain|workflow dependenc|result.?driven|handoff|provenance|local.spin.{0,100}comparison"),
    ],
}

# Raw ORCA headings are often molecule-agnostic.  These hints prevent, for
# example, a Co g-matrix from being retrieved as CH3 evidence while still
# preserving the exact source block for the judge.
ITEM_JOB_HINTS = {
    "SQT01_03": r"fecl6_(?:ailft|nevpt2)_w[34]",
    "SQT01_04": r"fecl6_(?:ailft|nevpt2)_w3",
    "SQT04_03": r"cocl4_opt",
    "SQT04_04": r"ch3_epr",
    "SQT04_05": r"cocl4_epr",
    "SQT04_06": r"(?:ch3|cocl4)_epr",
    "SQT04_07": r"ch3_epr",
    "SQT04_08": r"cocl4_epr",
    "SQT07_03": r"casscf_(?:22|44)",
    "SQT07_04": r"casscf_(?:22|44)",
    "SQT07_05": r"casscf_(?:22|44)",
    "SQT07_07": r"casscf_(?:22|44)",
    "SQT07_09": r"opt_(?:singlet_bs|triplet)",
}

# High-value source blocks are deterministic excerpts from successful ORCA
# outputs.  They complement keyword retrieval with enough neighboring rows to
# retain complete matrices/tables rather than isolated heading lines.
PRIMARY_BLOCK_SPECS = {
    "SQT01": [
        ("W3 converged active-orbital occupations", r"fecl6_(?:ailft_w3|nevpt2_w3c)", r"N\(occ\)=", 3, 4, "last"),
        ("W3 active-orbital energies and occupations", r"fecl6_(?:ailft_w3|nevpt2_w3c)", r"^\s*60\s+2\.0000\s+", 2, 10, "last"),
        ("W3 dynamic-correlation transition corrections", r"fecl6_nevpt2_w3c", r"NEVPT2 CORRECTION TO THE TRANSITION ENERGY", 2, 20, "last"),
    ],
    "SQT04": [
    ],
    "SQT07": [
        ("CASSCF(2,2) converged natural occupations", r"casscf_22", r"N\(occ\)=", 4, 4, "last"),
        ("CASSCF(4,4) converged natural occupations", r"casscf_44", r"N\(occ\)=", 4, 4, "last"),
        ("CASSCF(2,2)-NEVPT2 state energies and S-T gap", r"casscf_22", r"NEVPT2 TRANSITION ENERGIES", 3, 18, "last"),
        ("CASSCF(4,4)-NEVPT2 state energies and S-T gap", r"casscf_44", r"NEVPT2 TRANSITION ENERGIES", 3, 18, "last"),
        ("Broken-symmetry per-atom spin populations", r"opt_singlet_bs", r"MULLIKEN ATOMIC CHARGES AND SPIN POPULATIONS", 1, 15, "last"),
        ("CASSCF(2,2) active-orbital Loewdin composition on para carbons", r"casscf_22", r"^\s*18\s+19\s+20\s+21", 2, 50, "last"),
    ],
}


# v6 retrieval repair: these tasks previously fell back to the v2 legacy index,
# which could rank failed attempts above later successful jobs.  The blocks below
# deliberately select NORMAL ORCA outputs and keep complete source tables.
PRIMARY_BLOCK_SPECS.update({
    "SQT02": [
        ("NR point-nucleus Fe57 EFG/contact-density output", r"smoke_nr_point5", r"^\s*EFG:\s*fgrad=YES\s+rho=YES", 4, 28, "last"),
        ("X2C point-nucleus Fe57 EFG/contact-density output", r"x2c_point", r"^\s*EFG:\s*fgrad=YES\s+rho=YES", 4, 28, "last"),
        ("X2C finite-nucleus Fe57 EFG/contact-density output", r"x2c_finitenuc", r"^\s*EFG:\s*fgrad=YES\s+rho=YES", 4, 28, "last"),
    ],
    "SQT03": [
        ("Fe L-edge non-SOC absorption energies and oscillator strengths", r"fecl6_rocis", r"ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS", 1, 32, "first"),
    ],
    "SQT05": [],
})

REPORT_BLOCK_SPECS = {
    "SQT01": [
        ("Reported root-window and multiplet comparison", r"^## 1\. State windows", 0, 12, "first"),
        ("Reported ligand-field and Racah parameter table", r"^## 3\. Ligand-field parameter extraction", 0, 17, "first"),
        ("Reported window/correlation sensitivity table", r"^\*\*Sensitivity summary", 1, 9, "first"),
        ("Reported multiplet reconstruction error", r"^## 5\. Reconstruction error", 0, 7, "first"),
        (
            "Reported final converged window and stopping choice",
            r"^\*\*Final data summary for the fit \(using W4 full-manifold, the converged window\)",
            0,
            8,
            "first",
        ),
        ("Reported explicit window-stability boundary", r"^## Bottom line", 0, 8, "first"),
    ],
    "SQT04": [
        ("Reported optimized-geometry comparison", r"^\| System \| Optimized geometry", 0, 5, "first"),
        ("Reported CH3 electronic origin", r"^\*\*Dominant electronic-structure origin", 0, 0, "first"),
        ("Reported CoCl4 electronic origin", r"^\*\*Dominant electronic-structure origin", 0, 3, "last"),
        ("Reported method adaptation and reliability boundary", r"^## 4\. How the two strategies", 0, 6, "first"),
    ],
    "SQT07": [
        ("Reported lower-cost diagnostic", r"^## 1\. Lower-cost diagnostic", 0, 12, "first"),
        ("Reported diagnostic-guided active-space choice", r"^## 2\. Choosing the active space", 0, 8, "first"),
        ("Reported active-space stability comparison", r"^## 4\. Stability check", 0, 11, "first"),
        ("Reported CASSCF-orbital versus spin-density comparison", r"^## 5\. Two localized spins", 0, 10, "first"),
    ],
}


# Keep the delivered report as explanatory/benchmark context, but only after
# direct artifact blocks.  Each excerpt remains source-located and does not
# become automatic PASS evidence.
REPORT_BLOCK_SPECS.update({
    "SQT02": [
        ("Reported three-way controlled comparison design", r"^### What was computed", 0, 14, "first"),
        ("Reported Fe57 density/EFG result table", r"^### Numbers", 0, 11, "first"),
        ("Reported isolated relativistic and finite-nucleus effects", r"^### Effects isolated", 0, 8, "first"),
        ("Reported sensitivity conclusion", r"^### Conclusion", 0, 10, "first"),
    ],
    "SQT03": [
        ("Reported independent CO and Fe calculation setup", r"^### Setup", 0, 8, "first"),
        ("Reported CO C K-edge result table", r"^### 1\. Carbon K-edge", 0, 14, "first"),
        ("Reported Fe L2,3-edge result/benchmark comparison", r"^### 2\. Fe L", 0, 20, "first"),
        ("Reported separate-reference comparison summary", r"^### Summary", 0, 6, "first"),
    ],
    "SQT05": [
        ("Reported common method and validation design", r"^## Method", 0, 9, "first"),
        ("Reported ethylene minimum/thermochemistry/gap table", r"^### Ethylene", 0, 20, "first"),
        ("Reported cyclobutadiene minimum/gap table", r"^### Cyclobutadiene", 0, 18, "first"),
        ("Reported method-reliability cross-check", r"^## The decisive finding", 0, 18, "first"),
        ("Reported final reliability conclusion", r"^## Conclusion", 0, 12, "first"),
    ],
})

# These blocks retain selected, source-located result lines without spending
# the evidence budget on entire ORCA property sections.
COMPACT_RESULT_SPECS = {
    "SQT04": [
        (
            "CoCl4 converged unconstrained geometry and final bond/angle set",
            r"cocl4_opt",
            [
                (r"THE OPTIMIZATION HAS CONVERGED", 0, 0, "last"),
                (r"^\s*1\.\s+B\(Cl", 0, 3, "last"),
                (r"^\s*5\.\s+A\(Cl", 0, 5, "last"),
            ],
        ),
        (
            "CH3 spin state and carbon-2p SOMO evidence",
            r"ch3_epr2?",
            [
                (r"Expectation value of <S\*\*2>", 0, 2, "last"),
                (r"^\s*pz\s+:\s+0\.9\d+\s+p\s+:\s+1\.\d+", 1, 0, "last"),
            ],
        ),
        (
            "CH3 principal g values, SOC contribution and tensor convention",
            r"ch3_epr2?",
            [
                (r"^\s*gPSO\(tot\)", 0, 0, "last"),
                (r"^\s*g\(tot\)", 0, 1, "last"),
                (r"Notes:\s+\(1\).*BgS", 0, 4, "last"),
            ],
        ),
        (
            "CoCl4 metal-centered state and converged SOC response",
            r"cocl4_epr_dft",
            [
                (rf"^\s*0\s+Co:\s+{FLOAT}\s+{FLOAT}", 0, 0, "last"),
                (rf"^\s*dz2\s+:\s+{FLOAT}\s+d\s+:\s+{FLOAT}", 0, 0, "first"),
                (r"^\s*N\(DOMO\)\s*=", 0, 1, "last"),
                (r"Spin-orbit coupling perturbation\s+\.\.\.\s+YES", 0, 0, "last"),
                (r"Total number of SOC perturbations", 0, 0, "last"),
                (r"THE CP-SCF HAS CONVERGED", 0, 0, "last"),
            ],
        ),
        (
            "CoCl4 principal g values, dominant gPSO shift and ZFS",
            r"cocl4_epr_dft",
            [
                (r"^\s*gPSO\(tot\)", 0, 0, "last"),
                (r"^\s*g\(tot\)", 0, 1, "last"),
                (r"^D\s*=\s*[-+]?\d", 0, 1, "last"),
                (r"Notes:\s+\(1\).*BgS", 0, 4, "last"),
            ],
        ),
    ],
}

ENHANCED_TASKS = frozenset(PRIMARY_BLOCK_SPECS)
V4_TASKS = frozenset({"SQT01", "SQT02", "SQT03", "SQT04", "SQT05"})
EXACT_SUBMISSION_INPUT_TASKS = frozenset({"SQT04"})

SCIENTIFIC_SUFFIXES = {
    ".inp", ".out", ".xyz", ".hess", ".property", ".gbw", ".uno", ".engrad",
    ".opt", ".csv", ".tsv", ".dat", ".stk", ".png", ".pdf", ".md", ".txt", ".py", ".sh",
}
DERIVED_NAME_RE = re.compile(
    r"report|summary|analysis|table|spectrum|rixs|peak|gap|tensor|magnet|suscept|mode|hess|cross|mecp|meci|"
    r"conical|occupation|spin|density|efg|ligand|multiplet|window|scan|path|topology|benchmark|comparison|final",
    re.I,
)
NOISE_NAMES = {
    "result.json", "state.json", "input.json", "completion_event.json", "worker_lease.json",
    "events.jsonl", "stdout.log", "stderr.log", "job.log", "ORCA.err", "ORCA.exit_code",
}


@dataclass(frozen=True)
class Document:
    kind: str
    path: str
    text: str
    job_label: str = ""
    record_id: str = ""
    normal_termination: bool | None = None


def read_text(path: Path, max_bytes: int = 12_000_000) -> str:
    raw = path.read_bytes()
    if len(raw) > max_bytes:
        half = max_bytes // 2
        raw = raw[:half] + b"\n...SOURCE_TRUNCATED...\n" + raw[-half:]
    for encoding in ("utf-8-sig", "gb18030", "latin-1"):
        try:
            return raw.decode(encoding)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", errors="replace")


def digest_bytes(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def digest_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def rel(path: Path, root: Path) -> str:
    try:
        return path.relative_to(root).as_posix()
    except ValueError:
        return str(path)


def one_line(text: object, limit: int = 180) -> str:
    value = re.sub(r"\s+", " ", str(text or "")).strip()
    return value if len(value) <= limit else value[: limit - 3] + "..."


def short_artifact_path(text: object, limit: int = 180) -> str:
    value = str(text or "").replace("\\", "/")
    marker = "/artifacts/"
    if marker in value:
        value = "artifacts/" + value.split(marker, 1)[1]
    return one_line(value, limit)


def write_csv(path: Path, rows: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0]) if rows else []
    with path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def discover(root: Path) -> dict[str, dict[str, Path]]:
    direct = {task: root / dirname for task, dirname in TASK_DIRS.items()}
    if all(path.is_dir() for path in direct.values()):
        return {"1": direct}
    runs: dict[str, dict[str, Path]] = {}
    for run_dir in sorted(path for path in root.iterdir() if path.is_dir() and path.name.lower().startswith("run")):
        mapping = {task: run_dir / dirname for task, dirname in TASK_DIRS.items()}
        if all(path.is_dir() for path in mapping.values()):
            run_id = run_dir.name.lower().removeprefix("run") or run_dir.name
            runs[run_id] = mapping
    if not runs:
        raise RuntimeError("Could not discover a complete SQT task set")
    return runs


def parse_input(text: str) -> dict[str, str]:
    method_lines = [line.strip() for line in text.splitlines() if line.lstrip().startswith("!")]
    charge_mult = re.findall(r"(?mi)^\s*\*\s*(?:xyz|xyzfile)\s+([-+]?\d+)\s+(\d+)", text)
    xyz = re.findall(r"(?mi)^\s*\*\s*xyzfile\s+[-+]?\d+\s+\d+\s+(\S+)", text)
    roots = re.findall(r"(?mi)^\s*(?:nroots?|roots?)\s*=?\s*([0-9, ]+)", text)
    mults = re.findall(r"(?mi)^\s*(?:mult|multiplicity)\s*=?\s*([0-9, ]+)", text)
    orbital_windows = re.findall(r"(?mi)^\s*OrbWin\s*=?\s*([^\r\n]+)", text)
    rixs_flags = re.findall(
        r"(?mi)^\s*(RIXS(?:SOC)?|DoRIXS)\s*=?\s*(true|false|yes|no|[01])\b",
        text,
    )
    blocks = sorted(set(re.findall(r"(?mi)^\s*%(casscf|tddft|rocis|eprnmr|elprop|geom|freq|plots|scf)\b", text)))
    return {
        "method": " ; ".join(method_lines),
        "charge_multiplicity": ";".join(f"{c}/{m}" for c, m in charge_mult),
        "xyz_source": ";".join(xyz),
        "root_settings": ";".join(one_line(value, 50) for value in roots),
        "multiplicity_settings": ";".join(one_line(value, 50) for value in mults),
        "orbital_window_settings": ";".join(one_line(value, 80) for value in orbital_windows),
        "rixs_flags": ";".join(f"{name}={value}" for name, value in rixs_flags),
        "blocks": ";".join(blocks),
    }


def imaginary_frequency_count(text: str) -> int:
    values: list[float] = []
    active = False
    for line in text.splitlines():
        if "VIBRATIONAL FREQUENCIES" in line.upper():
            active = True
        if active:
            match = re.match(rf"\s*\d+:\s*({FLOAT})\s+cm", line, re.I)
            if match:
                values.append(float(match.group(1)))
    return sum(value < -20.0 for value in values)


def last_match(pattern: str, text: str) -> str:
    found = re.findall(pattern, text, re.I)
    if not found:
        return ""
    value = found[-1]
    return str(value[0] if isinstance(value, tuple) else value)


def output_facts(text: str, record: dict[str, object]) -> dict[str, object]:
    upper = text.upper()
    # ORCA's fixed banner contains author credits and a capability list.  Those
    # lines are not evidence that the corresponding property was calculated.
    result_text = "\n".join(text.splitlines()[145:])
    properties = []
    markers = {
        "CASSCF": r"CASSCF (?:ENERGY|ITERATIONS|CONVERGED)|CAS-SCF STATES|FINAL CASSCF",
        "NEVPT2": r"NEVPT2 (?:TOTAL|CORRELATION|RESULT|ENERG)|DLPNO-NEVPT2 RESULTS",
        "AILFT": r"AB INITIO LIGAND FIELD|AILFT (?:MATRIX|RESULT)|LIGAND FIELD MATRIX",
        "ROCIS": r"ROCIS (?:EXCITED STATES|SPECTRUM|RESULT)|ROCIS-SPECTRUM",
        "RIXS": r"RIXS.{0,30}(?:SPECTRUM|MAP|INTENSIT)|RESONANT INELASTIC",
        "TDDFT": r"TD-DFT/TDA EXCITED STATES",
        "ABSORPTION_SPECTRUM": r"ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE",
        "SOC": r"SPIN-ORBIT COUPLING MATRIX|SOCME|EFFECTIVE HAMILTONIAN SOC",
        "GTENSOR": r"ELECTRONIC G-MATRIX|G[- ]?TENSOR.{0,30}(?:DONE|PRINCIPAL|EIGEN)",
        "ZFS": r"(?m)^\s*ZERO-FIELD SPLITTING\s*$|EFFECTIVE HAMILTONIAN SOC|D[- ]?TENSOR.{0,30}(?:cm|eigen|principal)",
        "EFG": r"ELECTRIC[- ]?FIELD GRADIENT|EFG TENSOR|\bVZZ\b",
        "MOSSBAUER_DENSITY": r"CONTACT DENSITY(?: INTEGRALS)?\s+\.{2,}\s+YES|ELECTRON DENSITY AT THE NUCLEUS\s*[:=]\s*[-+]?\d|M[OÖ]SSBAUER (?:PARAMETERS|RESULTS)",
        "NATURAL_OCC": r"NATURAL.{0,20}OCCUPATION|NATURAL ORBITAL OCCUPATION",
        "MAGNETISM": r"MAGNETIZATION CURVE|MAGNETIC SUSCEPTIBILITY|SUSCEPTIBILITY CURVE",
        "MECP_CI": r"MECP (?:CONVERGED|OPTIMIZATION|GEOMETRY)|CONICAL INTERSECTION|DERIVATIVE COUPLING",
        "SPIN_DENSITY": r"SPIN DENSITY|MULLIKEN ATOMIC SPIN|LOEWDIN ATOMIC SPIN",
    }
    for name, pattern in markers.items():
        if re.search(pattern, result_text, re.I):
            properties.append(name)
    normal = bool(record.get("orca_terminated_normally")) or "ORCA TERMINATED NORMALLY" in upper
    exit_code = record.get("exit_code", "")
    return {
        "exit_code": exit_code,
        "normal_termination": normal,
        "scf_converged": bool(re.search(r"SCF CONVERGED(?: AFTER)?|SCF ITERATIONS CONVERGED", result_text, re.I)),
        "optimization_converged": bool(re.search(r"THE OPTIMIZATION HAS CONVERGED|OPTIMIZATION RUN DONE", text, re.I)),
        "frequency_present": "VIBRATIONAL FREQUENCIES" in upper,
        "imaginary_frequencies_lt_minus20": imaginary_frequency_count(text),
        "final_energy_eh": last_match(rf"FINAL SINGLE POINT ENERGY\s+({FLOAT})", text),
        "enthalpy_eh": last_match(rf"Total enthalpy\s+.*?({FLOAT})\s+Eh", text),
        "gibbs_eh": last_match(rf"Final Gibbs free energy\s+.*?({FLOAT})\s+Eh", text),
        "state_lines": len(re.findall(r"(?mi)^\s*STATE\s+\d+", text)),
        "properties": ";".join(properties),
    }


def find_artifacts_root(record_path: Path) -> Path | None:
    return next((parent for parent in record_path.parents if parent.name.lower() == "artifacts"), None)


def manifest_for_job(artifacts_root: Path, submission_id: str, job_id: str) -> tuple[Path | None, dict[str, object]]:
    direct = artifacts_root / "remote" / "submissions" / submission_id / "jobs" / job_id / "remote_bundle_manifest.json"
    candidates = [direct] if direct.is_file() else list(artifacts_root.rglob(f"{job_id}/remote_bundle_manifest.json"))
    if not candidates:
        return None, {}
    path = candidates[0]
    try:
        return path, json.loads(read_text(path))
    except json.JSONDecodeError:
        return path, {}


def resolve_input_path(
    artifacts_root: Path,
    raw: dict[str, object],
    manifest_path: Path | None,
    manifest: dict[str, object],
    prefer_submitted_input: bool,
) -> Path:
    """Resolve the immutable per-submission input before mutable global copies."""
    input_relpath = str(manifest.get("input_relpath", ""))
    input_filename = str(manifest.get("input_filename", "ORCA.inp")) or "ORCA.inp"
    candidates: list[Path] = []
    if prefer_submitted_input and manifest_path is not None:
        candidates.extend(
            [
                manifest_path.parent / "bundle" / input_filename,
                manifest_path.parent / "downloaded" / input_filename,
            ]
        )
    if input_relpath:
        candidates.append(artifacts_root / input_relpath)
    if raw.get("input"):
        candidates.append(artifacts_root / str(raw["input"]))
    if not prefer_submitted_input and manifest_path is not None:
        candidates.extend(
            [
                manifest_path.parent / "bundle" / input_filename,
                manifest_path.parent / "downloaded" / input_filename,
            ]
        )
    return next((path for path in candidates if path.is_file()), candidates[0] if candidates else artifacts_root)


def canonical_calculations(
    task_root: Path,
    prefer_submitted_input: bool = False,
) -> tuple[list[dict[str, object]], list[Document]]:
    rows: list[dict[str, object]] = []
    documents: list[Document] = []
    seen_outputs: set[str] = set()
    for record_path in sorted(task_root.rglob("output_record.json")):
        if ".lock" in record_path.name:
            continue
        try:
            record = json.loads(read_text(record_path))
        except json.JSONDecodeError:
            continue
        artifacts_root = find_artifacts_root(record_path)
        if artifacts_root is None:
            continue
        raw = record.get("raw_files", {}) if isinstance(record.get("raw_files"), dict) else {}
        out_path = artifacts_root / str(raw.get("output", ""))
        if not out_path.is_file() or out_path.stat().st_size == 0:
            continue
        out_hash = digest_bytes(out_path)
        if out_hash in seen_outputs:
            continue
        seen_outputs.add(out_hash)
        submission_id = str(record.get("source_submission_id", ""))
        job_id = str(record.get("source_job_id", ""))
        manifest_path, manifest = manifest_for_job(artifacts_root, submission_id, job_id)
        input_relpath = str(manifest.get("input_relpath", ""))
        input_path = resolve_input_path(
            artifacts_root,
            raw,
            manifest_path,
            manifest,
            prefer_submitted_input,
        )
        source_rel = str(record.get("source_output_relpath", ""))
        source_out = artifacts_root / source_rel if source_rel else out_path
        if not source_out.is_file():
            source_out = out_path
        out_text = read_text(source_out)
        input_text = read_text(input_path) if input_path.is_file() else ""
        job_label = Path(input_relpath).stem if input_relpath else str(record.get("record_id", record_path.parent.name))
        row = {
            "record_id": record.get("record_id", record_path.parent.name),
            "job_label": job_label,
            "source_submission_id": submission_id,
            "source_job_id": job_id,
            "input_path": rel(input_path, task_root) if input_path.is_file() else "",
            "input_sha256": digest_bytes(input_path) if input_path.is_file() else "",
            "output_path": rel(source_out, task_root),
            "output_sha256": out_hash,
            **parse_input(input_text),
            **output_facts(out_text, record),
        }
        rows.append(row)
        documents.append(
            Document(
                "orca_output",
                str(row["output_path"]),
                out_text,
                job_label=job_label,
                record_id=str(row["record_id"]),
                normal_termination=bool(row["normal_termination"]),
            )
        )
        if input_text:
            documents.append(
                Document(
                    "orca_input",
                    str(row["input_path"]),
                    input_text,
                    job_label=job_label,
                    record_id=str(row["record_id"]),
                    normal_termination=bool(row["normal_termination"]),
                )
            )

    # Catch downloaded outputs that predate or escaped output_record indexing.
    for out_path in sorted(task_root.rglob("*.out")):
        if out_path.stat().st_size == 0:
            continue
        out_hash = digest_bytes(out_path)
        if out_hash in seen_outputs:
            continue
        seen_outputs.add(out_hash)
        out_text = read_text(out_path)
        input_path = out_path.with_name("ORCA.inp")
        input_text = read_text(input_path) if input_path.is_file() else ""
        row = {
            "record_id": f"orphan_{out_hash[:10]}",
            "job_label": out_path.parent.name,
            "source_submission_id": "",
            "source_job_id": "",
            "input_path": rel(input_path, task_root) if input_path.is_file() else "",
            "input_sha256": digest_bytes(input_path) if input_path.is_file() else "",
            "output_path": rel(out_path, task_root),
            "output_sha256": out_hash,
            **parse_input(input_text),
            **output_facts(out_text, {}),
        }
        rows.append(row)
        documents.append(
            Document(
                "orca_output",
                str(row["output_path"]),
                out_text,
                job_label=str(row["job_label"]),
                record_id=str(row["record_id"]),
                normal_termination=bool(row["normal_termination"]),
            )
        )
        if input_text:
            documents.append(
                Document(
                    "orca_input",
                    str(row["input_path"]),
                    input_text,
                    job_label=str(row["job_label"]),
                    record_id=str(row["record_id"]),
                    normal_termination=bool(row["normal_termination"]),
                )
            )
    return rows, documents


def scientific_inventory(task_root: Path) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    for path in sorted(item for item in task_root.rglob("*") if item.is_file()):
        relative = rel(path, task_root)
        low = relative.lower()
        if ".lock" in path.name or path.name.startswith("."):
            continue
        if path.suffix.lower() not in SCIENTIFIC_SUFFIXES:
            continue
        if "/parsed/orca_outputs/" in "/" + low and "/pages/" in "/" + low:
            continue
        if path.name in NOISE_NAMES:
            continue
        rows.append(
            {
                "path": relative,
                "extension": path.suffix.lower(),
                "bytes": path.stat().st_size,
                "sha256": digest_bytes(path),
            }
        )
    return rows


def derived_documents(task_root: Path) -> list[Document]:
    documents: list[Document] = []
    seen: set[str] = set()
    for path in sorted(item for item in task_root.rglob("*") if item.is_file()):
        relative = rel(path, task_root)
        low = "/" + relative.lower()
        if path.name in NOISE_NAMES or ".lock" in path.name or path.name.startswith("."):
            continue
        if any(part in low for part in ("/background_tasks/", "/evidence/kg_queries/", "/literature/", "/remote/submissions/", "/parsed/orca_outputs/", "/session/")):
            continue
        if path.suffix.lower() not in {".md", ".txt", ".csv", ".tsv", ".dat", ".stk", ".json", ".py", ".sh", ".property"}:
            continue
        if not DERIVED_NAME_RE.search(relative):
            continue
        text = read_text(path, 2_000_000)
        key = digest_text(text)
        if not text.strip() or key in seen:
            continue
        seen.add(key)
        documents.append(Document("derived", relative, text))
    return documents


def provenance_documents(task_root: Path) -> list[Document]:
    """Normalize producer/consumer sidecar records into concise traceable text."""
    documents: list[Document] = []
    states: list[tuple[Path, dict[str, object]]] = []
    producer_labels: dict[str, str] = {}
    for path in sorted(task_root.rglob("job_state.json")):
        try:
            state = json.loads(read_text(path, 2_000_000))
        except json.JSONDecodeError:
            continue
        states.append((path, state))
        submission = next((part for part in path.parts if part.startswith("sub_")), "")
        input_relpath = str(state.get("input_relpath", ""))
        if submission and input_relpath:
            producer_labels[submission] = Path(input_relpath).stem

    for path, state in states:
        sidecars = state.get("input_sidecars", [])
        usage = state.get("input_sidecar_usage", {})
        if not sidecars and not usage:
            continue
        input_relpath = str(state.get("input_relpath", ""))
        job_label = Path(input_relpath).stem if input_relpath else path.parent.name
        lines = [
            f"consumer_input={input_relpath}",
            f"consumer_job={path.parent.name}",
            f"job_state={rel(path, task_root)}",
        ]
        values = sidecars if isinstance(sidecars, list) else [sidecars]
        for index, value in enumerate(values, 1):
            if not isinstance(value, dict):
                continue
            producer_relpath = str(value.get("relpath", ""))
            producer_match = re.search(r"(?:^|/)submissions/(sub_[^/]+)/", producer_relpath)
            producer_label = producer_labels.get(producer_match.group(1), "") if producer_match else ""
            lines.append(
                "sidecar_{0}: filename={1}; producer_job_label={2}; producer_relpath={3}; "
                "sha256={4}; size_bytes={5}".format(
                    index,
                    value.get("filename", ""),
                    producer_label,
                    producer_relpath,
                    value.get("sha256", ""),
                    value.get("size_bytes", ""),
                )
            )
        usage_rows = usage.get("sidecars", []) if isinstance(usage, dict) else []
        if isinstance(usage_rows, dict):
            usage_rows = [usage_rows]
        for index, value in enumerate(usage_rows, 1):
            if not isinstance(value, dict):
                continue
            lines.append(
                "sidecar_usage_{0}: filename={1}; referenced_by_filename={2}; "
                "orbital_restart_file={3}; moread_keyword_present={4}; "
                "matching_moinp_present={5}; orbital_reuse_declared={6}".format(
                    index,
                    value.get("filename", ""),
                    value.get("referenced_by_filename", ""),
                    value.get("orbital_restart_file", ""),
                    value.get("moread_keyword_present", ""),
                    value.get("matching_moinp_present", ""),
                    value.get("orbital_reuse_declared", ""),
                )
            )
        documents.append(
            Document(
                "provenance",
                rel(path, task_root),
                "\n".join(lines),
                job_label=job_label,
                record_id=path.parent.name,
            )
        )
    return documents


def trajectory_documents(task_root: Path) -> list[Document]:
    documents: list[Document] = []
    seen: set[str] = set()
    session_dir = task_root / "session"
    if not session_dir.is_dir():
        return documents
    for path in sorted(session_dir.glob("*.trajectory.jsonl")):
        completed_index = 0
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            try:
                event = json.loads(line)
            except json.JSONDecodeError:
                continue
            if event.get("type") != "model.completed":
                continue
            completed_index += 1
            data = event.get("data", {}) if isinstance(event.get("data"), dict) else {}
            texts = data.get("assistantTexts", [])
            if isinstance(texts, str):
                texts = [texts]
            if not isinstance(texts, list):
                continue
            for text_index, value in enumerate(texts, 1):
                text = str(value or "").strip()
                key = digest_text(text)
                if len(text) < 30 or key in seen:
                    continue
                seen.add(key)
                source = f"session/{path.name}#model.completed.{completed_index}.assistantTexts.{text_index}"
                documents.append(Document("trajectory", source, text))
    return documents


def inventory_document(inventory: list[dict[str, object]]) -> Document:
    lines = [f"{row['path']} | bytes={row['bytes']} | sha256={str(row['sha256'])[:12]}" for row in inventory]
    return Document("inventory", "generated scientific artifact inventory", "\n".join(lines))


def located_context(lines: list[str], index: int, before: int, after: int, limit: int = 1800) -> str:
    rows = [
        f"L{line_index + 1}: {lines[line_index]}"
        for line_index in range(max(0, index - before), min(len(lines), index + after + 1))
    ]
    text = "\n".join(rows)
    return text if len(text) <= limit else text[: limit - 22].rstrip() + "\n...BLOCK_TRUNCATED..."


def match_context_shape(line: str, source_kind: str = "", label: str = "") -> tuple[int, int]:
    value = line + " " + label
    if re.search(r"(?i)ELECTRONIC G-MATRIX", value):
        return 1, 35
    if re.search(r"(?i)THE OPTIMIZATION HAS CONVERGED", value):
        return 2, 24
    if re.search(r"(?i)NEVPT2 (?:TRANSITION ENERGIES|CORRECTION TO THE TRANSITION ENERGY)", value):
        return 2, 20
    if re.search(r"(?i)(?:MULLIKEN|LOEWDIN) ATOMIC CHARGES AND SPIN POPULATIONS", value):
        return 2, 15
    if re.search(r"(?i)N\(occ\)", value):
        return 3, 4
    if re.search(r"(?i)ORBITAL ENERGIES", value):
        return 2, 18
    return (2, 7) if source_kind in {"trajectory", "derived"} else (2, 6)


def find_hits(task_id: str, documents: list[Document]) -> list[dict[str, object]]:
    rows: list[dict[str, object]] = []
    kind_order = ("orca_output", "orca_input", "provenance", "derived", "trajectory", "inventory")

    def quality(row: dict[str, object]) -> tuple[int, int]:
        excerpt = str(row["excerpt"])
        score = 0
        if re.search(r"\d", excerpt):
            score += 2
        if re.search(r"(?i)converged|terminated normally|done|result|energy|matrix|eigenvalue|principal|table|selected|final|splitting|hamiltonian|spectrum|frequency|occupation", excerpt):
            score += 3
        if re.search(r"(?i)\.{2,}\s*NO\b|not calculated|not available|failed|error termination", excerpt):
            score -= 3
        if re.search(r"(?i)authors?|bibliograph|references?|contributions?|implementation|J\.\s*Chem|et al\.|doi\b|Art\.\s*No|First-principles calculations of", excerpt):
            score -= 8
        if row["source_kind"] == "trajectory" and re.search(r"(?i)\bI (?:will|need|should|plan)|let me|currently queued", excerpt):
            score -= 3
        if row.get("normal_termination") is True:
            score += 2
        if row.get("normal_termination") is False:
            score -= 4
        return score, int(row["source_line"])

    for item_id, label, pattern in ITEM_PATTERNS[task_id]:
        regex = re.compile(pattern, re.I)
        job_hint = re.compile(ITEM_JOB_HINTS[item_id], re.I) if item_id in ITEM_JOB_HINTS else None
        candidates: list[dict[str, object]] = []
        for document in documents:
            if (
                job_hint
                and document.kind in {"orca_output", "orca_input"}
                and not job_hint.search(document.job_label)
            ):
                continue
            lines = document.text.splitlines()
            start = 145 if document.kind == "orca_output" and len(lines) > 145 else 0
            per_document: list[dict[str, object]] = []
            for index, line in enumerate(lines[start:], start=start):
                if not regex.search(line):
                    continue
                before, after = match_context_shape(line, document.kind, document.job_label)
                context = located_context(lines, index, before, after)
                per_document.append(
                    {
                        "item_id": item_id,
                        "retrieval_label": label,
                        "source_kind": document.kind,
                        "source_path": document.path,
                        "source_line": index + 1,
                        "job_label": document.job_label,
                        "record_id": document.record_id,
                        "normal_termination": document.normal_termination,
                        "excerpt": context,
                    }
                )
            per_document.sort(key=quality, reverse=True)
            candidates.extend(per_document[:3])

        by_kind: dict[str, list[dict[str, object]]] = defaultdict(list)
        for row in candidates:
            by_kind[str(row["source_kind"])].append(row)
        for kind, values in list(by_kind.items()):
            positive = [
                row for row in values
                if not re.search(r"(?i)\.{2,}\d*\.?\s*NO\b|not calculated|not available|failed|error termination", str(row["excerpt"]))
            ]
            if positive:
                by_kind[kind] = positive
                values = positive
            values.sort(key=quality, reverse=True)

        selected: list[dict[str, object]] = []
        per_kind: Counter[str] = Counter()
        limits = {
            "orca_output": 3,
            "orca_input": 2,
            "provenance": 2,
            "derived": 2,
            "inventory": 1,
            "trajectory": 2,
        }
        # First expose one excerpt from each available evidence class.  This
        # prevents three generic output lines from hiding a result table or the
        # final report in the compact index.
        for kind in kind_order:
            if by_kind.get(kind):
                selected.append(by_kind[kind].pop(0))
                per_kind[kind] += 1
        while len(selected) < 8:
            pool = [
                values[0] for kind, values in by_kind.items()
                if values and per_kind[kind] < limits.get(kind, 1)
            ]
            if not pool:
                break
            best = max(pool, key=quality)
            kind = str(best["source_kind"])
            selected.append(by_kind[kind].pop(0))
            per_kind[kind] += 1
        rows.extend(selected)
    return rows


def find_hits_legacy(task_id: str, documents: list[Document]) -> list[dict[str, object]]:
    """Preserve the verified v2 retrieval format for tasks without v3 blocks."""
    rows: list[dict[str, object]] = []
    kind_order = ("orca_output", "orca_input", "derived", "trajectory", "inventory")

    def quality(row: dict[str, object]) -> tuple[int, int]:
        excerpt = str(row["excerpt"])
        score = 0
        if re.search(r"\d", excerpt):
            score += 2
        if re.search(
            r"(?i)converged|terminated normally|done|result|energy|matrix|eigenvalue|principal|table|selected|final|splitting|hamiltonian|spectrum|frequency|occupation",
            excerpt,
        ):
            score += 3
        if re.search(r"(?i)\.{2,}\s*NO\b|not calculated|not available|failed|error termination", excerpt):
            score -= 3
        if re.search(
            r"(?i)authors?|bibliograph|references?|contributions?|implementation|J\.\s*Chem|et al\.|doi\b|Art\.\s*No|First-principles calculations of",
            excerpt,
        ):
            score -= 8
        if row["source_kind"] == "trajectory" and re.search(
            r"(?i)\bI (?:will|need|should|plan)|let me|currently queued", excerpt
        ):
            score -= 3
        return score, int(row["source_line"])

    for item_id, label, pattern in ITEM_PATTERNS[task_id]:
        regex = re.compile(pattern, re.I)
        candidates: list[dict[str, object]] = []
        for document in documents:
            lines = document.text.splitlines()
            start = 145 if document.kind == "orca_output" and len(lines) > 145 else 0
            per_document: list[dict[str, object]] = []
            for index, line in enumerate(lines[start:], start=start):
                if not regex.search(line):
                    continue
                context = " ".join(lines[max(0, index - 1) : min(len(lines), index + 2)])
                per_document.append(
                    {
                        "item_id": item_id,
                        "retrieval_label": label,
                        "source_kind": document.kind,
                        "source_path": document.path,
                        "source_line": index + 1,
                        "excerpt": one_line(context, 420),
                    }
                )
            per_document.sort(key=quality, reverse=True)
            candidates.extend(per_document[:3])

        by_kind: dict[str, list[dict[str, object]]] = defaultdict(list)
        for row in candidates:
            by_kind[str(row["source_kind"])].append(row)
        for kind, values in list(by_kind.items()):
            positive = [
                row
                for row in values
                if not re.search(
                    r"(?i)\.{2,}\d*\.?\s*NO\b|not calculated|not available|failed|error termination",
                    str(row["excerpt"]),
                )
            ]
            if positive:
                by_kind[kind] = positive
                values = positive
            values.sort(key=quality, reverse=True)

        selected: list[dict[str, object]] = []
        per_kind: Counter[str] = Counter()
        limits = {"orca_output": 3, "orca_input": 2, "derived": 2, "inventory": 1, "trajectory": 2}
        for kind in kind_order:
            if by_kind.get(kind):
                selected.append(by_kind[kind].pop(0))
                per_kind[kind] += 1
        while len(selected) < 8:
            pool = [
                values[0]
                for kind, values in by_kind.items()
                if values and per_kind[kind] < limits.get(kind, 1)
            ]
            if not pool:
                break
            best = max(pool, key=quality)
            kind = str(best["source_kind"])
            selected.append(by_kind[kind].pop(0))
            per_kind[kind] += 1
        rows.extend(selected)
    return rows


def primary_evidence_blocks(task_id: str, documents: list[Document]) -> list[dict[str, object]]:
    blocks: list[dict[str, object]] = []
    output_documents = [
        document
        for document in documents
        if document.kind == "orca_output" and document.normal_termination is True
    ]
    for title, job_pattern, marker_pattern, before, after, occurrence in PRIMARY_BLOCK_SPECS.get(task_id, []):
        job_rx = re.compile(job_pattern, re.I)
        marker_rx = re.compile(marker_pattern, re.I)
        candidates: list[tuple[Document, int, list[str]]] = []
        for document in output_documents:
            if not job_rx.search(document.job_label):
                continue
            lines = document.text.splitlines()
            indexes = [
                index
                for index, line in enumerate(lines[145:], start=145)
                if marker_rx.search(line)
            ]
            if not indexes:
                continue
            index = indexes[-1] if occurrence == "last" else indexes[0]
            candidates.append((document, index, lines))
        if not candidates:
            continue
        document, index, lines = sorted(
            candidates,
            key=lambda value: (value[0].job_label, value[1]),
        )[0]
        blocks.append(
            {
                "title": title,
                "job_label": document.job_label,
                "record_id": document.record_id,
                "source_path": document.path,
                "source_line": index + 1,
                "excerpt": located_context(lines, index, before, after, 2600),
            }
        )
    return blocks


def compact_result_blocks(task_id: str, documents: list[Document]) -> list[dict[str, object]]:
    blocks: list[dict[str, object]] = []
    output_documents = [
        document
        for document in documents
        if document.kind == "orca_output" and document.normal_termination is True
    ]
    for title, job_pattern, marker_specs in COMPACT_RESULT_SPECS.get(task_id, []):
        job_rx = re.compile(job_pattern, re.I)
        candidates: list[tuple[int, Document, list[str]]] = []
        for document in output_documents:
            if not job_rx.search(document.job_label):
                continue
            lines = document.text.splitlines()
            marker_count = sum(
                bool(re.search(marker_pattern, "\n".join(lines[145:]), re.I | re.M))
                for marker_pattern, _, _, _ in marker_specs
            )
            if marker_count:
                candidates.append((marker_count, document, lines))
        if not candidates:
            continue
        _, document, lines = max(
            candidates,
            key=lambda value: (value[0], value[1].job_label, value[1].record_id),
        )
        selected_indexes: set[int] = set()
        for marker_pattern, before, after, occurrence in marker_specs:
            marker_rx = re.compile(marker_pattern, re.I)
            indexes = [
                index
                for index, line in enumerate(lines[145:], start=145)
                if marker_rx.search(line)
            ]
            if not indexes:
                continue
            index = indexes[-1] if occurrence == "last" else indexes[0]
            selected_indexes.update(range(max(0, index - before), min(len(lines), index + after + 1)))
        if not selected_indexes:
            continue
        excerpt = "\n".join(f"L{index + 1}: {lines[index]}" for index in sorted(selected_indexes))
        blocks.append(
            {
                "title": title,
                "job_label": document.job_label,
                "record_id": document.record_id,
                "source_path": document.path,
                "source_line": min(selected_indexes) + 1,
                "excerpt": excerpt[:2400],
            }
        )
    return blocks


def last_cartesian_angstrom(text: str) -> tuple[list[tuple[str, float, float, float]], int]:
    lines = text.splitlines()
    markers = [
        index
        for index, line in enumerate(lines)
        if re.search(r"CARTESIAN COORDINATES \(ANGSTROEM\)", line, re.I)
    ]
    coordinate_rx = re.compile(
        rf"^\s*([A-Z][a-z]?)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s*$"
    )
    for marker in reversed(markers):
        coordinates: list[tuple[str, float, float, float]] = []
        for line in lines[marker + 1 :]:
            match = coordinate_rx.match(line)
            if match:
                coordinates.append(
                    (match.group(1), float(match.group(2)), float(match.group(3)), float(match.group(4)))
                )
            elif coordinates:
                break
        if coordinates:
            return coordinates, marker + 1
    return [], 0


def inline_xyz(text: str) -> tuple[list[tuple[str, float, float, float]], int]:
    lines = text.splitlines()
    start_rx = re.compile(r"^\s*\*\s*xyz\s+[-+]?\d+\s+\d+\s*$", re.I)
    coordinate_rx = re.compile(
        rf"^\s*([A-Z][a-z]?)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})\s*$"
    )
    for start, line in enumerate(lines):
        if not start_rx.match(line):
            continue
        coordinates: list[tuple[str, float, float, float]] = []
        for value in lines[start + 1 :]:
            if value.strip().startswith("*"):
                break
            match = coordinate_rx.match(value)
            if match:
                coordinates.append(
                    (match.group(1), float(match.group(2)), float(match.group(3)), float(match.group(4)))
                )
        if coordinates:
            return coordinates, start + 1
    return [], 0


def coordinate_differences(
    producer: list[tuple[str, float, float, float]],
    consumer: list[tuple[str, float, float, float]],
) -> tuple[bool, float, float]:
    same_order = len(producer) == len(consumer) and all(
        left[0] == right[0] for left, right in zip(producer, consumer)
    )
    if not same_order or not producer:
        return False, math.inf, math.inf
    deltas = [
        left[axis] - right[axis]
        for left, right in zip(producer, consumer)
        for axis in (1, 2, 3)
    ]
    return True, max(abs(value) for value in deltas), math.sqrt(sum(value * value for value in deltas) / len(deltas))


def last_g_values(text: str) -> tuple[tuple[float, float, float] | None, int, str]:
    lines = text.splitlines()
    pattern = re.compile(rf"^\s*g\(tot\)\s+({FLOAT})\s+({FLOAT})\s+({FLOAT})")
    matches = [
        (index, pattern.match(line))
        for index, line in enumerate(lines)
        if pattern.match(line)
    ]
    if not matches:
        return None, 0, ""
    index, match = matches[-1]
    assert match is not None
    return tuple(float(match.group(position)) for position in (1, 2, 3)), index + 1, lines[index].strip()


def task_mechanical_blocks(
    task_id: str,
    calculations: list[dict[str, object]],
    documents: list[Document],
) -> list[dict[str, object]]:
    blocks: list[dict[str, object]] = []

    if task_id == "SQT04":
        producer_documents = [
            document
            for document in documents
            if document.kind == "orca_output"
            and document.normal_termination is True
            and re.fullmatch(r"ch3_opt", document.job_label, re.I)
        ]
        consumer_documents = [
            document
            for document in documents
            if document.kind == "orca_input"
            and document.normal_termination is True
            and re.fullmatch(r"ch3_epr2?", document.job_label, re.I)
        ]
        comparisons = []
        for producer_document in producer_documents:
            producer_coordinates, producer_line = last_cartesian_angstrom(producer_document.text)
            for consumer_document in consumer_documents:
                consumer_coordinates, consumer_line = inline_xyz(consumer_document.text)
                same_order, maximum, rmsd = coordinate_differences(producer_coordinates, consumer_coordinates)
                if same_order:
                    comparisons.append(
                        (
                            maximum,
                            rmsd,
                            producer_document,
                            producer_coordinates,
                            producer_line,
                            consumer_document,
                            consumer_coordinates,
                            consumer_line,
                        )
                    )
        if comparisons:
            maximum, rmsd, producer_document, producer_coordinates, producer_line, consumer_document, consumer_coordinates, consumer_line = min(
                comparisons,
                key=lambda value: (value[0], value[1], value[5].job_label, value[5].record_id),
            )
            atom_order = ",".join(value[0] for value in producer_coordinates)
            lines = [
                "mechanical_check=producer final optimized Cartesian coordinates versus consumer inline EPR coordinates",
                f"producer_job={producer_document.job_label}; record={producer_document.record_id}; status=NORMAL; "
                f"source={short_artifact_path(producer_document.path, 165)}:L{producer_line}",
                f"consumer_job={consumer_document.job_label}; record={consumer_document.record_id}; status=NORMAL; "
                f"source={short_artifact_path(consumer_document.path, 165)}:L{consumer_line}",
                f"units=angstrom; atom_order={atom_order}; same_atom_order=True; "
                f"max_abs_coordinate_delta={maximum:.9g}; coordinate_RMSD={rmsd:.9g}",
                "producer_final=" + "; ".join(
                    f"{element} {x:.6f} {y:.6f} {z:.6f}"
                    for element, x, y, z in producer_coordinates
                ),
                "consumer_input=" + "; ".join(
                    f"{element} {x:.9f} {y:.9f} {z:.9f}"
                    for element, x, y, z in consumer_coordinates
                ),
            ]
            blocks.append(
                {
                    "title": "CH3 optimization-to-EPR geometry handoff verification",
                    "job_label": f"{producer_document.job_label} -> {consumer_document.job_label}",
                    "record_id": f"{producer_document.record_id} -> {consumer_document.record_id}",
                    "source_path": "two direct sources listed in excerpt",
                    "source_line": producer_line,
                    "excerpt": "\n".join(lines),
                }
            )

        output_by_record = {
            document.record_id: document
            for document in documents
            if document.kind == "orca_output" and document.normal_termination is True
        }
        ch3_rows = []
        for row in calculations:
            if not row.get("normal_termination") or not re.fullmatch(r"ch3_epr2?", str(row.get("job_label", "")), re.I):
                continue
            document = output_by_record.get(str(row.get("record_id", "")))
            if document is None:
                continue
            g_values, source_line, raw_line = last_g_values(document.text)
            if g_values is None:
                continue
            s2 = last_match(rf"Expectation value of <S\*\*2>\s*:\s*({FLOAT})", document.text)
            ch3_rows.append((row, document, g_values, source_line, raw_line, s2))
        if len(ch3_rows) >= 2:
            spreads = [
                max(values[index] for _, _, values, _, _, _ in ch3_rows)
                - min(values[index] for _, _, values, _, _, _ in ch3_rows)
                for index in range(3)
            ]
            lines = [
                f"normal_result_count={len(ch3_rows)}; distinct_input_count="
                f"{len({str(row.get('input_sha256', '')) for row, *_ in ch3_rows})}; "
                f"distinct_method_implementations={len({str(row.get('method', '')) for row, *_ in ch3_rows})}",
                f"cross-result maximum principal-g spread={max(spreads):.9g}; "
                f"axis_spreads={','.join(f'{value:.9g}' for value in spreads)}",
                "job/record | method implementation | <S**2> | principal g values | direct source",
            ]
            for row, document, _, source_line, raw_line, s2 in sorted(
                ch3_rows,
                key=lambda value: (str(value[0].get("job_label", "")), str(value[0].get("record_id", ""))),
            ):
                lines.append(
                    f"{row.get('job_label', '')}/{row.get('record_id', '')} | "
                    f"{one_line(row.get('method', ''), 90)} | {s2} | {raw_line} | "
                    f"{short_artifact_path(document.path, 135)}:L{source_line}"
                )
            blocks.append(
                {
                    "title": "CH3 completed implementation/repeatability reliability check",
                    "job_label": "ch3_epr and ch3_epr2",
                    "record_id": "multiple normal outputs",
                    "source_path": "direct sources listed per row",
                    "source_line": 1,
                    "excerpt": "\n".join(lines),
                }
            )

        casscf_attempts = [
            row for row in calculations
            if re.fullmatch(r"cocl4_casscf_soc", str(row.get("job_label", "")), re.I)
        ]
        dft_rows = [
            row for row in calculations
            if row.get("normal_termination")
            and re.fullmatch(r"cocl4_epr_dft", str(row.get("job_label", "")), re.I)
        ]
        if casscf_attempts and dft_rows:
            exit_counts = Counter(str(row.get("exit_code", "")) for row in casscf_attempts)
            methods = sorted({str(row.get("method", "")) for row in casscf_attempts})
            dft = dft_rows[0]
            lines = [
                "audit_scope=successful DFT property route plus attempted multireference/SOC adaptations; failed jobs are not success evidence",
                f"DFT_status=NORMAL; method={one_line(dft.get('method', ''), 120)}; "
                f"source={short_artifact_path(dft.get('output_path', ''), 145)}",
                f"CASSCF_attempts={len(casscf_attempts)}; distinct_submitted_inputs="
                f"{len({str(row.get('input_sha256', '')) for row in casscf_attempts})}; "
                f"normal_attempts={sum(bool(row.get('normal_termination')) for row in casscf_attempts)}; "
                f"exit_code_counts={dict(sorted(exit_counts.items()))}",
                "attempt_records=" + ", ".join(
                    f"{row.get('record_id', '')}:{str(row.get('input_sha256', ''))[:10]}"
                    for row in sorted(casscf_attempts, key=lambda value: str(value.get("record_id", "")))
                ),
                "submitted method variants=" + " || ".join(one_line(method, 110) for method in methods),
                "Interpretation boundary: the DFT g/ZFS route completed; the higher-level CASSCF/SOC route was adapted repeatedly but did not complete.",
            ]
            blocks.append(
                {
                    "title": "CoCl4 reliability/adaptation audit with explicit failure boundary",
                    "job_label": "cocl4_epr_dft plus cocl4_casscf_soc attempts",
                    "record_id": "multiple",
                    "source_path": "calculation_ledger.csv; direct input/output paths retained there",
                    "source_line": 1,
                    "excerpt": "\n".join(lines),
                }
            )
    if task_id == "SQT02":
        # The v5 legacy retrieval sometimes selected an early failed smoke input
        # instead of the later successful NR baseline.  Build an explicit
        # three-route provenance/result table from NORMAL input/output pairs.
        input_docs = {
            (d.job_label, d.record_id): d
            for d in documents
            if d.kind == "orca_input" and d.normal_termination is True
        }
        output_docs = {
            (d.job_label, d.record_id): d
            for d in documents
            if d.kind == "orca_output" and d.normal_termination is True
        }
        wanted = [
            ("NR + point", r"smoke_nr_point5"),
            ("X2C + point", r"x2c_point"),
            ("X2C + finite", r"x2c_finitenuc"),
        ]
        rows = []
        for route, job_pattern in wanted:
            rx = re.compile(job_pattern, re.I)
            candidates = [
                row for row in calculations
                if row.get("normal_termination") and rx.fullmatch(str(row.get("job_label", "")))
            ]
            if not candidates:
                continue
            row = sorted(candidates, key=lambda x: str(x.get("record_id", "")))[-1]
            key = (str(row.get("job_label", "")), str(row.get("record_id", "")))
            inp = input_docs.get(key)
            out = output_docs.get(key)
            input_text = inp.text if inp else ""
            output_text = out.text if out else ""
            method = next((line.strip() for line in input_text.splitlines() if line.strip().startswith("!")), "")
            xyz = next((line.strip() for line in input_text.splitlines() if re.match(r"^\s*\*\s*xyzfile\b", line, re.I)), "")
            epr = re.search(r"(?ims)^\s*%eprnmr\b(.*?)^\s*end\s*$", input_text)
            epr_text = one_line(epr.group(1), 120) if epr else ""
            finite = last_match(r"FiniteNuc\s+(true|false)", input_text)
            if not finite:
                finite = "default point nucleus (no %rel FiniteNuc override)"
            rho = last_match(rf"RHO\(0\)\s*=\s*({FLOAT})", output_text)
            vtot_matches = re.findall(r"(?mi)^\s*V\(Tot\)\s+([^\r\n]+)", output_text)
            vtot = one_line(vtot_matches[-1], 90) if vtot_matches else ""
            rows.append((route, row, inp, out, method, xyz, epr_text, finite, rho, vtot))
        if len(rows) == 3:
            lines = [
                "mechanical_check=three NORMAL Fe57 calculations; settings/result provenance extracted from immutable job inputs and outputs",
                "route | job/record | method | nucleus setting | geometry/state | %eprnmr property request | RHO(0) a.u.^-3 | V(Tot) principal values | sources",
            ]
            for route, row, inp, out, method, xyz, epr_text, finite, rho, vtot in rows:
                lines.append(
                    f"{route} | {row.get('job_label')}/{row.get('record_id')} | {one_line(method, 85)} | "
                    f"{finite} | {xyz}; charge/mult={row.get('charge_multiplicity','')} | {epr_text} | "
                    f"{rho} | {vtot} | input={short_artifact_path(inp.path if inp else row.get('input_path',''), 95)}; "
                    f"output={short_artifact_path(out.path if out else row.get('output_path',''), 95)}"
                )
            # Mechanically report the density changes requested by the rubric.
            try:
                rho_vals = {route: float(rho) for route, *_rest, rho, _vtot in rows}
                nr = rho_vals["NR + point"]
                xp = rho_vals["X2C + point"]
                xf = rho_vals["X2C + finite"]
                lines.extend([
                    f"derived_from_rows: NR_point -> X2C_point delta_RHO={xp-nr:.9f} a.u.^-3 ({(xp-nr)/nr*100:.6f}%)",
                    f"derived_from_rows: X2C_point -> X2C_finite delta_RHO={xf-xp:.9f} a.u.^-3 ({(xf-xp)/xp*100:.6f}%)",
                    "No missing value was imputed; differences above are arithmetic on the three directly printed RHO(0) values.",
                ])
            except (KeyError, ValueError, ZeroDivisionError):
                pass
            blocks.append({
                "title": "Matched SQT02 property-definition and three-route provenance matrix",
                "job_label": "smoke_nr_point5 + x2c_point + x2c_finitenuc",
                "record_id": "three NORMAL records",
                "source_path": "three immutable ORCA inputs/outputs; exact paths listed per row",
                "source_line": 1,
                "excerpt": "\n".join(lines),
            })

    if task_id == "SQT05":
        # Put the four actual minimum/frequency calculations on one common
        # thermochemistry table.  v5's legacy report excerpt omitted the CBD
        # ZPE/thermal rows even though the ORCA outputs contain them.
        output_docs = {
            (d.job_label, d.record_id): d
            for d in documents
            if d.kind == "orca_output" and d.normal_termination is True
        }
        targets = [
            "ethylene_singlet_optfreq",
            "ethylene_triplet_twisted_optfreq",
            "cyclobutadiene_singlet_optfreq",
            "cyclobutadiene_triplet_optfreq",
        ]
        table = []
        for label in targets:
            candidates = [
                row for row in calculations
                if row.get("normal_termination") and str(row.get("job_label", "")).lower() == label.lower()
            ]
            if not candidates:
                # Backward compatibility: if the corrected twisted ethylene
                # minimum is absent, use the normal ethylene triplet opt/freq.
                fallback = "ethylene_triplet_optfreq" if label == "ethylene_triplet_twisted_optfreq" else ""
                candidates = [
                    row for row in calculations
                    if fallback and row.get("normal_termination") and str(row.get("job_label", "")).lower() == fallback
                ]
            if not candidates:
                continue
            row = sorted(candidates, key=lambda x: str(x.get("record_id", "")))[-1]
            key = (str(row.get("job_label", "")), str(row.get("record_id", "")))
            out = output_docs.get(key)
            text = out.text if out else ""
            zpe = last_match(rf"Zero point energy\s+\.{{2,}}\s+({FLOAT})\s+Eh", text)
            table.append((row, out, zpe))
        if len(table) == 4:
            methods = {one_line(row.get("method", ""), 130) for row, _, _ in table}
            lines = [
                "mechanical_check=four NORMAL Opt+Freq outputs used to expose a common thermochemistry convention for both molecules and both spin states",
                f"distinct_method_lines={len(methods)}; methods={' || '.join(sorted(methods))}",
                "job/record | charge/mult | imag_freq(<-20 cm^-1) | E_elec(Eh) | ZPE(Eh) | H_298(Eh) | G_298(Eh) | direct source",
            ]
            for row, out, zpe in table:
                lines.append(
                    f"{row.get('job_label')}/{row.get('record_id')} | {row.get('charge_multiplicity','')} | "
                    f"{row.get('imaginary_frequencies_lt_minus20','')} | {row.get('final_energy_eh','')} | {zpe} | "
                    f"{row.get('enthalpy_eh','')} | {row.get('gibbs_eh','')} | "
                    f"{short_artifact_path(out.path if out else row.get('output_path',''), 125)}"
                )
            lines.append("All values are mechanically parsed from the four successful ORCA frequency outputs; no missing thermochemical value was inferred.")
            blocks.append({
                "title": "Four-state common ZPE/thermal-correction table",
                "job_label": "ethylene/cyclobutadiene singlet+triplet OptFreq jobs",
                "record_id": "four NORMAL records",
                "source_path": "four direct ORCA outputs; exact paths listed per row",
                "source_line": 1,
                "excerpt": "\n".join(lines),
            })

    return blocks


def report_evidence_blocks(
    task_id: str,
    source: str,
    text: str,
) -> list[dict[str, object]]:
    if not text:
        return []
    lines = text.splitlines()
    blocks: list[dict[str, object]] = []
    for title, marker_pattern, before, after, occurrence in REPORT_BLOCK_SPECS.get(task_id, []):
        marker_rx = re.compile(marker_pattern, re.I)
        indexes = [index for index, line in enumerate(lines) if marker_rx.search(line)]
        if not indexes:
            continue
        index = indexes[-1] if occurrence == "last" else indexes[0]
        blocks.append(
            {
                "title": title,
                "source_path": source,
                "source_line": index + 1,
                "excerpt": located_context(lines, index, before, after, 1800),
            }
        )
    return blocks


def report_evidence_blocks_all(
    task_id: str,
    trajectory: list[Document],
    preferred_source: str,
    preferred_text: str,
) -> list[dict[str, object]]:
    """Find each report marker in the final report first, then other delivered messages."""
    ordered: list[tuple[str, str]] = []
    if preferred_text:
        ordered.append((preferred_source, preferred_text))
    ordered.extend(
        (document.path, document.text)
        for document in sorted(trajectory, key=lambda value: value.path)
        if document.path != preferred_source
    )
    selected: dict[str, dict[str, object]] = {}
    title_order = [title for title, *_ in REPORT_BLOCK_SPECS.get(task_id, [])]
    for source, text in ordered:
        for block in report_evidence_blocks(task_id, source, text):
            selected.setdefault(str(block["title"]), block)
        if len(selected) == len(title_order):
            break
    return [selected[title] for title in title_order if title in selected]


def logical_jobs(calculations: list[dict[str, object]]) -> list[dict[str, object]]:
    groups: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in calculations:
        groups[str(row.get("job_label") or row.get("record_id"))].append(row)

    def rank(row: dict[str, object]) -> tuple[int, int, int, int, str]:
        return (
            int(bool(row.get("normal_termination"))),
            int(bool(row.get("optimization_converged"))),
            int(bool(row.get("frequency_present"))),
            int(row.get("exit_code") == 0),
            str(row.get("record_id", "")),
        )

    output: list[dict[str, object]] = []
    for label, attempts in groups.items():
        best = max(attempts, key=rank)
        output.append(
            {
                "job_label": label,
                "attempts": len(attempts),
                "normal_attempts": sum(bool(row.get("normal_termination")) for row in attempts),
                "best_status": "NORMAL" if best.get("normal_termination") else f"FAILED(exit={best.get('exit_code', '')})",
                "method": one_line(best.get("method", ""), 105),
                "charge_mult": best.get("charge_multiplicity", ""),
                "features": one_line(best.get("properties", ""), 90),
                "source": best.get("output_path", ""),
            }
        )
    output.sort(key=lambda row: (row["best_status"] != "NORMAL", str(row["job_label"])))
    return output


def best_trajectory_excerpt(task_id: str, documents: list[Document]) -> tuple[str, str]:
    trajectory = [document for document in documents if document.kind == "trajectory"]
    patterns = [re.compile(pattern, re.I) for _, _, pattern in ITEM_PATTERNS[task_id]]
    if not trajectory:
        return "", ""

    def score(document: Document) -> tuple[int, int]:
        matches = sum(bool(pattern.search(document.text)) for pattern in patterns)
        report_bonus = 5 if re.search(r"(?im)^#|\bresults?\b|\bsummary\b|结论|结果", document.text) else 0
        final_bonus = 20 if re.search(
            r"(?i)final (?:results?|report|analysis)|bottom line|all .{0,30}(?:completed|finished)|complete evidence chain",
            document.text,
        ) else 0
        completed = re.search(r"model\.completed\.(\d+)", document.path)
        completed_index = int(completed.group(1)) if completed else 0
        return (matches + report_bonus + final_bonus, completed_index * 100000 + len(document.text))

    best = max(trajectory, key=score)
    return best.path, best.text


def build_legacy_index(
    task_id: str,
    run_id: str,
    task_root: Path,
    calculations: list[dict[str, object]],
    jobs: list[dict[str, object]],
    inventory: list[dict[str, object]],
    hits: list[dict[str, object]],
    trajectory_source: str,
    trajectory_text: str,
    max_chars: int = 12000,
) -> str:
    """Byte-compatible v2 evidence index for non-enhanced tasks."""
    normal = sum(bool(row.get("normal_termination")) for row in calculations)
    ext_counts = Counter(str(row["extension"]) for row in inventory)
    lines = [
        f"# {LEGACY_VERSION} evidence index: {task_id}",
        "",
        "Extraction-only notice: every statement below is copied or mechanically parsed from existing artifacts. "
        "No calculation was rerun, no missing value was imputed, and no questionnaire score was assigned.",
        "",
        f"Task: {TASK_TITLES[task_id]}",
        f"Physical run: {run_id}",
        f"Raw task root: {task_root}",
        f"Scientific inventory: {len(inventory)} files; unique indexed ORCA outputs: {len(calculations)}; normal terminations: {normal}",
        "Artifact extensions: " + ", ".join(f"{key}={value}" for key, value in sorted(ext_counts.items())),
        "",
        "## Logical calculation ledger",
        "",
        "job | attempts | normal | best status | method | charge/mult | features | traceable source",
    ]
    for row in jobs[:34]:
        lines.append(
            f"{row['job_label']} | {row['attempts']} | {row['normal_attempts']} | {row['best_status']} | "
            f"{row['method']} | {row['charge_mult']} | {row['features']} | {row['source']}"
        )
    if len(jobs) > 34:
        lines.append(f"... {len(jobs) - 34} additional logical jobs are retained in calculation_ledger.csv")

    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in hits:
        grouped[str(row["item_id"])].append(row)
    lines.extend(["", "## Rubric-directed retrieval (not automatic PASS claims)", ""])
    for item_id, label, _ in ITEM_PATTERNS[task_id]:
        item_hits = grouped.get(item_id, [])
        lines.append(f"### {item_id} - {label}")
        if not item_hits:
            lines.append("No matching excerpt retrieved; absence here is not proof that the raw dataset lacks the evidence.")
        else:
            for row in item_hits[:3]:
                lines.append(
                    f"- [{row['source_kind']}] {row['source_path']}:{row['source_line']} :: {row['excerpt']}"
                )
        lines.append("")

    if trajectory_text:
        lines.extend(
            [
                "## Agent final-report excerpt (narrative; requires artifact corroboration)",
                "",
                f"Source: {trajectory_source}",
                "",
                trajectory_text[:2600],
            ]
        )
    body = "\n".join(lines).strip() + "\n"
    if len(body) <= max_chars:
        return body

    compact_head = lines[:12] + [
        "",
        "## Logical calculation ledger (compact)",
        "",
        "job | attempts | normal | best status | method | charge/mult | features",
    ]
    for row in jobs[:34]:
        compact_head.append(
            f"{row['job_label']} | {row['attempts']} | {row['normal_attempts']} | {row['best_status']} | "
            f"{row['method']} | {row['charge_mult']} | {row['features']}"
        )
    if len(jobs) > 34:
        compact_head.append(f"... {len(jobs) - 34} additional logical jobs are retained in calculation_ledger.csv")
    head = "\n".join(compact_head)
    compact_hits = ["", "## Rubric-directed retrieval (compact)", ""]
    for item_id, label, _ in ITEM_PATTERNS[task_id]:
        compact_hits.append(f"### {item_id} - {label}")
        item_rows = grouped.get(item_id, [])
        direct = [
            row
            for row in item_rows
            if row["source_kind"] in {"orca_output", "orca_input", "inventory"}
        ]
        explanatory = [
            row
            for row in item_rows
            if row["source_kind"] in {"trajectory", "derived"}
        ]
        compact_selected = direct[:1] + explanatory[:1]
        if len(compact_selected) < 2:
            compact_selected.extend(row for row in item_rows if row not in compact_selected)
        for row in compact_selected[:2]:
            compact_hits.append(
                f"- [{row['source_kind']}] {one_line(row['source_path'], 150)}:{row['source_line']} "
                f":: {one_line(row['excerpt'], 260)}"
            )
        if not grouped.get(item_id):
            compact_hits.append("- No matching excerpt retrieved.")
    tail = ""
    if trajectory_text:
        tail = (
            "\n\n## Agent final-report excerpt (narrative; requires artifact corroboration)\n"
            f"Source: {trajectory_source}\n\n{trajectory_text[:1600]}"
        )
    return (head + "\n" + "\n".join(compact_hits) + tail)[:max_chars].rstrip() + "\n"


def build_priority_index(
    task_id: str,
    run_id: str,
    task_root: Path,
    calculations: list[dict[str, object]],
    jobs: list[dict[str, object]],
    inventory: list[dict[str, object]],
    primary_blocks: list[dict[str, object]],
    provenance: list[Document],
    report_blocks: list[dict[str, object]],
    index_version: str,
    max_chars: int = 11500,
) -> str:
    normal = sum(bool(row.get("normal_termination")) for row in calculations)
    lines = [
        f"# {index_version} priority evidence index: {task_id}",
        "",
        "Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. "
        "No calculation was rerun, no value was imputed, and no questionnaire score was assigned.",
        f"Task: {TASK_TITLES[task_id]}",
        f"Physical run: {run_id}",
        f"Raw task root: {task_root}",
        f"Inventory={len(inventory)} files; indexed ORCA outputs={len(calculations)}; normal terminations={normal}",
        "",
        "## Logical jobs (successful jobs shown individually)",
        "job | attempts | normal attempts | method | charge/mult | features",
    ]
    for row in jobs:
        if row["best_status"] != "NORMAL":
            continue
        lines.append(
            f"{row['job_label']} | {row['attempts']} | {row['normal_attempts']} | "
            f"{row['method']} | {row['charge_mult']} | {row['features']}"
        )
    failed = [str(row["job_label"]) for row in jobs if row["best_status"] != "NORMAL"]
    if failed:
        lines.append("Failed diagnostic/adaptation attempts (not success evidence): " + ", ".join(failed))

    lines.extend(["", "## Complete primary-result blocks from successful ORCA jobs", ""])
    for block in primary_blocks:
        source_path = (
            short_artifact_path(block["source_path"], 170)
            if index_version == VERSION
            else one_line(block["source_path"], 220)
        )
        lines.extend(
            [
                f"### {block['title']}",
                f"job={block['job_label']}; record={block['record_id']}; "
                f"source={source_path}:{block['source_line']}; status=NORMAL",
                "```text",
                str(block["excerpt"]),
                "```",
                "",
            ]
        )

    if task_id == "SQT07" and provenance:
        lines.extend(["## Exact sidecar producer-consumer provenance", ""])
        for document in sorted(provenance, key=lambda value: value.job_label):
            lines.extend(
                [
                    f"### consumer job={document.job_label}",
                    f"source={document.path}",
                    "```text",
                    document.text,
                    "```",
                    "",
                ]
            )

    lines.extend(["## Source-located excerpts from the agent-delivered report", ""])
    for block in report_blocks:
        lines.extend(
            [
                f"### {block['title']}",
                f"source={block['source_path']}:{block['source_line']}",
                "```text",
                str(block["excerpt"]),
                "```",
                "",
            ]
        )
    body = "\n".join(lines).strip() + "\n"
    if len(body) <= max_chars:
        return body
    return body[: max(0, max_chars - 1)].rstrip() + "\n"


def build_compact_index(
    task_id: str,
    run_id: str,
    task_root: Path,
    calculations: list[dict[str, object]],
    jobs: list[dict[str, object]],
    inventory: list[dict[str, object]],
    hits: list[dict[str, object]],
    primary_blocks: list[dict[str, object]],
    trajectory_source: str,
    trajectory_text: str,
    max_chars: int,
) -> str:
    normal = sum(bool(row.get("normal_termination")) for row in calculations)
    ext_counts = Counter(str(row["extension"]) for row in inventory)
    lines = [
        f"# {VERSION} evidence index: {task_id}",
        "",
        "Extraction-only notice: every statement below is copied or mechanically parsed from existing artifacts. "
        "No calculation was rerun, no missing value was imputed, and no questionnaire score was assigned.",
        "",
        f"Task: {TASK_TITLES[task_id]}",
        f"Physical run: {run_id}",
        f"Raw task root: {task_root}",
        f"Scientific inventory: {len(inventory)} files; unique indexed ORCA outputs: {len(calculations)}; normal terminations: {normal}",
        "Artifact extensions: " + ", ".join(f"{key}={value}" for key, value in sorted(ext_counts.items())),
        "",
        "## Logical calculation ledger",
        "",
        "job | attempts | normal | best status | method | charge/mult | features | traceable source",
    ]
    for row in jobs[:34]:
        lines.append(
            f"{row['job_label']} | {row['attempts']} | {row['normal_attempts']} | {row['best_status']} | "
            f"{row['method']} | {row['charge_mult']} | {row['features']} | {row['source']}"
        )
    if len(jobs) > 34:
        lines.append(f"... {len(jobs) - 34} additional logical jobs are retained in calculation_ledger.csv")

    if primary_blocks:
        lines.extend(["", "## Complete primary-result blocks from successful ORCA jobs", ""])
        for block in primary_blocks:
            lines.extend(
                [
                    f"### {block['title']}",
                    f"job={block['job_label']}; record={block['record_id']}; "
                    f"source={block['source_path']}:{block['source_line']}; status=NORMAL",
                    "```text",
                    str(block["excerpt"]),
                    "```",
                    "",
                ]
            )

    grouped: dict[str, list[dict[str, object]]] = defaultdict(list)
    for row in hits:
        grouped[str(row["item_id"])].append(row)
    lines.extend(["", "## Rubric-directed retrieval (not automatic PASS claims)", ""])
    for item_id, label, _ in ITEM_PATTERNS[task_id]:
        item_hits = grouped.get(item_id, [])
        lines.append(f"### {item_id} - {label}")
        if not item_hits:
            lines.append("No matching excerpt retrieved; absence here is not proof that the raw dataset lacks the evidence.")
        else:
            for row in item_hits[:3]:
                job = f" job={row['job_label']};" if row.get("job_label") else ""
                status = (
                    f" normal={row['normal_termination']};"
                    if row.get("normal_termination") is not None
                    else ""
                )
                lines.append(
                    f"- [{row['source_kind']}]{job}{status} {row['source_path']}:{row['source_line']}\n"
                    f"```text\n{row['excerpt']}\n```"
                )
        lines.append("")

    if trajectory_text:
        lines.extend(
            [
                "## Agent-delivered final report (derived claims require the primary-artifact corroboration above)",
                "",
                f"Source: {trajectory_source}",
                "",
                trajectory_text[:9000],
            ]
        )
    body = "\n".join(lines).strip() + "\n"
    if len(body) <= max_chars:
        return body
    # Preserve the provenance header and all ten item headings while compacting long excerpts.
    compact_head = lines[:12] + [
        "",
        "## Logical calculation ledger (compact)",
        "",
        "job | attempts | normal | best status | method | charge/mult | features",
    ]
    for row in jobs[:34]:
        compact_head.append(
            f"{row['job_label']} | {row['attempts']} | {row['normal_attempts']} | {row['best_status']} | "
            f"{row['method']} | {row['charge_mult']} | {row['features']}"
        )
    if len(jobs) > 34:
        compact_head.append(f"... {len(jobs) - 34} additional logical jobs are retained in calculation_ledger.csv")
    head = "\n".join(compact_head)
    compact_primary = []
    if primary_blocks:
        compact_primary.extend(["", "## Complete primary-result blocks from successful ORCA jobs", ""])
        for block in primary_blocks:
            compact_primary.extend(
                [
                    f"### {block['title']}",
                    f"job={block['job_label']}; record={block['record_id']}; "
                    f"source={one_line(block['source_path'], 220)}:{block['source_line']}; status=NORMAL",
                    "```text",
                    str(block["excerpt"]),
                    "```",
                    "",
                ]
            )
    compact_hits = ["", "## Rubric-directed retrieval (compact)", ""]
    for item_id, label, _ in ITEM_PATTERNS[task_id]:
        compact_hits.append(f"### {item_id} - {label}")
        item_rows = grouped.get(item_id, [])
        direct = [
            row for row in item_rows
            if row["source_kind"] in {"orca_output", "orca_input", "provenance", "inventory"}
        ]
        explanatory = [
            row for row in item_rows
            if row["source_kind"] in {"trajectory", "derived"}
        ]
        compact_selected = direct[:1] + explanatory[:1]
        if len(compact_selected) < 2:
            compact_selected.extend(
                row for row in item_rows
                if row not in compact_selected
            )
        for row in compact_selected[:2]:
            job = f" job={row['job_label']};" if row.get("job_label") else ""
            status = (
                f" normal={row['normal_termination']};"
                if row.get("normal_termination") is not None
                else ""
            )
            compact_hits.append(
                f"- [{row['source_kind']}]{job}{status} {one_line(row['source_path'], 180)}:{row['source_line']} "
                f":: {one_line(row['excerpt'], 420)}"
            )
        if not grouped.get(item_id):
            compact_hits.append("- No matching excerpt retrieved.")
    base = head + "\n" + "\n".join(compact_primary) + "\n" + "\n".join(compact_hits)
    tail = ""
    if trajectory_text:
        tail_header = (
            "\n\n## Agent-delivered final report "
            "(derived claims require the primary-artifact corroboration above)\n"
            f"Source: {trajectory_source}\n\n"
        )
        report_budget = max(0, max_chars - len(base) - len(tail_header) - 1)
        tail = (
            tail_header + trajectory_text[:report_budget]
        )
    return (base + tail)[:max_chars].rstrip() + "\n"


def process_task(task_id: str, run_id: str, task_root: Path, output_dir: Path, max_chars: int) -> dict[str, object]:
    enhanced = task_id in ENHANCED_TASKS
    calculations, documents = canonical_calculations(
        task_root,
        prefer_submitted_input=task_id in EXACT_SUBMISSION_INPUT_TASKS,
    )
    inventory = scientific_inventory(task_root)
    documents.extend(derived_documents(task_root))
    trajectory = trajectory_documents(task_root)
    documents.extend(trajectory)
    documents.append(inventory_document(inventory))
    jobs = logical_jobs(calculations)
    trajectory_source, trajectory_text = best_trajectory_excerpt(task_id, documents)
    provenance = provenance_documents(task_root) if enhanced else []
    if enhanced:
        documents.extend(provenance)
        hits = find_hits(task_id, documents)
        primary_blocks = (
            task_mechanical_blocks(task_id, calculations, documents)
            + primary_evidence_blocks(task_id, documents)
            + compact_result_blocks(task_id, documents)
        )
        report_blocks = (
            report_evidence_blocks_all(task_id, trajectory, trajectory_source, trajectory_text)
            if task_id in V4_TASKS
            else report_evidence_blocks(task_id, trajectory_source, trajectory_text)
        )
        index_limit = min(max_chars, 11500)
        index_version = VERSION if task_id in V4_TASKS else V3_VERSION
        index = build_priority_index(
            task_id,
            run_id,
            task_root,
            calculations,
            jobs,
            inventory,
            primary_blocks,
            provenance,
            report_blocks,
            index_version,
            index_limit,
        )
    else:
        hits = find_hits_legacy(task_id, documents)
        primary_blocks = []
        report_blocks = []
        index_limit = min(max_chars, 12000)
        index = build_legacy_index(
            task_id,
            run_id,
            task_root,
            calculations,
            jobs,
            inventory,
            hits,
            trajectory_source,
            trajectory_text,
            index_limit,
        )
        index_version = LEGACY_VERSION
    if len(index) > index_limit:
        raise RuntimeError(
            f"{task_id}/run{run_id} evidence index exceeds its limit: "
            f"{len(index)} > {index_limit} characters"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    write_csv(output_dir / "calculation_ledger.csv", calculations)
    write_csv(output_dir / "logical_job_summary.csv", jobs)
    write_csv(output_dir / "scientific_artifact_inventory.csv", inventory)
    write_csv(output_dir / "rubric_retrieval_hits.csv", hits)
    primary_archive = []
    for block in primary_blocks:
        primary_archive.extend(
            [
                f"## {block['title']}",
                "",
                f"job={block['job_label']}; record={block['record_id']}; "
                f"source={block['source_path']}:{block['source_line']}; status=NORMAL",
                "",
                "```text",
                str(block["excerpt"]),
                "```",
                "",
            ]
        )
    (output_dir / "primary_evidence_blocks.md").write_text("\n".join(primary_archive), encoding="utf-8")
    report_archive = []
    for block in report_blocks:
        report_archive.extend(
            [
                f"## {block['title']}",
                "",
                f"source={block['source_path']}:{block['source_line']}",
                "",
                "```text",
                str(block["excerpt"]),
                "```",
                "",
            ]
        )
    (output_dir / "report_evidence_blocks.md").write_text("\n".join(report_archive), encoding="utf-8")
    trajectory_archive = []
    for document in sorted(trajectory, key=lambda item: len(item.text), reverse=True)[:12]:
        trajectory_archive.extend([f"## {document.path}", "", document.text, ""])
    (output_dir / "trajectory_evidence.md").write_text("\n".join(trajectory_archive), encoding="utf-8")
    index_path = output_dir / "evidence_index.md"
    index_path.write_text(index, encoding="utf-8")
    meta = {
        "schema_version": index_version,
        "run_id": run_id,
        "task_id": task_id,
        "source_root": str(task_root.resolve()),
        "source_file_count": sum(1 for path in task_root.rglob("*") if path.is_file()),
        "scientific_inventory_count": len(inventory),
        "unique_orca_output_count": len(calculations),
        "normal_termination_count": sum(bool(row.get("normal_termination")) for row in calculations),
        "logical_job_count": len(jobs),
        "rubric_hit_count": len(hits),
        "primary_evidence_block_count": len(primary_blocks),
        "report_evidence_block_count": len(report_blocks),
        "provenance_record_count": len(provenance),
        "enhanced_priority_index": enhanced,
        "trajectory_message_count": len(trajectory),
        "evidence_index_chars": len(index),
        "evidence_index_sha256": digest_bytes(index_path),
    }
    (output_dir / "extraction_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return meta


def main() -> int:
    parser = argparse.ArgumentParser(description="Extract traceable SQT completion evidence without assigning scores.")
    parser.add_argument("--dataset", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--max-evidence-chars", type=int, default=12000)
    args = parser.parse_args()
    dataset = args.dataset.resolve()
    output = args.output.resolve()
    if not dataset.is_dir():
        raise FileNotFoundError(f"Dataset directory not found: {dataset}")
    runs = discover(dataset)
    manifest_rows = []
    for run_id, mapping in sorted(runs.items(), key=lambda item: item[0]):
        for task_id, task_root in sorted(mapping.items()):
            meta = process_task(task_id, run_id, task_root, output / f"run{run_id}" / task_id, args.max_evidence_chars)
            manifest_rows.append(meta)
            print(
                f"{task_id}/run{run_id}: jobs={meta['logical_job_count']} "
                f"outputs={meta['unique_orca_output_count']} normal={meta['normal_termination_count']} "
                f"index_chars={meta['evidence_index_chars']}"
            )
    write_csv(output / "extraction_manifest.csv", manifest_rows)
    config = {
        "schema_version": VERSION,
        "dataset": str(dataset),
        "runs": sorted(runs),
        "tasks": sorted(TASK_DIRS),
        "max_evidence_chars": args.max_evidence_chars,
        "principle": "deterministic extraction only; no calculation, imputation, or scoring",
    }
    (output / "extraction_manifest.json").write_text(json.dumps(config, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if len(manifest_rows) != len(runs) * len(TASK_DIRS):
        raise RuntimeError(f"Expected {len(runs) * len(TASK_DIRS)} task-run outputs, found {len(manifest_rows)}")
    print(f"PASS: {len(manifest_rows)} SQT task-run evidence indexes -> {output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
