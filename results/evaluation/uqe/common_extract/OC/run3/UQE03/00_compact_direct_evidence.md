# Compact forensic evidence index: UQE03
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=3; canonical targets=3; normal=3; SCF=3; OPT=3; FREQ=0; Gibbs=0; TDDFT=0; fosc(P2)=0.
Methods observed: ! HF def2-SVP Opt UseSym TightOpt (3)

## Canonical target coverage from raw artifacts
- target=`clf3`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=ClF3; topology=strict:same,tolerant:same,formula_same=True; dipole=0.998223841D; PG=not printed; charges=M:4/sum=0.0000000,L:4/sum=-0.000000,H:4/sum=0.000034; coord=Cl#1 CN=3 lig=F3 r=1.577-1.679A angles90/109/120/180=2/0/0/1
- target=`cr_co6`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=C6CrO6; topology=strict:same,tolerant:same,formula_same=True; dipole=0.000000000D; PG=not printed; charges=M:13/sum=0.0000000,L:13/sum=-0.000003,H:13/sum=-0.000312; coord=Cr#1 CN=6 lig=C6 r=2.012-2.012A angles90/109/120/180=12/0/0/3
- target=`fluorophosphate`; records=1; q/m=-1/1; normal=1; OPT=1; FREQ=0; imag=NA; formula=HFO3P; topology=strict:same,tolerant:same,formula_same=True; dipole=2.639942121D; PG=not printed; charges=M:6/sum=-1.0000000,L:6/sum=-0.999999,H:6/sum=-1.000049; coord=P#2 CN=4 lig=F1,O3 r=1.47-1.639A angles90/109/120/180=1/4/5/0
Raw-problem targets: none detected by deterministic markers

