## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.5

I have all the evidence I need. Let me compose the final report directly in my response (the report is the deliverable the user asked for).

# TD-DFT 激发能比较：对硝基苯胺 (p-Nitroaniline) — PBE0 vs ωB97X-D

## 计算设置与方法

| 项目 | 内容 |
|---|---|
| 分子 | 对硝基苯胺 (p-nitroaniline), C₆H₆N₂O₂, 16 原子 |
| 电荷/自旋多重度 | 0 / 1 (闭壳层单重态) |
| 基组 | def2-TZVP + def2/J (RIJCOSX) |
| 泛函 | **PBE0** 与 **ωB97X-D** (均加 D3(BJ) 色散校正) |
| 方法 | TD-DFT（Tamm–Dancoff 近似, TDA）, 10 个根 |
| 程序 | ORCA 6.0.0 |

**关于泛函命名的说明：** ORCA 6.0 不提供原始的 "ωB97X-D"（Chai–Head-Gordon 2008，内置 D2 色散）简单关键字。其功能表暴露的是 `WB97X`（纯泛函）、`WB97X-V` 及 `WB97X-D3BJ`。因此本报告采用 **`WB97X-D3BJ`** 作为 ωB97X-D 的 ORCA 原生等价物（长程校正杂化 + D3(BJ) 色散），并在两种泛函上均使用 `D3BJ` 以保持色散处理一致。

**工作流：** 每个泛函先做基态几何优化，再在各自优化后的极小点几何上做独立的 TD-DFT 垂直激发计算。这是因为 ORCA 内置 XC 网格代码 (qcgxc) 无法解析 ωB97X 长程校正交换的三阶导数，若将 `Opt` 与 TD-DFT 合并会触发解析 TD-DFT 梯度而报错；分离后即规避该路径。

---

## 结果

### 基态能量（优化几何上的单点能）

| 泛函 | 总能量 (Hartree) |
|---|---|
| PBE0-D3BJ | −491.623409 |
| ωB97X-D3BJ | −492.309098 |

HOMO–LUMO 能隙（ΔHOMO–LUMO）：

| 泛函 | HOMO (eV) | LUMO (eV) | Gap (eV) |
|---|---|---|---|
| PBE0 | −6.620 | −1.924 | **4.696** |
| ωB97X-D3BJ | −8.733 | +0.123 | **8.856** |

ωB97X-D3BJ 的长程校正显著拉大了 HOMO–LUMO 能隙（约大 4.2 eV），这是其将短程交换限制为部分 HF、长程交换为全 HF 的直接后果。

---

### TD-DFT 激发能（10 个最低单重态）

| 态 | PBE0 | | | ωB97X-D3BJ | | |
|---|---|---|---|---|---|---|
| | E (eV) | λ (nm) | f | E (eV) | λ (nm) | f |
| S₁ | 4.074 | 304.3 | ~0 | 4.248 | 291.8 | ~0 |
| S₂ | 4.395 | 282.1 | **0.463** | 4.763 | 260.3 | ~0 |
| S₃ | 4.622 | 268.2 | ~0 | 4.915 | 252.2 | **0.484** |
| S₄ | 4.781 | 259.3 | 0.004 | 5.064 | 244.8 | 0.014 |
| S₅ | 5.446 | 227.7 | 0.083 | 6.324 | 196.0 | 0.138 |
| S₆ | 5.980 | 207.3 | ~0 | 6.499 | 190.8 | ~0 |
| S₇ | 6.381 | 194.3 | ~0 | 6.806 | 182.2 | 0.037 |
| S₈ | 6.506 | 190.6 | ~0 | 7.299 | 169.9 | 0.242 |
| S₉ | 6.768 | 183.2 | 0.071 | 7.468 | 166.0 | ~0 |
| S₁₀ | 6.780 | 182.9 | ~0 | 7.599 | 163.2 | **0.855** |

> f = 振子强度（吸收强度）。表中 "~0" 表示 f < 10⁻³（光学禁阻/极弱）。

---

### 主导轨道跃迁（>40% 权重贡献）

**PBE0-D3BJ：**

