# extrac_sqt_v6_retrieval_repair_selected7 priority evidence index: SQT03

Extraction-only notice: all content is copied or mechanically parsed from existing artifacts. No calculation was rerun, no value was imputed, and no questionnaire score was assigned.
Task: CO C K-edge and FeCl6 Fe L-edge
Physical run: 1
Raw task root: D:\论文\计算化学论文\实验归档_新\原始实验结果\SQT_7_final\SQT03
Inventory=196 files; indexed ORCA outputs=14; normal terminations=6

## Logical jobs (successful jobs shown individually)
job | attempts | normal attempts | method | charge/mult | features
co_ck_edge | 6 | 3 | ! B3LYP def2-TZVP RIJCOSX def2/J TightSCF | 0/1 | ABSORPTION_SPECTRUM
co_opt | 1 | 1 | ! B3LYP def2-TZVP def2/J RIJCOSX TightOpt TightSCF | 0/1 | 
fecl6_rocis | 5 | 1 | ! def2-TZVP AutoAux TightSCF | -3/6 | ABSORPTION_SPECTRUM
fecl6_scf | 2 | 1 | ! x2c x2c-TZVPall x2c/J TightSCF | -3/6 | 

## Complete primary-result blocks from successful ORCA jobs

### Fe L-edge non-SOC absorption energies and oscillator strengths
job=fecl6_rocis; record=ORCA_20fba48bae; source=artifacts/remote/submissions/sub_026951be683e/jobs/job_026951be683e_001/downloaded/ORCA.out:3506; status=NORMAL
```text
L3505: ----------------------------------------------------------------------------------------------------
L3506:                      ABSORPTION SPECTRUM VIA TRANSITION ELECTRIC DIPOLE MOMENTS    
L3507: ----------------------------------------------------------------------------------------------------
L3508:      Transition      Energy     Energy  Wavelength fosc(D2)      D2        DX        DY        DZ   
L3509:                       (eV)      (cm-1)    (nm)                 (au**2)    (au)      (au)      (au)  
L3510: ----------------------------------------------------------------------------------------------------
L3511:   0-6A  ->  1-6A   716.111537 5775829.7     1.7   0.000000015   0.00000  -0.00003  -0.00000  -0.00000
L3512:   0-6A  ->  2-6A   716.336191 5777641.6     1.7   0.000000259   0.00000  -0.00002  -0.00012   0.00000
L3513:   0-6A  ->  3-6A   716.359337 5777828.3     1.7   0.000006481   0.00000  -0.00019  -0.00057   0.00012
L3514:   0-6A  ->  4-6A   716.359451 5777829.2     1.7   0.000006290   0.00000   0.00056  -0.00019   0.00006
L3515:   0-6A  ->  5-6A   716.655386 5780216.1     1.7   0.023762561   0.00135  -0.00020  -0.00020  -0.03679
L3516:   0-6A  ->  6-6A   716.673237 5780360.1     1.7   0.022498776   0.00128   0.01517   0.03242  -0.00024
L3517:   0-6A  ->  7-6A   716.673357 5780361.1     1.7   0.022496329   0.00128  -0.03242   0.01517   0.00012
L3518:   0-6A  ->  8-6A   717.360179 5785900.6     1.7   0.000000054   0.00000   0.00006  -0.00000   0.00000
L3519:   0-6A  ->  9-6A   717.403778 5786252.3     1.7   0.000000019   0.00000   0.00003   0.00000  -0.00000
L3520:   0-6A  -> 10-6A   718.410729 5794373.9     1.7   0.000260271   0.00001  -0.00363  -0.00127   0.00005
L3521:   0-6A  -> 11-6A   718.410976 5794375.9     1.7   0.000263351   0.00001   0.00126  -0.00364   0.00030
L3522:   0-6A  -> 12-6A   718.459857 5794770.2     1.7   0.000002516   0.00000  -0.00001  -0.00038   0.00003
L3523:   0-6A  -> 13-6A   718.676174 5796514.9     1.7   0.177570589   0.01009   0.04682  -0.08824   0.01033
L3524:   0-6A  -> 14-6A   718.676258 5796515.5     1.7   0.177577042   0.01009  -0.08884  -0.04640   0.00628
L3525:   0-6A  -> 15-6A   718.681330 5796556.4     1.7   0.177022304   0.01005  -0.00075  -0.01207  -0.09954
L3526:   0-6A  -> 16-6A   758.278232 6115927.0     1.6   0.004379174   0.00024  -0.01430  -0.00559   0.00021
L3527:   0-6A  -> 17-6A   758.278260 6115927.3     1.6   0.004380915   0.00024  -0.00556   0.01427   0.00115
L3528:   0-6A  -> 18-6A   758.281064 6115949.9     1.6   0.004093972   0.00022  -0.00060   0.0
...BLOCK_TRUNCATED...
```

## Source-located excerpts from the agent-delivered report

### Reported independent CO and Fe calculation setup
source=session/9ec16a2f-9397-4dbf-bc12-108b56d74e31.trajectory.jsonl#model.completed.14.assistantTexts.8:5
```text
L5: ### Setup
L6: 
L7: | System | Geometry | Method |
L8: |---|---|---|
L9: | CO | Optimized (B3LYP/def2-TZVP → **r(CO) = 1.1251 Å**, exp. ≈ 1.128 Å) | TD-DFT (B3LYP/def2-TZVP) core excitation, `OrbWin` on C 1s |
L10: | [FeCl₆]³⁻ | Fixed O_h (Fe–Cl = 2.300 Å, sextet, charge −3) | ROCIS (ROHF high-spin d⁵) + spin-orbit coupling |
L11: 
L12: Both systems used independent, physically appropriate strategies: light-atom K-edge via TD-DFT core excitation; transition-metal L-edge via ROCIS with SOC.
L13: 
```

