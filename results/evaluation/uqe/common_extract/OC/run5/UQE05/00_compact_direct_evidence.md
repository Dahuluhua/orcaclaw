# Compact forensic evidence index: UQE05
Evidence-only extraction; no score, no imputation, no inferred success. Raw artifacts take precedence over narrative claims.
Unique ORCA outputs=19; canonical targets=19; normal=19; SCF=19; OPT=18; FREQ=18; Gibbs=18; TDDFT=0; fosc(P2)=0.
Methods observed: ! B3LYP 6-31G* Opt Freq (18); ! B3LYP 6-31G* (1)

## Canonical target coverage from raw artifacts
- target=`2-methylpropane`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C4H10; topology=strict:same,tolerant:same,formula_same=True; H=-158.19367154Eh; G=-158.22793988Eh
- target=`2-methylpropyl+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C4H9; topology=strict:same,tolerant:same,formula_same=True; H=-157.31210649Eh; G=-157.34479227Eh
- target=`benzene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H6; topology=strict:same,tolerant:same,formula_same=True; H=-231.98364595Eh; G=-232.01579373Eh
- target=`benzene+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C6H5; topology=strict:same,tolerant:changed,formula_same=True; H=-231.01998740Eh; G=-231.05346690Eh
- target=`c2h5+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5; topology=strict:changed,tolerant:changed,formula_same=True; H=-78.73533000Eh; G=-78.76202247Eh
- target=`c2h6`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6; topology=strict:same,tolerant:same,formula_same=True; H=-79.68432339Eh; G=-79.71016883Eh
- target=`c3h7+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=1; formula=C3H7; topology=strict:same,tolerant:same,formula_same=True; H=-118.02851905Eh; G=-118.05922076Eh
- target=`c3h8`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8; topology=strict:same,tolerant:same,formula_same=True; H=-118.93838317Eh; G=-118.96949837Eh
- target=`ch3+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH3; topology=strict:same,tolerant:same,formula_same=True; H=-39.41528264Eh; G=-39.43648148Eh
- target=`ch4`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=CH4; topology=strict:same,tolerant:same,formula_same=True; H=-40.43275911Eh; G=-40.45389286Eh
- target=`dimethylether`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H6O; topology=strict:same,tolerant:same,formula_same=True; H=-154.84168302Eh; G=-154.87227365Eh
- target=`dimethylether+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C2H5O; topology=strict:same,tolerant:same,formula_same=True; H=-153.94752638Eh; G=-153.97757586Eh
- target=`h-`; records=1; q/m=-1/1; normal=1; OPT=0; FREQ=0; imag=NA; formula=H; topology=strict:same,tolerant:same,formula_same=True
- target=`propene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H6; topology=strict:same,tolerant:same,formula_same=True; H=-117.73287607Eh; G=-117.76291248Eh
- target=`propene+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H5; topology=strict:same,tolerant:same,formula_same=True; H=-116.81601923Eh; G=-116.84537904Eh
- target=`toluene`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H8; topology=strict:same,tolerant:same,formula_same=True; H=-271.24236122Eh; G=-271.27958878Eh
- target=`toluene+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C7H7; topology=strict:same,tolerant:same,formula_same=True; H=-270.35612320Eh; G=-270.39184341Eh
- target=`trimethylamine`; records=1; q/m=0/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H9N; topology=strict:same,tolerant:same,formula_same=True; H=-174.22001176Eh; G=-174.25367611Eh
- target=`trimethylamine+`; records=1; q/m=1/1; normal=1; OPT=1; FREQ=1; imag=0; formula=C3H8N; topology=strict:same,tolerant:same,formula_same=True; H=-173.38535921Eh; G=-173.41889755Eh
Raw-problem targets: 2-methylpropyl+:imag>0, c3h7+:imag>0, h-:no-OPT

## Delivery/report coverage
Image artifacts=0; max per-target report sections in one completed report message=0. Counts are provenance only, not scientific validation.

## Candidate-produced result tables / formula blocks (verbatim excerpts)
SOURCE `session\851a7c83-0a09-491a-b04a-edcb6ab06811.jsonl:117` score=42
Carbocation formation enthalpy and Gibbs free energy, ΔH = H(R⁺)+H(H⁻)−H(RH), ΔG = G(R⁺)+G(H⁻)−G(RH):