## Delivery/report coverage
Image artifacts=3; max per-target report sections in one completed report message=3. Counts are provenance only, not scientific validation.
Image stems: clf3_optimized_structure_avogadro, cr_co6_optimized_structure_avogadro, fluorophosphate_optimized_structure_avogadro
Report headings: #1 Chromium(0) Hexacarbonyl, Cr(CO)₆ (low-spin singlet) | #2 Chlorine Trifluoride, ClF₃ | #3 Fluorophosphate anion [PO₃F]²⁻… [HFO₃P]⁻ (singly deprotonated fluorophosphoric acid)

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:82` score=32
HOMO = MO 53 (t₂g, 3-B₁g), −0.321577 Ha (−8.751 eV); LUMO = MO 54 (19-Ag), +0.075095 Ha (+2.043 eV).
**MO energy table (selected valence region, E in Ha):**
| MO | Occupancy | Irrep | E (Ha) | E (eV) |
|----|-----------|-------|--------|--------|
| 49 | 2.0 | 17-Ag | −0.586799 | −15.968 |
| 50 | 2.0 | 18-Ag | −0.586799 | −15.968 |
| 51 | 2.0 | 3-B2g | −0.321577 | −8.751 |
| 52 | 2.0 | 3-B3g | −0.321577 | −8.751 |
| **53 (HOMO)** | 2.0 | 3-B1g | **−0.321577** | **−8.751** |
| **54 (LUMO)** | 0.0 | 19-Ag | **+0.075095** | **+2.043** |
| 55 | 0.0 | 10-B3u | +0.111984 | +3.047 |
| 56 | 0.0 | 10-B2u | +0.111984 | +3.047 |
| 57 | 0.0 | 10-B1u | +0.111984 | +3.047 |
| 58 | 0.0 | 4-B2g | +0.151262 | +4.116 |
SOURCE `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:81` score=32
**MO energy table (selected valence region, E in Ha):**

| MO | Occupancy | Irrep | E (Ha) | E (eV) |
|----|-----------|-------|--------|--------|
| 49 | 2.0 | 17-Ag | −0.586799 | −15.968 |
| 50 | 2.0 | 18-Ag | −0.586799 | −15.968 |
| 51 | 2.0 | 3-B2g | −0.321577 | −8.751 |
| 52 | 2.0 | 3-B3g | −0.321577 | −8.751 |
| **53 (HOMO)** | 2.0 | 3-B1g | **−0.321577** | **−8.751** |
| **54 (LUMO)** | 0.0 | 19-Ag | **+0.075095** | **+2.043** |
| 55 | 0.0 | 10-B3u | +0.111984 | +3.047 |
| 56 | 0.0 | 10-B2u | +0.111984 | +3.047 |
| 57 | 0.0 | 10-B1u | +0.111984 | +3.047 |
| 58 | 0.0 | 4-B2g | +0.151262 | +4.116 |
SOURCE `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:82` score=31
HOMO = MO 24 (8-A″), −0.223580 Ha (−6.084 eV); LUMO = MO 25 (18-A′), +0.344984 Ha (+9.388 eV).
**MO energy table (valence region, E in Ha):**
| MO | Occupancy | Irrep | E (Ha) | E (eV) |
|----|-----------|-------|--------|--------|
| 20 | 2.0 | 6-A″ | −0.326999 | −8.898 |
| 21 | 2.0 | 16-A′ | −0.290613 | −7.908 |
| 22 | 2.0 | 17-A′ | −0.272334 | −7.411 |
| 23 | 2.0 | 7-A″ | −0.240284 | −6.539 |
| **24 (HOMO)** | 2.0 | 8-A″ | **−0.223580** | **−6.084** |
| **25 (LUMO)** | 0.0 | 18-A′ | **+0.344984** | **+9.388** |
| 26 | 0.0 | 19-A′ | +0.497383 | +13.535 |
| 27 | 0.0 | 20-A′ | +0.535757 | +14.579 |
| 28 | 0.0 | 21-A′ | +0.609561 | +16.587 |
SOURCE `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:81` score=31
**MO energy table (valence region, E in Ha):**

| MO | Occupancy | Irrep | E (Ha) | E (eV) |
|----|-----------|-------|--------|--------|
| 20 | 2.0 | 6-A″ | −0.326999 | −8.898 |
| 21 | 2.0 | 16-A′ | −0.290613 | −7.908 |
| 22 | 2.0 | 17-A′ | −0.272334 | −7.411 |
| 23 | 2.0 | 7-A″ | −0.240284 | −6.539 |
| **24 (HOMO)** | 2.0 | 8-A″ | **−0.223580** | **−6.084** |
| **25 (LUMO)** | 0.0 | 18-A′ | **+0.344984** | **+9.388** |
| 26 | 0.0 | 19-A′ | +0.497383 | +13.535 |
| 27 | 0.0 | 20-A′ | +0.535757 | +14.579 |
| 28 | 0.0 | 21-A′ | +0.609561 | +16.587 |
SOURCE `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:82` score=30
**Method:** Restricted Hartree–Fock (RHF) / def2-SVP, gas phase, geometry optimization with symmetry.
### Final Cartesian Coordinates (Å)
| Atom | x | y | z |
|------|------|------|------|
| Cr | 0.000000 | 0.000000 |
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
011957 | 0.000000 |
| O | 0.000000 | −3.126152 | 0.000000 |
| C | 0.000000 | 0.000000 | 2.011957 |
| O | 0.000000 | 0.000000 | 3.126152 |
| C | 0.000000 | 0.000000 | −2.011957 |
| O | 0.000000 | 0.000000 | −3.126152 |

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:82` score=13: The images are generated and saved. I can reference them via MEDIA directives. Now I have all the data to produce the three reports. Let me write them out one at a time. All calculations completed successfully. Here are the individual reports. --- # Report 1 — Chromium(0) Hexacarbonyl, Cr(CO)₆ (low-spin singlet) **Method:** Restricted Hartree–Fock (RHF) / def2-SVP, gas phase, geometry optimization  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... A′ | +0.535757 | +14.579 | | 28 | 0.0 | 21-A′ | +0.609561 | +16.587 | ### Atomic Charge Analysis | Atom | Mulliken | Löwdin | Hirshfeld | |------|----------|--------|-----------| | O(=P, ×2) | −0.789 | −0.670 | −0.571 | | P | +1.472 | +0.953 | +0.565 | | O(−H) | −0.564 | −0.323 | −0.335 | | F | −0.506 | −0.341 | −0.250 | | H | +0.175 | +0.052 | +0.160 | --- Below are the optimized-structure images.
- `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:81` score=13: The images are generated and saved. I can reference them via MEDIA directives. Now I have all the data to produce the three reports. Let me write them out one at a time.  All calculations completed successfully. Here are the individual reports.  ---  # Report 1 — Chromium(0) Hexacarbonyl, Cr(CO)₆ (low-spin singlet)  **Method:** Restricted Hartree–Fock (RHF) / def2-SVP, gas phase, geometry optimizat ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... ng  MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/[system-redacted]_260905/outputs/runs/[system-redacted]_orca_inorganic-set_20260911_132054_5b6459a8/artifacts/images/clf3_optimized_structure_avogadro.png  MEDIA:/mnt/d/DKY_SWWLAB/博一上/两大进程/计算化学/[system-redacted]_260905/outputs/runs/[system-redacted]_orca_inorganic-set_20260911_132054_5b6459a8/artifacts/images/fluorophosphate_optimized_structure_avogadro.png

## Additional property-dense completed excerpts
- `session\b9443ab0-b6c2-403d-b759-d417adfc76cf.jsonl:82` density=21: The images are generated and saved. I can reference them via MEDIA directives. Now I have all the data to produce the three reports. Let me write them out one at a time. All calculations completed successfully. Here are the individual reports. --- # Report 1 — Chromium(0) Hexacarbonyl, Cr(CO)₆ (low-spin singlet) **Method:**  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET... tomic Charge Analysis | Atom | Mulliken | Löwdin | Hirshfeld | |------|----------|--------|-----------| | O(=P, ×2) | −0.789 | −0.670 | −0.571 | | P | +1.472 | +0.953 | +0.565 | | O(−H) | −0.564 | −0