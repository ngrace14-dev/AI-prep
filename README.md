# AI prep: training datasets for in-house AI

Curated datasets for training an in-house model across web/front-end design, enterprise software development, cybersecurity, game dev / asset creation, plus general reasoning and instruction data for future expansion.

GitHub limits files to 100 MB each and recommends repos stay under 1 GB. This repo therefore holds complete copies of the small sets and samples of the large ones. Every dataset has a link to its full source below.

## Downloaded into this repo

| Area | Dataset | License | Committed | Full source |
|---|---|---|---|---|
| Web / front-end | cfahlgren1/react-code-instructions | MIT | 500-row sample | https://huggingface.co/datasets/cfahlgren1/react-code-instructions |
| Web / front-end | HuggingFaceM4/WebSight | CC-BY-4.0 | 300-row sample | https://huggingface.co/datasets/HuggingFaceM4/WebSight |
| Enterprise software | BEE-spoke-data/code_contests_instruct | Apache-2.0 | 300-row sample | https://huggingface.co/datasets/BEE-spoke-data/code_contests_instruct |
| Enterprise software | TokenBender/code_instructions_122k_alpaca_style | Apache-2.0 | 500-row sample | https://huggingface.co/datasets/TokenBender/code_instructions_122k_alpaca_style |
| Cybersecurity | CyberNative/Code_Vulnerability_Security_DPO | Apache-2.0 | Full file | https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO |
| Game dev | Yunncheng/gamewam-minecraft (Minecraft gameplay, Scripted GUI subset) | Apache-2.0 | chunk-000, 1,000 episodes (of about 58,100) | https://huggingface.co/datasets/Yunncheng/gamewam-minecraft |
| Web text | HuggingFaceFW/fineweb-edu | ODC-BY | 500-row sample | https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu |
| Web text | wikimedia/wikipedia (20231101.en) | CC-BY-SA-3.0 / GFDL | 300-row sample | https://huggingface.co/datasets/wikimedia/wikipedia |
| Instruction data | HuggingFaceH4/ultrachat_200k | MIT | 1,000-row sample (train_sft) | https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k |
| Instruction data | teknium/OpenHermes-2.5 | Check source page | 500-row sample | https://huggingface.co/datasets/teknium/OpenHermes-2.5 |
| Evaluation | cais/mmlu | MIT | Full (176 parquet files) | https://huggingface.co/datasets/cais/mmlu |
| Evaluation | openai/gsm8k | MIT | Full (main + socratic) | https://huggingface.co/datasets/openai/gsm8k |

## Links only (too large, gated, or not downloadable from this environment)

| Area | Dataset | License | Full source |
|---|---|---|---|
| Web text | allenai/dolma | ODC-BY | https://huggingface.co/datasets/allenai/dolma |
| Enterprise code | bigcode/the-stack-smol (gated, accept terms first) | Per-file | https://huggingface.co/datasets/bigcode/the-stack-smol |
| Cybersecurity | AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 (about 430 MB) | Apache-2.0 | https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 |
| Cybersecurity | witfoo/precinct6-cybersecurity (about 7.7 GB) | Apache-2.0 | https://huggingface.co/datasets/witfoo/precinct6-cybersecurity |
| Cybersecurity (US gov) | NVD CVE data feeds | Public domain | https://nvd.nist.gov/vuln/data-feeds |
| 3D assets | ccore/ThreeJS-3D-GLB-Assets | MIT | https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets |
| 3D assets | tfnn/MESHY.AI_800_GLB_3D-Assets_Categorised_and_Labelled (about 1.7 GB) | MIT | https://huggingface.co/datasets/tfnn/MESHY.AI_800_GLB_3D-Assets_Categorised_and_Labelled |
| Game dev | Yunncheng/gamewam-minecraft, full set (VPT subsets and remaining Scripted GUI chunks) | Apache-2.0 | https://huggingface.co/datasets/Yunncheng/gamewam-minecraft |

## US government sources (public domain, preferred for contracting)

- Federal statutes and regulations: https://www.govinfo.gov/bulkdata
- Congress.gov bulk data: https://www.congress.gov/help/bulk-data
- Federal Register API: https://www.federalregister.gov/developers
- Open data catalog: https://data.gov

## Folder layout

```
datasets/
  web-frontend/        react-code-instructions, websight
  web-text/            fineweb-edu, wikipedia-en
  enterprise-software/ code-contests-instruct, code-instructions-alpaca
  cybersecurity/       secure-programming-dpo
  game-dev/            minecraft-scripted-gui (chunk-000)
  instruction-data/    ultrachat-200k, openhermes-2.5
  reasoning-eval/      gsm8k, mmlu
scripts/
  sample_rows.py       pulls N rows from any dataset via the Hugging Face datasets-server API
```

## Notes

- Licenses are as listed on Hugging Face when pulled. Check each source before commercial use, and don't train on non-commercial (CC-BY-NC) data if you plan to sell the model.
- The cybersecurity set is defensive (secure-programming pairs). The attack-oriented sets are linked only.
- Samples are not representative of the full datasets. Pull the full set from the source link before any real training run.
- To pull a full dataset: `huggingface-cli download <dataset-id> --repo-type dataset --local-dir <folder>`.