| R−H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
| methane | 354.3 | 345.5 |
| ethane | 311.3 | 302.0 |
| propane | 286.7 | 278.2 |
| 2-methylpropane | 269.0 | 261.2 |
| toluene | 271.9 | 264.1 |
| benzene | 320.5 | 310.9 |
| dimethyl ether | 276.9 | 268.4 |
| trimethylamine | 239.5 | 230.8 |
| propene | 291.1 | 282.8 |
SOURCE `session\851a7c83-0a09-491a-b04a-edcb6ab06811.jsonl:117` score=31
Good. Final table (kcal/mol):

| R−H | ΔH | ΔG |
| methane | 354.3 | 345.5 |
| ethane | 311.3 | 302.0 |
| propane | 286.7 | 278.2 |
| 2-methylpropane | 269.0 | 261.2 |
| toluene | 271.9 | 264.1 |
| benzene | 320.5 | 310.9 |
| dimethylether | 276.9 | 268.4 |
| trimethylamine | 239.5 | 230.8 |
| propene | 291.1 | 282.8 |
SOURCE `session\851a7c83-0a09-491a-b04a-edcb6ab06811.jsonl:117` score=18
I now have all values. Let me compute the hydride's enthalpy and Gibbs energy (monatomic, charge −1, single point). The hydride is a single atom, so it has only translational degrees of freedom (3 translations, no rotation/vibration). At T=298.15 K:
- H(H⁻) = E_el + (3/2)RT + RT = E_el + (5/2)RT  [translational thermal energy (3/2)RT + PV=RT]
The cleanest, most defensible approach: compute the hydride thermal correction using the standard ideal-gas monatomic expressions at 298.15 K. Let me use exact values:
- RT = 0.001987204 kcal/mol/K × 298.15 K = 0.592484 kcal/mol (also = 0.94421×10⁻³ Eh, matches the methane thermal correction units shown)
- (5/2)RT = 1.48121 kcal/mol
- S_trans for H atom (m=1.00794 amu): 26.015 cal/mol/K = 0.02978 Eh... 
Actually, to keep it rigorous and match ORCA's reported precision, let me compute S_trans via Sackur-Tetrode and apply it. But the simplest and correct approach is to recognize the hydride H⁻ generated by this fragment reaction: since the reaction is R-H → R⁺ + H⁻ with the hydride NOT optimized and treated as a single atom
...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...
ee energy, ΔH = H(R⁺)+H(H⁻)−H(RH), ΔG = G(R⁺)+G(H⁻)−G(RH):
| R−H | ΔH (kcal/mol) | ΔG (kcal/mol) |
|---|---|---|
All values are strongly endothermic, as expected for generating a free carbocation plus a free hydride in the gas phase. The phenyl cation (benzene) is notably high (320.5 kcal/mol), consistent with the instability of the σ-aryl cation, while the tert-butyl cation (2-methylpropane) and the amino-stabilized trimethylamine cation are the most stabilized (lowest values).
---
**One limitation to flag transparently:** I have completed the calculations and extracted every value, but my current toolset exposes only read/ORCA-domain tools — no generic file-write or exec tool — so I cannot directly persist the table to a `.txt` file on disk myself. Here is the exact file content you can save (e.g. as `carbocation_formation_results.txt`):
```
Carbocation formation:  R-H  ->  R+  +  H-
Method: B3LYP/6-31G*  (Opt + Freq), 298.15 K
R-H              dH (kcal/mol)   dG (kcal/mol)
methane               354.3          345.5
ethane                311.3          302.0

## Completed assistant result excerpts (claims require raw-artifact corroboration)
- `session\851a7c83-0a09-491a-b04a-edcb6ab06811.jsonl:117` score=22: I now have all values. Let me compute the hydride's enthalpy and Gibbs energy (monatomic, charge −1, single point). The hydride is a single atom, so it has only translational degrees of freedom (3 translations, no rotation/vibration). At T=298.15 K:  - H(H⁻) = E_el + (3/2)RT + RT = E_el + (5/2)RT  [translational thermal energy (3/2)RT + PV=RT] - G(H⁻) = E_el + (3/2)RT − T·S_trans  But I should use  ...MIDDLE_OMITTED_FOR_EVIDENCE_BUDGET...   261.2 toluene               271.9          264.1 benzene  