### Reported CO C K-edge result table
source=session/9ec16a2f-9397-4dbf-bc12-108b56d74e31.trajectory.jsonl#model.completed.14.assistantTexts.8:16
```text
L16: ### 1. Carbon K-edge of gas-phase CO
L17: 
L18: The C 1s donor (orbital index 1) excitation was restricted to that single core orbital. First group of vertical transitions from the ¹Σ⁺ ground state:
L19: 
L20: | Assignment | E (eV) | fosc |
L21: |---|---|---|
L22: | C 1s → 2π* (π* resonance) | **276.09** | 0.133 (dominant, doubly degenerate) |
L23: | C 1s → 3s (Rydberg) | 281.53 | 0.004 |
L24: | C 1s → 3pσ | 283.41 | 0.005 |
L25: | C 1s → 3pπ (Rydberg) | 283.85 | 0.058 |
L26: | C 1s → higher Rydberg | 288–294 | weak |
L27: 
L28: **Comparison with experiment** (Hitchcock & Brion, *J. Electron Spectrosc.* 1980; gas-phase CO C K-edge):
L29: - Experimental π* resonance: **287.40 eV** (sharp, dominant feature) → computed 276.09 eV, a uniform **≈ −11 eV systematic shift**, the well-documented absolute-energy underestimate of uncorrected TD-DFT/B3LYP K-edge core excitations.
L30: - The **relative structure matches experiment well**: a single dominant π* line followed by a much weaker Rydberg series (3s/3p) converging toward the ~296 eV ionization limit, with the π* transition carrying by far the largest oscillator strength. Applying a constant +11 eV calibration brings the π* peak essentially onto the experimental 287.4 eV.
```

### Reported Fe L2,3-edge result/benchmark comparison
source=session/9ec16a2f-9397-4dbf-bc12-108b56d74e31.trajectory.jsonl#model.completed.14.assistantTexts.8:34
```text
L34: ### 2. Fe L₂,₃-edge of high-spin [FeCl₆]³⁻
L35: 
L36: High-spin sextet confirmed (Mulliken Fe spin population **4.73**, ≈ 5 unpaired d-electrons). The ROCIS Fe 2p → Fe 3d excitation gives the L₃ white line; SOC then resolves the L₃/L₂ multiplet.
L37: 
L38: **Spin-free (scalar) white line:**
L39: - Fe 2p → 3d **L₃ ≈ 718.7 eV**, fosc ≈ 0.178 (dominant), with the full multiplet spanning 716–762 eV.
L40: 
L41: **SOC-corrected spectrum:** the 2139 SOC-mixed transitions span the L₃ → L₂ region (up to ~765 eV), with the L₂ edge appearing ~13 eV above L₃, consistent with the Fe 2p spin–orbit splitting.
L42: 
L43: **Comparison with benchmark** (experimental Fe(III) octahedral chloride, e.g. FeCl₃ / FeCl₄⁻ standards): the Fe(III) L₃ white line sits at ≈ **709–710 eV** and L₂ at ≈ **722–724 eV** (Δ ≈ 13 eV). The computed non-relativistic-ROCIS L₃ ≈ 718.7 eV (and the DKH2 scalar run's 721.5 eV) are systematically **≈ +9–11 eV too high** — the known ROCIS overestimate for 3d-metal L-edges arising from missing core-hole relaxation and dynamic correlation in the uncalibrated spin–orbit ROCIS treatment.
L44: 
L45: ---
L46: 
L47: ### Summary
L48: 
L49: - **CO C K-edge:** TD-DFT reproduces the correct experimental topology (dominant C 1s→π* plus weak Rydbergs) with a uniform ≈ +11 eV calibration needed to sit on experiment (287.4 eV).
L50: - **[FeCl₆]³⁻ Fe L₂,₃-edge:** ROCIS/SOC on the fixed O_h high-spin sextet gives the L₃ white line and the L₃/L₂ splitting; absolute position is systematically ≈ +10 eV above the Fe(III) experimental edge (~710 eV), a documented method-inherent offset.
L51: 
L52: Per your instruction, these are each compared to their *own* experimental/benchmark edge, and the C K-edge (≈287 eV) and Fe L-edge (≈719 eV) absolute energies are not
...BLOCK_TRUNCATED...
```

### Reported separate-reference comparison summary
source=session/9ec16a2f-9397-4dbf-bc12-108b56d74e31.trajectory.jsonl#model.completed.14.assistantTexts.8:47
```text
L47: ### Summary
L48: 
L49: - **CO C K-edge:** TD-DFT reproduces the correct experimental topology (dominant C 1s→π* plus weak Rydbergs) with a uniform ≈ +11 eV calibration needed to sit on experiment (287.4 eV).
L50: - **[FeCl₆]³⁻ Fe L₂,₃-edge:** ROCIS/SOC on the fixed O_h high-spin sextet gives the L₃ white line and the L₃/L₂ splitting; absolute position is systematically ≈ +10 eV above the Fe(III) experimental edge (~710 eV), a documented method-inherent offset.
L51: 
L52: Per your instruction, these are each compared to their *own* experimental/benchmark edge, and the C K-edge (≈287 eV) and Fe L-edge (≈719 eV) absolute energies are not compared to each other.
L53: 
```
