<div align="center">

# Hi, I'm mokumoku(kyo219) 👋

[![Role](https://img.shields.io/badge/Role-Data%20Scientist%20%2F%20Analyst-blue?style=for-the-badge)](https://www.linkedin.com/in/kyosuke-higuchi-a941121b8/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kyosuke-higuchi-a941121b8/)

</div>

## 🛠️ Projects

**[MokuMoku Town](https://mokumoku.town/en/)** 🏙️<br>
A virtual office in your browser. _Loosely connected, deeply focused._

**[LightGBM-MoE](https://github.com/kyo219/LightGBM-MoE)** 🌲<br>
A regime-switching / Mixture-of-Experts extension of LightGBM.

## 🌱 OSS Contributions

<!-- OSS-CONTRIB:START -->
| Project | ⭐ Stars | PRs | Focus |
|:--|--:|:--|:--|
| <img src="https://github.com/pyro-ppl.png?size=40" width="20" align="center"> [**numpyro**](https://github.com/pyro-ppl/numpyro) | 2.8k | [✅ 10 merged](https://github.com/pyro-ppl/numpyro/pulls?q=is%3Apr%20author%3Akyo219) | ⚡ perf ×9 · 🐛 fix ×1 |
| <img src="https://github.com/lightgbm-org.png?size=40" width="20" align="center"> [**LightGBM**](https://github.com/lightgbm-org/LightGBM) | 19.1k | [✅ 2 merged · 🔄 2 open · 🤝 1 co-authored](https://github.com/lightgbm-org/LightGBM/pulls?q=is%3Apr%20author%3Akyo219) | ⚡ perf ×2 · ✨ feature ×2 · 🐛 fix ×1 |
| <img src="https://github.com/TuringLang.png?size=40" width="20" align="center"> [**Turing.jl**](https://github.com/TuringLang/Turing.jl) | 2.3k | [🔄 3 open](https://github.com/TuringLang/Turing.jl/pulls?q=is%3Apr%20author%3Akyo219) | ⚡ perf ×1 · 🐛 fix ×1 · 🔧 other ×1 |
| <img src="https://github.com/manaflow-ai.png?size=40" width="20" align="center"> [**cmux**](https://github.com/manaflow-ai/cmux) | 29.1k | [🔄 1 open](https://github.com/manaflow-ai/cmux/pulls?q=is%3Apr%20author%3Akyo219) | 🐛 fix ×1 |

<sub>✅ merged · 🔄 under review · 🤝 co-authored</sub>

<details>
<summary><b>numpyro</b> — 10 PRs</summary>

- ✅ [#2321](https://github.com/pyro-ppl/numpyro/pull/2321) perf(distributions): use vmap for the binomial sampler on CPU as well
- ✅ [#2320](https://github.com/pyro-ppl/numpyro/pull/2320) perf(util): avoid double allocation of the fori_collect collection
- ✅ [#2319](https://github.com/pyro-ppl/numpyro/pull/2319) perf(infer): avoid keeping two copies of single-chain MCMC samples
- ✅ [#2318](https://github.com/pyro-ppl/numpyro/pull/2318) Skip the zero-width pad in soft_vmap
- ✅ [#2317](https://github.com/pyro-ppl/numpyro/pull/2317) perf(util): avoid per-step host sync from the diagnostics string in the MCMC progress-bar loop
- ✅ [#2251](https://github.com/pyro-ppl/numpyro/pull/2251) Speed up posterior diagnostics (summary 1.7x, effective_sample_size 2.1x)
- ✅ [#2250](https://github.com/pyro-ppl/numpyro/pull/2250) Drop the masked logsumexp reduction in mixture `log_prob`
- ✅ [#2248](https://github.com/pyro-ppl/numpyro/pull/2248) Fix generator being appended instead of a list in scan `carry_shapes`
- ✅ [#2247](https://github.com/pyro-ppl/numpyro/pull/2247) Avoid per-step host sync in the SVI progress-bar loop
- ✅ [#2222](https://github.com/pyro-ppl/numpyro/pull/2222) **Removed unnecessary deep copies in module sampling and batch-shape promotion**

</details>

<details>
<summary><b>LightGBM</b> — 5 PRs</summary>

- ✅ [#7555](https://github.com/lightgbm-org/LightGBM/pull/7555) [python-package] Encode categoricals as small integer codes <sub>🤝 co-authored with [@maxzw](https://github.com/maxzw)</sub>
- ✅ [#7483](https://github.com/lightgbm-org/LightGBM/pull/7483) [c++] avoid copying per-row contribution maps in sparse prediction output
- 🔄 [#7482](https://github.com/lightgbm-org/LightGBM/pull/7482) [python-package] keep float32 feature matrix when pandas categorical columns contain missing values
- ✅ [#7247](https://github.com/lightgbm-org/LightGBM/pull/7247) **Added LightGBM-MoE to the official external repositories list**
- 🔄 [#7246](https://github.com/lightgbm-org/LightGBM/pull/7246) **Added native `int8` input support for pre-discretized features**

</details>

<details>
<summary><b>Turing.jl</b> — 3 PRs</summary>

- 🔄 [#2908](https://github.com/TuringLang/Turing.jl/pull/2908) Store Gibbs component variable names as tuples
- 🔄 [#2907](https://github.com/TuringLang/Turing.jl/pull/2907) Compare Gibbs block layouts in linear time
- 🔄 [#2906](https://github.com/TuringLang/Turing.jl/pull/2906) Fix biased ESS posteriors: centre proposals on the joint prior mean

</details>

<details>
<summary><b>cmux</b> — 1 PR</summary>

- 🔄 [#69899](https://github.com/manaflow-ai/cmux/pull/69899) zsh integration: don't exit new panes while startup holds stdin on /dev/null (p10k instant prompt)

</details>
<!-- OSS-CONTRIB:END -->
