# 🐝 Project HiveMind (`v3.6.0`) — Public Portal, `JEPA-X v2.0.0` Swarm & Citizen AI Supercomputer

<div align="center">

<img src="assets/img/hivemind-hero-banner.svg" alt="Project HiveMind — Decentralized Citizen AI Supercomputer & JEPA-X v2 Swarm" width="100%"/>

<br/>

[![Public Portal Live](https://img.shields.io/badge/HiveMind%40home_Portal-v3.6.0_Live_on_GitHub_Pages-fbbf24?style=for-the-badge&logo=github)](https://xaviercallens.github.io/HiveMindatHome.github.io/)
[![Core Engine](https://img.shields.io/badge/Core_Engine-xaviercallens%2FHiveMind_v3.6.0-00eefc?style=for-the-badge&logo=github)](https://github.com/xaviercallens/HiveMind)
[![Hugging Face Models](https://img.shields.io/badge/Hugging_Face-17_JEPA--X_Repos_(1%2C045%2B_Pulls)-ffd21e?style=for-the-badge&logo=huggingface)](https://huggingface.co/callensxavier)
[![Zenodo JEPA-X v2.0.0](https://img.shields.io/badge/Zenodo_JEPA--X_v2.0.0-10.5281%2Fzenodo.24868986-c084fc?style=for-the-badge)](https://doi.org/10.5281/zenodo.24868986)
[![Lean 4 Verified](https://img.shields.io/badge/Lean_4-244_Declarations_(0_sorry)-34d399?style=for-the-badge)](https://github.com/xaviercallens/HiveMind/tree/main/lean4)
[![Zero-Fiat Charter](https://img.shields.io/badge/Non--Monetary_Charter-0.00_EUR_%2F_0.00_USD-10b981?style=for-the-badge)](https://github.com/xaviercallens/HiveMind/blob/main/LEGAL_DISCLAIMER_AND_COMPUTE_RECIPROCITY.md)

</div>

> **Strictly Non-Monetary Compute-Reciprocity Charter (`0.00 EUR / 0.00 USD`):** Project HiveMind is a 100% voluntary, open-source scientific initiative. There is no fiat payment, cryptocurrency, or wage involved now or ever. `HMT` / `PTS` units are symbolic SETI@home-style compute-reciprocity credits with zero cash value.
>
> **Privacy & Proof-of-Concept (PoC) Boundary:**
> - **Local Ollama (`ollama run hf.co/callensxavier/...`):** 100% private on-device execution — zero data leaves your computer.
> - **Public Community Gateway (`hivemind-openrouter`):** Proof of concept — volunteer nodes see prompts they serve. Send only **public, non-sensitive data** (no secrets, credentials, personal, or corporate data).

---

> **Phase 1 Christmas Scientific Campaign (`Dec 15, 2026 – Jan 5, 2027`):** Help power a pre-registered 4-arm × 3-seed compute-matched `JEPA-X` factorial across **10–100 consumer 8 GB GPUs** under `--gamer-whisper` (`<= 6,656 MiB` VRAM, `<= 70 °C`, `< 1.5 s` game yield, outbound HTTPS only). Setup & coordination: [`join.html`](https://xaviercallens.github.io/HiveMindatHome.github.io/join.html#christmas-campaign) · [GitHub Discussions](https://github.com/xaviercallens/HiveMind/discussions).

## Contents

- [Try JEPA-X v2 locally in 10 seconds (Ollama)](#-try-jepa-x-v2-locally-in-10-seconds-100-private)
- [Join the Hive in under 60 seconds — 4 roles](#-join-the-hive-in-under-60-seconds--pick-your-role)
- [What's new in HiveMind v3.6.0 & Dec 14, 2026 Audit](#-whats-new-in-hivemind-v360--honest-audit-2026-12-14)
- [Open robotics, CHALLENGE-X1..X4 & Zenodo archives](#-open-robotics-challenge-x1x4--zenodo-archives)
- [Unified multi-repository ecosystem](#-unified-multi-repository-ecosystem)
- [Public portal & repository structure](#-public-portal--repository-structure)
- [Maintainers: GitHub Pages domain & CI](#-maintainers-github-pages-domain--ci)
- [License & charter](#-license--non-monetary-charter)

---

## ⚡ Try JEPA-X v2 Locally in 10 Seconds (100% Private)

Pull quantized GGUF models directly from the live Hugging Face OCI registries with [Ollama](https://ollama.com/) — no API key, no cloud upload:

```bash
# 1. 6-Way Fused JEPA-X v2 Swarm (7.6B Q4_K_M, 4,466 MiB — 99.21% r=64 SVD energy in ker(V_0))
ollama run hf.co/callensxavier/jepa-x-swarm-v2-gguf

# 2. JEPA-LeanLM v3 Prover (7.6B Q4_K_M — 3.00x Base MiniF2F-Test Pass@8 on Mathlib4 v4.34.1)
ollama run hf.co/callensxavier/jepa-leanlm-v3-7b-gguf

# 3. JEPA-LeanLM Edge v3 (1.54B Q8_0, 1,570 MiB — fast CPU / edge Lean 4 prover)
ollama run hf.co/callensxavier/jepa-leanlm-v3-1.5b-gguf
```

All **17 public JEPA-X repositories** (`10` model repos + `7` benchmark datasets, `1,045+` GGUF pulls) are hosted at **[`huggingface.co/callensxavier`](https://huggingface.co/callensxavier)**.

---

## 🚀 Join the Hive in Under 60 Seconds — Pick Your Role

Inspectable scripts synced directly from `xaviercallens/HiveMind` `v3.6.0` (`71f4ef7`) live in [`installers/`](installers/) and [`boinc/`](boinc/). Always read a script before running it; use personal home hardware only.

| Role | You are… | Quickstart (`< 60s`) | Safety & Reciprocity |
| :--- | :--- | :--- | :--- |
| **Consumer / Local AI** | Using JEPA-X locally or via IDE (no GPU needed) | `ollama run hf.co/callensxavier/jepa-x-swarm-v2-gguf` or `python3 installers/hivemind_quickstart.py --handle YOU` (or Gateway [`/signup`](https://hivemind-openrouter-1003063861791.us-central1.run.app/signup)) | Local Ollama = 100% private; Gateway = PoC (public data only) |
| **Producer** | Sharing an idle GPU for inference | Put Ollama/vLLM behind [`installers/hivemind_producer_shield.py`](installers/hivemind_producer_shield.py), then run [`installers/hivemind_producer_agent.py`](installers/hivemind_producer_agent.py) | Outbound HTTPS only; `< 1.5 s` game yield; earns HMT points |
| **Prosumer** | Producing idle, consuming bigger models | Register with `--role prosumer` via `scripts/hivemind_connect.py` in `xaviercallens/HiveMind` | Share an 8 GB card AFK, query larger specialist bees |
| **Trainer / Scientist** | Co-training adapters overnight (`--gamer-whisper`) | **Windows 11:** [`installers/join_hivemind.ps1`](installers/join_hivemind.ps1) `-Mode GamerWhisper`<br/>**Linux/macOS:** [`installers/join_hivemind_campaign.sh`](installers/join_hivemind_campaign.sh) `--gamer-whisper`<br/>**BOINC:** [`boinc/`](boinc/) | `<= 6,656 MiB` VRAM, `<= 70 °C`, `< 1.5 s` game preemption, 1-command `--uninstall` |

---

## 🧪 What's New in HiveMind `v3.6.0` & Honest Audit (`2026-12-14`)

Synced from **`xaviercallens/HiveMind` `v3.6.0` + PR `#1158`** (`71f4ef7`, 2026-12-14 — `1,158+` merged PRs across 36 Seasons). In line with our radical scientific honesty policy, the table below publishes **both verified wins and our Dec 13–14, 2026 measurement audit corrections**:

| Specialist | Deterministic Oracle | Honest Current Figure (`2026-12-14`, PR `#1158`) | Status |
| :--- | :--- | :--- | :---: |
| **`JEPA-X Swarm v2`** | $P_0$ norm + 6 domain verifiers | `99.21%` r=64 SVD energy (`99.96%` r=128), `mean\|cos\|=0.02385`, `\|\|BAV0^T\|\|=1.41e-7`, 4.47 GB GGUF on CPU | **OPERATIONAL** |
| **`JEPA-SecLM v2`** | `gcc -fsanitize=address,undefined` + PoC + `PRSecurityScanner` | **Clean dedup CVE AUROC `0.9257` `[0.897, 0.951]`** on 145 clean pairs (Run 7C: **`0.9671`**); Reviewer `95%`; Patcher `81.8/100` | **MET (CLEAN)** |
| **`JEPA-LeanLM v3`** | `lake env lean` + `nanoda` (Mathlib4 v4.34.1) | **MiniF2F Pass@8 `4.2% -> 12.5%` (`3.00x` Base)**; Trap v3 AUROC `0.6085` `[0.554, 0.665]` *(old 40-trap `0.92` retired)* | **OPEN (TRAP v3)** |
| **`JEPA-RustLM / Verus`** | `rustc` + Verus / Z3 SMT + `cargo test` | `97.60 / 100` composite (`100%` Verus+Z3 T2, `95.83%` HumanEval-rs; `-0.40 pt` to `98%` gate) | **WAVE 3** |
| **`JEPA-PhysLM v2`** | `rusty-SUNDIALS` + SciPy DOP853 + SymPy | `90.55 / 100` composite (8 tasks, single draw — queued for 5-seed re-score; opposite finding: Kepler) | **TO VERIFY** |
| **`JEPA-BioLM v2`** | BioPython + Inria GUDHI 3.13 + Lean 4 | `85.48` (5-seed mean; earlier `94.84` was best draw). Amendment B1: `78.30` (NOT MET, not promoted) | **OPEN (`>= 89`)** |
| **`JEPA-QuantumLM v2`** | Qiskit 2.6 + Stim 1.16 + QuTiP 5.3 | `51.41` (5-seed mean, of which `15` pts are file-presence checks; `36.41` model-dependent) | **CAVEAT** |
| **`JEPA-ReachyMini-v1`** | DOP853 Twin + Lagrange-Stewart CBF + MuJoCo | `RankMe 24.433` (CPU, `0 MiB` VRAM, `0%` dead dims); `100%` (`36/36`) safe CBF MPC @ `13.38 ms` (`~75 Hz`); `ControlLM 12/12` | **SIM-VERIFIED** |

- **Machine-Checked Formal Proofs (`0 sorry`, standard axioms only):** **`244` Lean 4 declarations** across [`lean4/HiveMindSpec.lean`](https://github.com/xaviercallens/HiveMind/blob/main/lean4/HiveMindSpec.lean) (`171`) and [`lean4/JepaLeanMMLeCunSpec.lean`](https://github.com/xaviercallens/HiveMind/blob/main/lean4/JepaLeanMMLeCunSpec.lean) (`73`, Theorems `T1`–`T30` including Welch-Grassmann packing bounds).
- **Controlled 3-Seed CPU Pilot (`E_CPU_1`–`E_CPU_4`, `0 MiB` VRAM):** Pre-norm `SIGReg` eliminates dead dimensions (`93.23% -> 0.0%`), sequential *AlphaEdit* $P_0$ cuts 6-layer key drift by `-33.6%`, and at $N=24$ specialists Sparse Top-2 routing sustains `0.9610` cosine vs `0.1387` uniform (`6.93x`).

---

## 🤖 Open Robotics, `CHALLENGE-X1`..`X4` & Zenodo Archives

- **Open Alliance Challenges (`CHALLENGE-X1`–`CHALLENGE-X4`):** Open scientific challenges with École Polytechnique (`l'X`), Pollen Robotics / Hugging Face `LeRobot` (`Reachy Mini`), `Mistral Crash Dynamics 1.5B` (8/8 elastoplastic conservation oracle tasks GREEN), and the Yann LeCun / Randall Balestriero collaboration track ([`JEPAXatacaleplan.md`](https://github.com/xaviercallens/HiveMind/blob/main/JEPAXatacaleplan.md)).
- **Checksum-Verified Zenodo Archives *(self-assessed, not peer-reviewed)*:**
  - **JEPA-X Foundation Suite `v2.0.0`:** [`10.5281/zenodo.24868986`](https://doi.org/10.5281/zenodo.24868986) (Concept `10.5281/zenodo.24794365`, 16/16 files MD5 verified)
  - **JEPA-LeanLM Monograph `v6.0.0` (Tribute to Yann LeCun):** [`10.5281/zenodo.24767491`](https://doi.org/10.5281/zenodo.24767491) (Concept `10.5281/zenodo.24683070`, 31/31 files MD5 verified)
  - **HiveMind Foundation Article `v4.5.1`:** [`10.5281/zenodo.24682681`](https://doi.org/10.5281/zenodo.24682681) (Concept `10.5281/zenodo.23597697`, 100 verified artifacts)
- **Citizen AI Illustrated PDF Guides:** [`assets/docs/hivemind_citizen_ai_multilingual_guide.pdf`](assets/docs/hivemind_citizen_ai_multilingual_guide.pdf) (Multilingual) · [`assets/docs/hivemind_guide_citoyen_ia_francais.pdf`](assets/docs/hivemind_guide_citoyen_ia_francais.pdf) (Français).

---

## 🌐 Unified Multi-Repository Ecosystem

| Repository | Role |
| :--- | :--- |
| [`xaviercallens/HiveMind`](https://github.com/xaviercallens/HiveMind) | Core engine, JEPA-X v2, OpenRouter Gateway, BOINC / OpenTrainer, Lean 4 specs & 6,940+ tests |
| [`xaviercallens/HiveMindatHome.github.io`](https://github.com/xaviercallens/HiveMindatHome.github.io) | **This repository** — Public promotional portal, 5-language hub, audited scorecard, installers & games |
| [`xaviercallens/HiveMind-AMCP-Collaboration`](https://github.com/xaviercallens/HiveMind-AMCP-Collaboration) | Unified cross-project collaboration hub (`AMCP`, `SocrateAI`, `GWAYA`, `OptimalEnergyAI`, `x*` bridges & `SKILL.md` packs) |
| [`xaviercallens/HiveMind/wiki`](https://github.com/xaviercallens/HiveMind/wiki) | 13-page technical Wiki for humans & autonomous AI agents |
| [`xaviercallens/CrowdGPT`](https://github.com/xaviercallens/CrowdGPT) | Joint volunteer distributed training federation & Multi-Krum synergy |
| [`xaviercallens/rusty-SUNDIALS`](https://github.com/xaviercallens/rusty-SUNDIALS) · [`SocrateAI-Lean-Lib`](https://github.com/xaviercallens/SocrateAI-Lean-Lib) · [`GWAYA`](https://github.com/xaviercallens/GWAYA-GwenLayaOpenModel) · [`AutoevolveAI`](https://github.com/xaviercallens/AutoevolveAI) · [`OptimalEnergyAI`](https://github.com/xaviercallens/triangular-universal-optimality-lean) · [`OpenAI-NSE-Epistemic-Audit`](https://github.com/xaviercallens/OpenAI-NSE-Epistemic-Audit) | Deterministic physics/ODE oracles, 14-domain Lean 4 library, zero-stub AST gate, $A_2/E_8$ lattice codecs & epistemic censorship audits |

---

## 🧰 Public Portal & Repository Structure

| Path | What it is |
| :--- | :--- |
| [`index.html`](index.html) | Flagship promotional landing portal (`v3.6.0`, 5 languages `EN • FR • 中文 • ES • DE`, instant Ollama tryout, 4 roles, Dec 14 honest scorecard) |
| [`jepa-x.html`](jepa-x.html) | Deep-dive into `JEPA-X v2.0.0`, `ker(V_0)` Theorem $T_{23}$ fusion, `JEPA-ReachyMini-v1` robotics, and `CHALLENGE-X1`..`X4` |
| [`benchmarks.html`](benchmarks.html) | Full Dec 13–14, 2026 Measurement Audit (PR `#1158`), sealed receipts, 244 Lean 4 proofs & 3 Zenodo archives |
| [`join.html`](join.html) | Interactive `< 60s` onboarding tabs (Ollama, Windows 11 `--gamer-whisper`, Linux/macOS, OpenRouter IDE, BOINC, Contributors) & Christmas 2026 Campaign |
| [`ecosystem.html`](ecosystem.html) | Multi-repo ecosystem map, 7-pillar Citizen AI Manifesto & downloadable PDF guides |
| [`hivemind_at_home_dashboard.html`](hivemind_at_home_dashboard.html) | Preserved interactive Cyber-Bee & La Ruche Command Deck synced with [`hivemind_at_home_state.json`](hivemind_at_home_state.json) (`SHA-256` verified) |
| [`game.html`](game.html), [`webgpu.html`](webgpu.html), [`cockpit-v46.html`](cockpit-v46.html) | Playable 100% free-to-play browser games (USS HiveMind Exoplanet Hunter & WebGPU Galaxy) |
| [`assets/`](assets/) | Shared design system (`css/site.css`, `js/site.js`), canonical JSON catalog (`data/hivemind_catalog.json`), vector diagrams (`img/`) & Citizen AI PDF guides (`docs/`) |
| [`installers/`](installers/) & [`boinc/`](boinc/) | Latest inspectable `v3.6.0` quickstart, `--gamer-whisper`, producer shield & BOINC volunteer scripts |
| [`scripts/check_site.py`](scripts/check_site.py) | Automated CI checks (control chars, JSON/XML, all-page a11y, broken local link check, 5-language i18n parity, dashboard state SHA-256) |

---

## 🌐 Maintainers: GitHub Pages Domain & CI

1. **Run site verification locally before opening a PR:**
   ```bash
   python3 scripts/check_site.py
   ```
   GitHub Actions ([`.github/workflows/check.yml`](.github/workflows/check.yml)) runs this exact gate on every push and PR.
2. **Live GitHub Pages URLs:**
   - Project Site (`xaviercallens/HiveMindatHome.github.io`): **[`https://xaviercallens.github.io/HiveMindatHome.github.io/`](https://xaviercallens.github.io/HiveMindatHome.github.io/)**
   - Apex Organization Mirror (`HiveMindatHome/hivemindathome.github.io`): sync via `./scripts/activate_hivemindathome_org_domain.sh` once authenticated with `gh`.

---

## 📜 License & Non-Monetary Charter

- **Public Portal (`HiveMindatHome.github.io`):** Released under the **Apache-2.0 License** ([`LICENSE`](LICENSE)).
- **Core Engine (`xaviercallens/HiveMind`):** Released under the **AGPL-3.0 Dual License**.
- Governed by the **Strictly Non-Monetary Compute-Reciprocity Charter (`0.00 EUR / 0.00 USD`)**.
