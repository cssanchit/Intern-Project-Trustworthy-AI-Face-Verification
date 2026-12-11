# Run face verification attacks

## Goal

Run four existing adversarial attacks from the public [attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks) on the same fixed 20 face pairs. Check whether your output matches the reference results in this repository.

The attacks use the FaceSM objective, which combines mirror-fused face embeddings with a source-separation term. FaceSM is an objective, and PGD, MI-FGSM, TI-FGSM and SI-NI-FGSM are the attack methods. Read the overview in the public repository before running the experiment.

## What to run

Run these four attacks with the FaceSM objective:

- PGD
- MI-FGSM
- TI-FGSM
- SI-NI-FGSM

Use **Facenet512** as the attacker for all four. Set `source_lambda` to **0.20**. Keep the public runner defaults for all other attack settings.

## Input pairs

Use [`pairs-20.csv`](pairs-20.csv) without changing its rows or order. It contains:

- 10 impersonation pairs and 10 dodging pairs;
- 5 pairs for each goal from LFW and 5 pairs for each goal from CelebA;
- original row IDs from the source subset.

The CSV contains relative image paths, not image files. When you are ready for this exercise, submit the [dataset access request form](https://docs.google.com/forms/d/e/1FAIpQLSc5sfjMsdYsk49NxrbC8xC6zwHEvJ2hbbWVI9p9HXYiNR5E1g/viewform). Provide your name, institution, the Google account email to authorize, and a student ID image or PDF. You may cover sensitive numbers not needed to verify student status. Google sign-in is required for the upload. The maintainer will review your request and contact you; submitting the form does not grant access automatically. Do not post personal details or dataset links in a public issue. Set `--dataset-root` to the directory that contains the `lfw_pairs/` and `celeba_pairs/` folders. Do not rename the crops or edit the sample CSV.

## Run the attacks

First clone this learning repository and the attack repository into the same parent directory. Run these commands in a terminal (macOS or Linux):

```bash
git clone https://github.com/cssanchit/face-verification-learning.git
git clone https://github.com/cssanchit/face-recognition-transfer-attacks.git
cd face-recognition-transfer-attacks
git checkout 685b987b75fa1e6b68c2d8136ed2a795540aeec2
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you already cloned the learning repository, skip its clone command and note its location. The commands below use a Unix-style shell; Windows users can use Git Bash, including `source .venv/Scripts/activate` to activate the environment. The reference run used Python 3.12; dependencies in the attack repository are not pinned, so installation or results can vary. The first run may need internet access to download model weights. If DeepFace cannot write to your home directory, choose a writable cache folder before running: `export DEEPFACE_HOME=/path/to/writable/cache`.

Then run the command below. Replace the dataset path with your actual image folder. The sample path below assumes both repositories were cloned into the same parent directory. Quote paths that contain spaces.

```bash
python experiments/generate_adversarial_examples.py \
  --input-csv ../face-verification-learning/milestones/pairs-20.csv \
  --dataset-root /path/to/dataset_extractedfaces \
  --output-root outputs/facesm_student_20 \
  --attacker-model Facenet512 \
  --attacks PGD,MI_FGSM,TI_FGSM,SI_NI_FGSM \
  --objective facesm \
  --source-lambda 0.20
```

The runner writes generated images under `outputs/facesm_student_20/` as it runs, and writes the paths CSV only after all rows finish. On CPU, allow substantial time; do not interrupt the run while it is working. If it stops early, the images may exist without a paths CSV. Keep these outputs so your run can be checked. Use a new output directory for each rerun: existing similarity files may cause the evaluator to reuse earlier scores. Record the FaceSM repository commit, Python version, TensorFlow version, and exact command you used.

## Calculate similarities and breach rates

From the FaceSM repository root, use the learning repository's Facenet512 evaluator. Replace the dataset path with your actual image folder. The evaluator uses ordinary Facenet512 cosine similarity and the same image preprocessing as the reference run.

```bash
python ../face-verification-learning/milestones/evaluate_facenet512.py \
  --input-csv outputs/facesm_student_20/Facenet512_facesm_adv_paths.csv \
  --dataset-root /path/to/dataset_extractedfaces \
  --output-csv outputs/facesm_student_20/similarity_scores.csv
python ../face-verification-learning/milestones/summarize_scores.py \
  outputs/facesm_student_20/similarity_scores.csv \
  --pairs-csv ../face-verification-learning/milestones/pairs-20.csv
```

If a file is missing, check the dataset and output paths. If scores are missing, report the failure rather than treating missing values as breaches or successes. The helper requires all 20 rows for each attack.

## Evaluate and compare

Use the matching Facenet512 thresholds from the FaceSM repository `paper/core/verification_thresholds.json`:

| Dataset | Threshold |
|---|---:|
| LFW (`lfw_pairs`) | 0.306555 |
| CelebA (`celeba_pairs`) | 0.293804 |

For each pair and attack, compare the adversarial similarity to that pair's dataset threshold:

- **Impersonation breach:** adversarial similarity is greater than or equal to the threshold.
- **Dodging breach:** adversarial similarity is less than the threshold.

Compute each attack's breach rate as `number of breaches / 20 × 100`. Compare your four rates with [reference results](reference-results.md). Also report how many images were generated successfully and any failures.

For impact, use `adversarial similarity - clean similarity` for impersonation and `clean similarity - adversarial similarity` for dodging, then average across the 20 pairs. Positive impact means the similarity moved in the intended direction.

The reference evaluation uses Facenet512 for both attack generation and verification. This is a **same-model** check. It does not measure transfer to a different victim model, and it is not the paper's full benchmark. Fresh runs may differ slightly because generation can be nondeterministic.

## Record your work

Prepare one **2–3 page PDF** containing:

1. Your breach rate for each of the four attacks, beside its reference rate.
2. Generated and failed image counts for each attack. If generation stops early, record the error and counts; do not calculate a 20-pair rate from incomplete output.
3. One example image per attack, with its row ID and pair goal.
4. A short explanation of FaceSM and what this same-model evaluation can and cannot show.
5. The attack repository commit, Python and TensorFlow versions, and exact command.
6. A private location for your generated images and paths CSV, available to the project maintainer on request.
7. A brief explanation of any mismatch or failure.

Do not claim these results show cross-model transfer. Keep your report and output files in your private workspace.

## Complete Quiz 2

After the experiment, submit [Quiz 2](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform). The form asks for an email address and records your response for the project maintainer.

After Quiz 2, continue to [Read a paper and contribute an attack](4-contribute-an-attack.md).
