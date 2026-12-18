# ASMHallu: Evaluating and Mitigating Cross-Modal Hallucination in Omni-Modal Language Models

A model can give the correct Yes/No answer even when its explanation contains statements that the clip does not support. We propose ASMHallu to evaluate and mitigate cross-modal hallucination in omni-modal language models. We develop an evaluation framework that distinguishes assembly errors from fabrication errors. We categorize assembly errors into four types, namely source, relation, certainty, and target errors. Across three models on AVHBench and CMM, we find that assembly errors are more common than fabrication errors and that fine-tuning with standard Yes/No benchmark labels can aggravate them. We annotate 8,808 items with modality-specific content and cross-modal relations, producing 24,438 supported statements and 16,886 single-fault preference pairs. To improve audio-visual alignment, we design a method that combines supervised fine-tuning with preference learning on these pairs. ASMHallu improves cross-benchmark accuracy across all three models, with gains extending to unseen tasks on SVHalluc and AV-SpeakerBench.

## Usage

Set the model and data paths in `configs/default.yaml`.

```bash
pip install -r requirements.txt
pip install -e .
bash scripts/train_avh.sh
bash scripts/infer_official.sh train_avh_asmhallu_seed17 cmm_official avh_to_cmm
bash scripts/train_cmm.sh
bash scripts/infer_official.sh train_cmm_asmhallu_seed17 avhbench_official cmm_to_avh
```
