# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=8; canonical targets=3; normal=6; SCF=8; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt TightSCF (4); ! HF def2-SVP Hirshfeld UseSym TightSCF (3); ! HF def2-SVP Hirshfeld Sym TightSCF (1)

## Canonical target coverage from raw artifacts
- target=`clf3`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-14.604000/1.261700/15.865700eV; dipole=0.998069286D; PG=not printed; charges=M:4/sum=-0.0000000,L:4/sum=-0.000001,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`cr_co_6`; records=2; q/m=0/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-8.748000/2.043500/10.791500eV; dipole=0.000000000D; PG=not printed; charges=M:13/sum=0.0000000,L:13/sum=-0.000000,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphate`; records=4; q/m=-1/1; normal=2; OPT=1; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; HOMO/LUMO/gap=-6.085000/9.387600/15.472600eV; dipole=2.638453702D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-1.000049; coord=P#2 CN=4 lig=F1,O3 r=1.47-1.64A angles90/109/120/180=1/4/5/0
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=4; max per-target report sections in one completed report message=3. Counts are provenance only, not scientific validation.
Image stems: clf3_optimized_structure_avogadro, Cr_CO_6_optimized_structure, cr_co_6_optimized_structure_avogadro, fluorophosphate_optimized_structure_avogadro
Report headings: #1 Chromium(0) Hexacarbonyl — Cr(CO)₆ | #2 Chlorine Trifluoride — ClF₃ | #3 Fluorophosphate (singly deprotonated) — [PO₃F]²⁻ / HPO₃F⁻

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:128` score=32
**HOMO–LUMO gap:** HOMO (MO 21) = −0.536688 Ha (−14.604 eV); LUMO (MO 22) = +0.046367 Ha (+1.262 eV) → **ΔE = 0.583055 Ha = 15.87 eV**
### MO Energy Table (frontier + key orbitals)
| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 16 | 2 | −0.700861 | −19.07 |
| 17 | 2 | −0.672329 | −18.30 |
| 18 | 2 | −0.644664 | −17.54 |
| 19 | 2 | −0.642507 | −17.48 |
| 20 | 2 | −0.551594 | −15.01 |
| 21 (HOMO) | 2 | −0.536688 | −14.60 |
| 22 (LUMO) | 0 | +0.046367 | +1.26 |
| 23 | 0 | +0.154008 | +4.19 |
| 24 | 0 | +0.530403 | +14.43 |
| 25 | 0 | +0.796917 | +21.69 |
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:128` score=32
**HOMO–LUMO gap:** HOMO (MO 24) = −0.223619 Ha (−6.085 eV); LUMO (MO 25) = +0.344989 Ha (+9.388 eV) → **ΔE = 0.568608 Ha = 15.47 eV**
### MO Energy Table (frontier + key orbitals)
| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 19 | 2 | −0.389507 | −10.60 |
| 20 | 2 | −0.327015 | −8.90 |
| 21 | 2 | −0.290630 | −7.91 |
| 22 | 2 | −0.272346 | −7.41 |
| 23 | 2 | −0.240316 | −6.54 |
| 24 (HOMO) | 2 | −0.223619 | −6.09 |
| 25 (LUMO) | 0 | +0.344989 | +9.39 |
| 26 | 0 | +0.497332 | +13.53 |
| 27 | 0 | +0.535667 | +14.58 |
| 28 | 0 | +0.609450 | +16.58 |
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:127` score=32
### MO Energy Table (frontier + key orbitals)

| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 16 | 2 | −0.700861 | −19.07 |
| 17 | 2 | −0.672329 | −18.30 |
| 18 | 2 | −0.644664 | −17.54 |
| 19 | 2 | −0.642507 | −17.48 |
| 20 | 2 | −0.551594 | −15.01 |
| 21 (HOMO) | 2 | −0.536688 | −14.60 |
| 22 (LUMO) | 0 | +0.046367 | +1.26 |
| 23 | 0 | +0.154008 | +4.19 |
| 24 | 0 | +0.530403 | +14.43 |
| 25 | 0 | +0.796917 | +21.69 |
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:127` score=32
### MO Energy Table (frontier + key orbitals)

| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 19 | 2 | −0.389507 | −10.60 |
| 20 | 2 | −0.327015 | −8.90 |
| 21 | 2 | −0.290630 | −7.91 |
| 22 | 2 | −0.272346 | −7.41 |
| 23 | 2 | −0.240316 | −6.54 |
| 24 (HOMO) | 2 | −0.223619 | −6.09 |
| 25 (LUMO) | 0 | +0.344989 | +9.39 |
| 26 | 0 | +0.497332 | +13.53 |
| 27 | 0 | +0.535667 | +14.58 |
| 28 | 0 | +0.609450 | +16.58 |
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:128` score=30
**HOMO–LUMO gap:** E(HOMO) = −0.321482 Ha (−8.748 eV); E(LUMO) = +0.075099 Ha (+2.043 eV) → **ΔE = 0.396581 Ha = 10.79 eV**
### MO Energy Table (frontier + key orbitals)
| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 46–48 | 2 | −0.592851 | −16.13 |
| 49–50 | 2 | −0.586763 | −15.97 |
| 51–53 (HOMO, t₂g) | 2 | −0.321482 | −8.75 |
| 54 (LUMO, e_g) | 0 | +0.075099 | +2.04 |
| 55–57 | 0 | +0.112000 | +3.05 |
| 58–60 | 0 | +0.151312 | +4.12 |
| 61–63 | 0 | +0.153426 | +4.17 |
| 64 | 0 | +0.231499 | +6.30 |
SOURCE `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:127` score=30
### MO Energy Table (frontier + key orbitals)

| MO | Occ | E (Ha) | E (eV) |
|----|-----|--------|--------|
| 46–48 | 2 | −0.592851 | −16.13 |
| 49–50 | 2 | −0.586763 | −15.97 |
| 51–53 (HOMO, t₂g) | 2 | −0.321482 | −8.75 |
| 54 (LUMO, e_g) | 0 | +0.075099 | +2.04 |
| 55–57 | 0 | +0.112000 | +3.05 |
| 58–60 | 0 | +0.151312 | +4.12 |
| 61–63 | 0 | +0.153426 | +4.17 |
| 64 | 0 | +0.231499 | +6.30 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:128` score=9: I have everything. Now let me generate the three reports one at a time. Let me start with **Report 1: Cr(CO)₆**. --- # Report 1: Chromium(0) Hexacarbonyl — Cr(CO)₆ **Method:** Hartree–Fock (RHF) / def2-SVP | **Gas phase** | **Charge 0, singlet (low-spin)** ## Final Cartesian Coordinates (Å) | Atom | x | y | z | |------|---|---|---| | Cr | 0.000000 | 0.000000 | 0.000000 | | C | 2.011966 | 0.000000 | ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...  `[O-]P(F)(O)=O` corresponds to singly-deprotonated fluorophosphoric acid, i.e. the monoanion **HPO₃F⁻** (P bonded to F, a terminal =O, one O⁻, and one O–H). The calculations were run at charge −1, singlet as specified. If you'd like, I can also produce the structure images in a different orientation/rendering, or export the full MO tables for all orbitals (beyond the frontier windows shown above).
- `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:127` score=9: I have everything. Now let me generate the three reports one at a time. Let me start with **Report 1: Cr(CO)₆**.  ---  # Report 1: Chromium(0) Hexacarbonyl — Cr(CO)₆  **Method:** Hartree–Fock (RHF) / def2-SVP | **Gas phase** | **Charge 0, singlet (low-spin)**  ## Final Cartesian Coordinates (Å)  | Atom | x | y | z | |------|---|---|---| | Cr | 0.000000 | 0.000000 | 0.000000 | | C | 2.011966 | 0.000 ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... `[O-]P(F)(O)=O` corresponds to singly-deprotonated fluorophosphoric acid, i.e. the monoanion **HPO₃F⁻** (P bonded to F, a terminal =O, one O⁻, and one O–H). The calculations were run at charge −1, singlet as specified.  If you'd like, I can also produce the structure images in a different orientation/rendering, or export the full MO tables for all orbitals (beyond the frontier windows shown above).

## Additional property-dense completed excerpts
- `session\499f6bbb-9529-4b2f-939c-944c39ff6180.jsonl:128` density=21: I have everything. Now let me generate the three reports one at a time. Let me start with **Report 1: Cr(CO)₆**. --- # Report 1: Chromium(0) Hexacarbonyl — Cr(CO)₆ **Method:** Hartree–Fock (RHF) / def2-SVP | **Gas phase** | **Charge 0, singlet (low-spin)** ## Final Cartesian Coordinates (Å) | Atom | x | y | z | |------|---|- ...MID