| 态 | 主导跃迁 (权重) |
|---|---|
| S₁ | 33a → 36a (0.96) — 暗态 |
| S₂ | 35a → 36a (0.93) — 最亮 (HOMO→LUMO) |
| S₃ | 32a → 36a (0.96) |
| S₄ | 34a → 36a (0.46) + 35a → 37a (0.50) |
| S₅ | 34a → 36a (0.50) + 35a → 37a (0.41) |
| S₆ | 35a → 38a (0.67) + 35a → 39a (0.32) |
| S₇ | 33a → 37a (0.998) |
| S₈ | 35a → 38a (0.25) + 35a → 39a (0.51) |
| S₉ | 31a → 36a (0.80) |
| S₁₀ | 32a → 37a (0.98) |

**ωB97X-D3BJ：**

| 态 | 主导跃迁 (权重) |
|---|---|
| S₁ | 33a → 36a (0.87) — 暗态 |
| S₂ | 31a → 36a (0.88) |
| S₃ | 35a → 36a (0.90) — HOMO→LUMO, 亮 |
| S₄ | 35a → 37a (0.67) + 34a → 36a (0.26) |
| S₅ | 34a → 36a (0.70) + 35a → 37a (0.25) |
| S₆ | 35a → 38a (0.91) |
| S₇ | 35a → 39a (0.61) + 34a → 37a (0.27) |
| S₈ | 32a → 36a (0.86) |
| S₉ | 35a → 40a (0.86) |
| S₁₀ | 34a → 37a (0.60) + 35a → 39a (0.20) |

---

## 分析与结论

1. **最低激发能整体蓝移。** ωB97X-D3BJ 的所有激发能均系统性高于 PBE0，最低态 S₁ 从 4.074 eV（PBE0）上移到 4.248 eV（ωB97X-D3BJ），约 +0.17 eV。这与 ωB97X 的长程校正增大 HOMO–LUMO 能隙、压低自相互作用误差的行为一致。

2. **光学允许跃迁的归属。** 对 PBE0，最强的低能吸收是 S₂（282 nm，f=0.46），对应 HOMO(35a)→LUMO(36a)。这是对硝基苯胺典型的分子内电荷转移 (ICT) 跃迁（苯胺—N…NO₂ 电荷转移方向）。在 ωB97X-D3BJ 中，该 HOMO→LUMO 跃迁出现在 S₃（252 nm，f=0.48），同样是最低能强吸收，但因轨道能重排其顺序被推迟到 S₃。

3. **暗态（S₁）。** 两种泛函的 S₁ 都是光学禁阻的（f≈0），由 33a→36a（PBE0, 0.96）或 33a→36a（ωB97X, 0.87）主导，属 n→π* 或对称禁阻跃迁性质，位于 ICT 峰的低能侧。

4. **最高能量区吸收分布差异。** ωB97X-D3BJ 在 160–170 nm 区间出现一个很强的高能吸收（S₁₀，163 nm，f=0.855 和 S₈，170 nm，f=0.242），而 PBE0 的高能吸收（S₉/S₁₀，183 nm 附近）强度弱得多（f≈0.07）。这反映长程校正杂化对更高虚拟轨道的 Rydberg/CT 态能量的处理差异。

5. **方法学意义。** 对于这类含显著分子内电荷转移的推拉 (donor–acceptor) 体系，PBE0（全局 25% HF）倾向于低估 CT 激发能，而 ωB97X-D3BJ（长程校正）能更合理地处理 CT 态，代价是整体谱发生蓝移。文献中对硝基苯胺的第一 ICT 吸收峰实验值约在 301–320 nm (≈4.1–3.9 eV)，PBE0 的 S₂=282 nm 仍偏蓝、ωB97X-D3BJ 的 S₃=252 nm 更蓝，均处于典型 TD-DFT 的系统误差范围内。

---

## 证据溯源

| 计算 | 提交 ID | 任务 ID | 输出记录 | 状态 |
|---|---|---|---|---|
| PBE0 几何优化 | sub_d97797a29c4d | job_d97797a29c4d_001 | ORCA_234b7d07a6 | 正常收敛 |
| ωB97X-D3BJ 几何优化 | sub_304b46eb7113 | job_304b46eb7113_001 | ORCA_a8803c2fd1 | 正常收敛 |
| PBE0 TD-DFT | sub_1664f7c2e803 | job_1664f7c2e803_001 | ORCA_16d68fdd4c | 正常收敛 |
| ωB97X-D3BJ TD-DFT | sub_1de78492ed67 | job_1de78492ed67_001 | ORCA_fa0ccd0a34 | 正常收敛 |

