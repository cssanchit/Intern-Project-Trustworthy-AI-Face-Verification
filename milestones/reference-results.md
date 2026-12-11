# FaceSM 20-pair reference results

These are the instructor's results for the exact sample in [`pairs-20.csv`](pairs-20.csv). The run generated new adversarial images from the original face crops; it did not reuse images from an earlier run.

## Results

| Attack | Breaches | Breach rate | Mean impact |
|---|---:|---:|---:|
| PGD | 20 / 20 | 100% | 0.990871 |
| MI-FGSM | 20 / 20 | 100% | 0.953705 |
| TI-FGSM | 19 / 20 | 95% | 0.867073 |
| SI-NI-FGSM | 20 / 20 | 100% | 0.995613 |

The breach rule and impact formula are defined in [Run face verification attacks](3-facesm-reproduction.md). Rates are computed over all 20 pairs, with the dataset-specific thresholds listed there.

## Reference run details

- FaceSM repository commit: `685b987b75fa1e6b68c2d8136ed2a795540aeec2`
- Objective: FaceSM, `source_lambda=0.20`
- Attacker: Facenet512
- Evaluator: Facenet512
- Attack settings: public runner defaults; epsilon `0.062`, 5 iterations
- Environment: Python 3.12.14, TensorFlow 2.22.0, DeepFace 0.0.106, pandas 3.1.2
- Generated count: 20 images per attack; no generation failures

The exact generation command is in [Run face verification attacks](3-facesm-reproduction.md). Small differences are possible across runs and software or hardware environments, especially for randomized initialization. Treat these numbers as a reproducibility reference for this fixed subset, not as guaranteed identical outputs.

## Scope

The attacker and evaluator are both Facenet512, so these are same-model results. They do not measure cross-model transfer or reproduce the paper's full benchmark. Do not compare these rates directly with results from a different protocol.
