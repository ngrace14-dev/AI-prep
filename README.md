# AI prep: training datasets for in-house AI

Curated Hugging Face datasets for training an in-house model across four areas:
web/front-end design, enterprise software development, cybersecurity, and game dev / asset creation.

This repo holds small samples and a few complete files. The full datasets are much larger than GitHub allows, so each one links to its Hugging Face page below.

## Full datasets (links)

| Area | Dataset | License | Full download | Committed here |
|---|---|---|---|---|
| Web / front-end | cfahlgren1/react-code-instructions | MIT | https://huggingface.co/datasets/cfahlgren1/react-code-instructions | 500-row sample |
| Web / front-end | HuggingFaceM4/WebSight | CC-BY-4.0 | https://huggingface.co/datasets/HuggingFaceM4/WebSight | 300-row sample |
| Enterprise software | BEE-spoke-data/code_contests_instruct | Apache-2.0 | https://huggingface.co/datasets/BEE-spoke-data/code_contests_instruct | 300-row sample |
| Enterprise software | TokenBender/code_instructions_122k_alpaca_style | Apache-2.0 | https://huggingface.co/datasets/TokenBender/code_instructions_122k_alpaca_style | 500-row sample |
| Cybersecurity | CyberNative/Code_Vulnerability_Security_DPO | Apache-2.0 | https://huggingface.co/datasets/CyberNative/Code_Vulnerability_Security_DPO | Full file (`secure_programming_dpo.json`) |
| Cybersecurity | AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 | Apache-2.0 | https://huggingface.co/datasets/AlicanKiraz0/Cybersecurity-Dataset-Fenrir-v2.1 | Link only (about 430 MB) |
| Cybersecurity | witfoo/precinct6-cybersecurity | Apache-2.0 | https://huggingface.co/datasets/witfoo/precinct6-cybersecurity | Link only (about 7.7 GB) |
| Game dev | Yunncheng/gamewam-minecraft | Apache-2.0 | https://huggingface.co/datasets/Yunncheng/gamewam-minecraft | `mc_scripted_gui` chunk-000 episodes (1,000 files, complete chunk) |
| 3D assets | ccore/ThreeJS-3D-GLB-Assets | MIT | https://huggingface.co/datasets/ccore/ThreeJS-3D-GLB-Assets | Link only |
| 3D assets | tfnn/MESHY.AI_800_GLB_3D-Assets_Categorised_and_Labelled | MIT | https://huggingface.co/datasets/tfnn/MESHY.AI_800_GLB_3D-Assets_Categorised_and_Labelled | Link only (about 1.7 GB) |

## Folder layout

```
datasets/
  web-frontend/
    react-code-instructions/sample.jsonl
    websight/sample.jsonl
  enterprise-software/
    code-contests-instruct/sample.jsonl
    code-instructions-alpaca/sample.jsonl
  cybersecurity/
    secure-programming-dpo/secure_programming_dpo.json
  game-dev/
    minecraft-scripted-gui/mc_scripted_gui/data/chunk-000/*.parquet
scripts/
  sample_rows.py   # pulls N rows from any dataset via the Hugging Face datasets-server API
```

## Notes

- Check each dataset's license on its Hugging Face page before using it commercially. Licenses above are as listed on Hugging Face at the time of pulling.
- The cybersecurity set is defensive: it covers secure-programming preference pairs. The attack-oriented sets (Fenrir, precinct6) are listed for reference only.
- To pull a full dataset, use `huggingface-cli download <dataset-id> --repo-type dataset --local-dir <folder>` or the links above.