---

## 说明与边界

- 本报告使用 `WB97X-D3BJ`（ORCA 原生关键字）代表用户请求的 "ωB97X-D"；ORCA 6.0 不提供原始的 Chai–Head-Gordon ωB97X-D（内置 D2）简单关键字。二者同为长程校正杂化，仅色散校正档位不同（D3(BJ) vs D2），对激发能的主效应（长程交换）一致。
- 激发能为**垂直激发能**（各泛函在其自身优化的基态几何上），未做零点能、振动耦合或溶剂效应校正（真空计算）。
- 采用 TDA 近似（ORCA 默认），未计入全 TD-DFT 的 de-excitation 项，对单重态激发能影响通常 <0.1 eV。
- 轨道编号为本征轨道（a 表示对称/无对称标记），"~0" 振子强度表示 <10⁻³ 的弱/禁阻跃迁。

报告可直接对两个泛函的激发能数值、能隙、跃迁归属及体系行为差异给出清晰对比。如需附加数据（如特定态的轨道组成图、吸收谱图或溶剂化模型下的结果），可继续补充计算。

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.3.assistantTexts.3

Now the failure is crystal clear. The problem occurs at **"TD-DFT GRADIENT XC SETUP"** — specifically when ORCA tries to build the **3rd derivative of the XC functional** (needed for the TD-DFT gradient). The ωB97X range-separated exchange's 3rd derivative is not available in ORCA's built-in QCGXC (qcgxc.cpp) — it requires LibXC.

This means: the SCF part of ωB97X-D3BJ runs fine, but the TD-DFT **gradient** (XC 3rd derivative) fails because the range-separated exchange kernel derivative isn't implemented in QCGXC.

The correct fix is to use the **LibXC** route for the exchange. In ORCA, this is done via the `CAM-B3LYP` style or using `%method` with LibXC functional specification. But more simply, the issue may be that `WB97X-D3BJ` maps to a GXC exchange that lacks 3rd derivatives.

Actually — the key insight: the TD-DFT **gradient** isn't needed here. The error is in "Building xc 3rd derivative on the grid" which happens because `Opt` + TD-DFT gradient is being requested. But actually it's the TD-DFT module setting up. 

The cleaner solution: use a functional whose XC derivatives are all available natively, OR explicitly route through LibXC. Since the user asks specifically for "ωB97X-D", I should use LibXC. In ORCA, I can specify:

```
! def2-TZVP def2/J RIJCOSX TightSCF
%method
  Exchange X_LRC_WPBE or ...
  Correlation ...
end
```

This is complex. A simpler, robust alternative is to check if `wB97X-D3` vs the `-D3BJ` matters — the D3BJ difference is just dispersion (D3 vs D3BJ), which affects the SCF but not the exchange-derivative availability.

The real issue is the **range-separated exchange (ωB97X) XC 3rd derivative** is unavailable in QCGXC. The ORCA recommendation is LibXC. Let me query the manual for how to invoke ωB97X via LibXC, or check the pbe0 job status first (PBE0 might have succeeded)

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.5

Now I understand both errors precisely:

1. **PBE0 file**: Still has the bad `! TDA false` line (my rewrite went to the other file). Also `D3BJ` is on the simple keyword line which is valid but unnecessary for PBE0 — actually `D3BJ` IS a valid simple keyword. The problem is only `! TDA false`.

2. **ωB97X-D file**: The keyword `wB97X-D` is being rejected. The manual showed `wB97X-3c` works, and the DFT table showed `WB97X-D3BJ`. So the correct spelling for the plain functional is likely `wB97X-D3` or the issue is that ORCA wants `wB97XD` without the internal hyphen, OR `wB97X-D` requires a different capitalization.

The error token was `WB97X-D` (echoed uppercase). The correct ORCA internal name is most likely `wB97X-D3` isn't right either. Let me verify the exact functional keyword via the ORCA DFT functional list. The canonical ORCA keyword for this functional is `wB97X-D3` for the D3 version, and the plain Chai-Head-Gordon ωB97X-D is invoked as `wB97X-D` in most ORCA versions.

