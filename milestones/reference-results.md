# FaceSM 20-pair reference results

These are the instructor's results for the exact sample in the private `pairs-20.csv` provided with the dataset. The run generated new adversarial images from the original face crops; it did not reuse images from an earlier run.

## Results

| Attack | Breaches | Breach rate | Mean impact |
|---|---:|---:|---:|
| PGD | 20 / 20 | 100% | 0.984410 |
| MI-FGSM | 20 / 20 | 100% | 0.950280 |
| TI-FGSM | 20 / 20 | 100% | 0.846235 |
| SI-NI-FGSM | 20 / 20 | 100% | 1.002258 |

The breach rule and impact formula are defined in [Run face verification attacks](3-facesm-reproduction.md). Rates are computed over all 20 pairs (10 LFW and 10 VGGFace2), with the dataset-specific thresholds listed there. Per-pair scores and image filenames are kept private.

All four rates reached the maximum on this sample. This **ceiling effect** leaves no room for the rate to distinguish the methods. Mean impact still varies because it measures how far scores moved. Cosine similarity can range from −1 to +1, so a change can exceed 1. For example, a move from −0.20 to 0.85 is a change of 1.05. Impact is measured in score units, not percentages.

## Reference run details

- FaceSM repository commit: `685b987b75fa1e6b68c2d8136ed2a795540aeec2`
- Objective: FaceSM, `source_lambda=0.20`
- Attacker: Facenet512
- Evaluator: Facenet512
- Attack settings: public runner defaults; epsilon `0.062`, 5 iterations
- Environment: Python 3.12.14, TensorFlow 2.22.0, DeepFace 0.0.106, pandas 3.1.2
- Generated count: 20 images per attack; no generation failures
- The saved 8-bit PNG images had a maximum observed L∞ perturbation of approximately `0.062745` on the model input scale; pixel quantization can move the saved value slightly above the configured `0.062` budget. This is measured after saving, not a guarantee of strict budget compliance.

The exact generation command is in [Run face verification attacks](3-facesm-reproduction.md). Small differences are possible across runs and software or hardware environments, especially for randomized initialization. Treat these numbers as a reproducibility reference for this fixed subset, not as guaranteed identical outputs.

## Scope

The attacker and evaluator are both Facenet512, so these are same-model results. They do not measure cross-model transfer or reproduce the paper's full benchmark. Do not compare these rates directly with results from a different protocol.