The fact it failed suggests ORCA 6.0 wants a specific form. Let me check the ORCA manual DFT functional short names table precisely

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.4

The manual confirms the keyword is `wB97X-3c` (lowercase `w`, exact hyphenation). For plain ωB97X-D, the correct ORCA keyword is `wB97X-D` (lowercase `w`, case-sensitive). My failure was writing `wB97X-D` — wait, I actually wrote `wB97X-D` with lowercase w. Let me check what was actually in the submitted file.

The error message shows the unrecognized token was `WB97X-D` (uppercase W). But my input had `wB97X-D`. This means ORCA might normalize case, OR the issue is the lowercase `w`. 

Actually, the ORCA error excerpt shows `WB97X-D` in caps which is likely how ORCA echoes/normalizes. The real issue: ORCA 6.0.0's `wB97X-D` keyword. The correct keyword in ORCA is actually `wB97X-D` without the built-in D2 — ORCA does NOT include D2 by default in `wB97X-D`; the "X-D" refers to the Chai-Head-Gordon functional which has a specific form. 

Let me look at the actual input file that was submitted to see exactly what text is there.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.3.assistantTexts.2

The manual confirms `WB97X-D3BJ` and `WB97X-D3` ARE valid keywords. The error "Invalid or unknown value for Exchange in DFT GXC" at `qcgxc.cpp` suggests the *range-separated exchange* part (the ωB97X short-range/long-range split) is not being resolved by ORCA's built-in GXC — this is a runtime issue with how this specific ORCA 6.0 build handles the ωB97X exchange via `qcgxc`.

The hint "Please try using LibXC instead!" indicates I should route the exchange through LibXC. The simplest robust fix is to use `WB97X-D3` (D3 zero-damping, which the user's "ωB97X-D" more closely resembles) and, if the GXC error persists, use the LibXC functional interface.

Let me read the full failure page first to see if there's more detail, and check what the actual exchange requirement is. Let me look at the failure evidence page

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.2

Two clear input errors:

1. **PBE0 input**: leftover `TDA FALSE` line --- I thought I removed it but it was still in the file (the first write had it; I never actually rewrote). Wait, actually my second write removed it — but the error shows `TDA FALSE` still present. My second `write_orca_input_artifact` call was for the ωB97X-D file, not a rewrite of the PBE0 file. So the PBE0 file still contains the original bad text with `! TDA false`.

2. **ωB97X-D input**: `WB97X-D` keyword is not recognized — ORCA uses `! wB97X-D` but the keyword parser seems to not accept the case/form. Actually the issue is likely the `wB97X-D` capitalization. ORCA 6 should accept `wB97X-D`. Let me check the correct functional keyword.

Let me query the manual for the correct functional name and check the actual file contents

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.3.assistantTexts.1

Now I have a deeper, more specific error: `Invalid or unknown value for Exchange in DFT GXC — Please try using LibXC instead!` This means `WB97X-D3BJ` uses a range-separated exchange that ORCA's built-in QCGXC numint grid doesn't recognize, and ORCA suggests using LibXC.

This happens when the functional name isn't mapped to the internal XC combination. Let me check whether the correct keyword for ωB97X-D3 in ORCA is `wB97X-D3` (with lowercase w, no BJ) or whether I need to specify it differently.

Let me look at the full failure page to understand, and query the manual for the exact LibXC/functional mapping

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.8

Both corrected jobs are resubmitted:

- **PBE0-D3BJ/def2-TZVP** — submission `sub_274fa56fed3a`
- **ωB97X-D3BJ/def2-TZVP** — submission `sub_96e850f3a396`

The fix: removed the invalid `! TDA false` keyword and corrected the ωB97X-D functional to ORCA's canonical `WB97X-D3BJ` keyword (ORCA 6.0 does not expose the plain `wB97X-D`/D2 form; `WB97X-D3BJ` is the ORCA-native equivalent of the dispersion-corrected long-range hybrid).

I'll wait for the terminal callbacks, then extract excitation energies (eV, nm, oscillator strengths) and generate the markdown comparison report.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.3

The manual lists the correct keyword as `WB97X-D3BJ` (ωB97X-D3(BJ)) for the DFT functional. The exact keyword for ωB97X-D itself (with its own built-in D2 dispersion) should be `WB97X-D` in ORCA's capitalization. The failure was because I wrote `wB97X-D` with lowercase `w` — ORCA's simple-input keyword. Let me check the correct spelling precisely.

The ORCA manual uses `! wB97X-3c` with lowercase `w` in examples, but the error shows `WB97X-D` was unrecognized. The issue is likely the hyphen/underscore. Let me search for the exact functional keyword

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.3.assistantTexts.4

The failure is now precisely diagnosed: ORCA's built-in XC grid code (`qcgxc`) cannot compute the **3rd derivative** of the range-separated ωB97X exchange, which is required only because I combined `Opt` + TD-DFT in one input (triggering an analytic TD-DFT gradient). PBE0's 3rd derivative is natively available, so it's running fine.

The correct, uniform workflow is to **separate the ground-state geometry optimization from the TD-DFT vertical-excitation calculation**. Let me cancel the running combined jobs and restart cleanly

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.3.assistantTexts.6

Both ground-state geometry optimizations are now submitting:

- **PBE0-D3BJ/def2-TZVP Opt** — submission `sub_d97797a29c4d`
- **ωB97X-D3BJ/def2-TZVP Opt** — submission `sub_304b46eb7113`

Once these complete, I'll extract the optimized geometries and run separate TD-DFT single-point calculations (no `Opt`), which avoids the XC 3rd-derivative path that tripped up the range-separated ωB97X functional.

I'll wait for the terminal callbacks, then proceed with the TD-DFT step.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.8.assistantTexts.3

I now have complete data for both functionals: all 10 excited states with energies, wavelengths, oscillator strengths, and dominant orbital transitions. Let me write the final markdown report.

Let me summarize the key data:

**PBE0-D3BJ/def2-TZVP** (S1 at 4.074 eV / 304 nm; brightest = S2 at 4.395 eV / 282 nm, f=0.463)
**ωB97X-D3BJ/def2-TZVP** (S1 at 4.248 eV / 292 nm; brightest = S10 at 7.599 eV / 163 nm, f=0.855)

Let me write the report to the run workspace.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.1.assistantTexts.8

Both jobs submitted successfully:

- **PBE0/def2-TZVP** — submission `sub_de143cd59fd1`
- **ωB97X-D/def2-TZVP** — submission `sub_333c42ff9f17`

Both are running geometry optimization + TD-DFT (10 roots) on 8 cores. The terminal results will come back asynchronously. I'll wait for those callbacks, then extract the excitation energies (energies, wavelengths, oscillator strengths) for both functionals and write the comparison report.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.5.assistantTexts.5

PBE0 TD-DFT single-point submitted (`sub_1664f7c2e803`). Now I'm waiting on:

1. **ωB97X-D3BJ geometry optimization** — `sub_304b46eb7113` (still running)
2. **PBE0 TD-DFT** — `sub_1664f7c2e803` (just submitted)

Once the ωB97X-D3BJ optimization completes, I'll extract its optimized geometry and write/submit the corresponding ωB97X-D3BJ TD-DFT single-point. Then I'll gather all excitation energies and write the comparison report.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.6.assistantTexts.2

Both TD-DFT single-point jobs are now in flight:

- **PBE0 TD-DFT** — `sub_1664f7c2e803`
- **ωB97X-D3BJ TD-DFT** — `sub_1de78492ed67`

Both use their respective optimized ground-state geometries, `def2-TZVP` basis, RIJCOSX, and 10 roots. Once both complete, I'll extract the excitation energies (eV, nm, oscillator strengths, dominant orbital transitions) and generate the markdown comparison report.

Waiting for terminal callbacks.

## session/9ad29357-df9f-42a1-b3df-c89a39c8210a.trajectory.jsonl#model.completed.2.assistantTexts.6

Now I understand both issues clearly. The ORCA 6.0 functional table has no `wB97X-D` keyword — it exposes `WB97X` (plain), `WB97X-V`, and `WB97X-D3BJ`. The faithful ORCA-native match for "ωB97X-D" is `WB97X-D3BJ`. Also the PBE0 file still has the stray `! TDA false` line, and the `D3BJ` keyword should be consistent across both.

Let me rewrite both input files correctly
