# Run face verification attacks

## Goal

Run four existing adversarial attacks from the public [attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks) on the same fixed 20 face pairs. Check whether your output matches the reference results in this repository.

The attacks use the FaceSM objective, which combines mirror-fused face embeddings with a source-separation term. FaceSM is an objective, and PGD, MI-FGSM, TI-FGSM and SI-NI-FGSM are the attack methods. Read the overview in the public repository before running the experiment.

## First, understand the experiment

In the previous lesson you changed an image to affect a classifier. Here the model compares **two face images**: a source and a fixed reference. It produces embeddings, compares them using cosine similarity, and accepts a match when the similarity is at least the dataset threshold. An attack changes only the source image; the reference image stays the same.

- **Impersonation:** the two images are of different people. The attack tries to raise their similarity until the verifier accepts them as a match.
- **Dodging:** the two images are of the same person. The attack tries to lower their similarity until the verifier rejects the match.

For example, with a threshold of `0.40`, an impersonation pair changing from `0.30` to `0.45` crosses the threshold and breaches. A dodging pair changing from `0.65` to `0.35` also breaches. A score that moves in the intended direction without crossing the threshold has an impact but is not a breach. These numbers are only examples; use the dataset-specific thresholds below for the actual experiment.

We will generate new images with four existing methods, calculate their similarities, and compare the results with a reference. FaceSM is the **objective used during generation**; it is not a separate attack. The evaluation uses the ordinary Facenet512 embedding.

## Step 1 · Choose the settings

Run these four attacks with the FaceSM objective:

- PGD
- MI-FGSM
- TI-FGSM
- SI-NI-FGSM

Use **Facenet512** as the attacker for all four. Set `source_lambda` to **0.20**. Keep the public runner defaults for all other attack settings.

## Step 2 · Request data and locate the pairs

The private dataset package contains `pairs-20.csv`. Use it without changing its rows or order. It contains:

- 10 impersonation pairs and 10 dodging pairs;
- 5 pairs for each goal from LFW and 5 pairs for each goal from VGGFace2;
- a unique row ID for each pair.

The CSV contains relative image paths, not image files. When you are ready for this exercise, submit the [dataset access request form](https://docs.google.com/forms/d/e/1FAIpQLSc5sfjMsdYsk49NxrbC8xC6zwHEvJ2hbbWVI9p9HXYiNR5E1g/viewform). Provide your name, institution, the Google account email to authorize, and a student ID image or PDF. You may cover sensitive numbers not needed to verify student status. Google sign-in is required for the upload. The maintainer will review your request and contact you; submitting the form does not grant access automatically. If approved, download `LFW-VGGFace2-20-pairs-with-manifest.zip` from the private Drive link provided by the maintainer and extract it. Access depends on applicable dataset terms and any required permissions. LFW and VGGFace2 contain third-party images; a copy of the data is not itself permission to redistribute it. The maintainer must verify the applicable source terms and rights before sharing any crops. If sharing the prepared face crops is not permitted, ask the maintainer for an approved way to obtain the data. Do not post personal details or dataset links in a public issue. Set `--dataset-root` to the directory that contains the `lfw_pairs/` and `vggface2_pairs/` folders. Do not rename the crops or edit the sample CSV.

After approval and confirmation that the data may be shared with you, follow the maintainer’s private instructions to obtain and extract the data. Check that your folder has this structure (the actual parent path can be different):

```text
pairs-20.csv
dataset_extractedfaces/
├── lfw_pairs/
└── vggface2_pairs/
```

The CSV tells the runner which source and reference images to use; it does not contain the images. Keep the CSV and downloaded dataset private. In the commands below, replace `/path/to/pairs-20.csv` with the actual path to this extracted file.

## Step 3 · Set up the repositories

First clone this learning repository and the attack repository into the same parent directory. Run these commands in a terminal (macOS or Linux):

```bash
git clone https://github.com/cssanchit/Intern-Project-Trustworthy-AI-Face-Verification.git
git clone https://github.com/cssanchit/face-recognition-transfer-attacks.git
cd face-recognition-transfer-attacks
git checkout 685b987b75fa1e6b68c2d8136ed2a795540aeec2
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

If you already cloned the learning repository, skip its clone command and note its location. The commands below use a Unix-style shell; Windows users can use Git Bash, including `source .venv/Scripts/activate` to activate the environment. The reference run used Python 3.12; dependencies in the attack repository are not pinned, so installation or results can vary. The first run may need internet access to download model weights. If DeepFace cannot write to your home directory, choose a writable cache folder before running: `export DEEPFACE_HOME=/path/to/writable/cache`.

## Step 4 · Generate adversarial images

Stay in the `face-recognition-transfer-attacks` directory with the virtual environment active. Replace `/path/to/dataset_extractedfaces` in the command with the folder you located in step 2. For example, if your folder is `/Users/me/face data/dataset_extractedfaces`, use `--dataset-root "/Users/me/face data/dataset_extractedfaces"`. Do not type the example path unless it is your actual path.

Run the command below. The sample path below assumes both repositories were cloned into the same parent directory. Quote paths that contain spaces.

```bash
python experiments/generate_adversarial_examples.py \
  --input-csv "/path/to/pairs-20.csv" \
  --dataset-root "/path/to/dataset_extractedfaces" \
  --output-root outputs/facesm_student_20 \
  --attacker-model Facenet512 \
  --attacks PGD,MI_FGSM,TI_FGSM,SI_NI_FGSM \
  --objective facesm \
  --source-lambda 0.20
```

The runner writes generated images under `outputs/facesm_student_20/` as it runs, and writes the paths CSV only after all rows finish. On CPU, allow substantial time; do not interrupt the run while it is working. If it stops early, the images may exist without a paths CSV. Keep these outputs so your run can be checked. Use a new output directory for each rerun so you can tell the results apart. Record the FaceSM repository commit, Python version, TensorFlow version, and exact command you used.

**Checkpoint:** When generation completes, look for `outputs/facesm_student_20/Facenet512_facesm_adv_paths.csv`. It records the generated image paths for each input pair. If it is missing, check the terminal for an error before moving on.

## Step 5 · Calculate similarities and breach rates

From the FaceSM repository root, use the learning repository's Facenet512 evaluator. Replace the dataset path with your actual image folder. The evaluator uses ordinary Facenet512 cosine similarity and the same image preprocessing as the reference run.

```bash
python ../Intern-Project-Trustworthy-AI-Face-Verification/milestones/evaluate_facenet512.py \
  --input-csv outputs/facesm_student_20/Facenet512_facesm_adv_paths.csv \
  --dataset-root "/path/to/dataset_extractedfaces" \
  --output-csv outputs/facesm_student_20/similarity_scores.csv
python ../Intern-Project-Trustworthy-AI-Face-Verification/milestones/summarize_scores.py \
  outputs/facesm_student_20/similarity_scores.csv \
  --pairs-csv "/path/to/pairs-20.csv"
```

If a file is missing, check the dataset and output paths. If scores are missing, report the failure rather than treating missing values as breaches or successes. The helper requires all 20 rows for each attack.

**Checkpoint:** The first command saves one row per pair in `similarity_scores.csv`. The second prints each attack's breach count, percentage and mean impact. Keep the CSV private because it contains image paths.

## Step 6 · Understand and compare your results

Use the matching Facenet512 thresholds from the FaceSM repository `paper/core/verification_thresholds.json`:

| Dataset | Threshold |
|---|---:|
| LFW (`lfw_pairs`) | 0.306555 |
| VGGFace2 (`vggface2_pairs`) | 0.357620 |

For each pair and attack, compare the adversarial similarity to that pair's dataset threshold:

- **Impersonation breach:** adversarial similarity is greater than or equal to the threshold.
- **Dodging breach:** adversarial similarity is less than the threshold.

Compute each attack's breach rate as `number of breaches / 20 × 100`. Compare your four rates with [reference results](reference-results.md). Also report how many images were generated successfully and any failures.

This is a **final breach rate**: it counts every adversarial score on the breach side of the threshold, even if the clean pair was already there. To understand what changed, also compare the clean and adversarial decisions for each pair. Count how many clean pairs were initially correct and how many of those became breaches. Report both the count and the number of initially correct pairs; if that denominator is zero, report the rate as not applicable. Do not substitute this conditional rate for the reference breach rate.

To do this, open your private `similarity_scores.csv` in a spreadsheet or inspect it in Python. For each row, compare `Facenet512_clean` with that row's dataset threshold. An impersonation pair is initially correct when its clean score is **below** the threshold; a dodging pair is initially correct when its clean score is **at or above** the threshold. For each attack, count how many of those initially correct rows meet the corresponding breach rule using `Facenet512_PGD_SM_adv`, `Facenet512_MI_FGSM_SM_adv`, `Facenet512_TI_FGSM_SM_adv`, or `Facenet512_SI_NI_FGSM_SM_adv`. Divide that count by the number of initially correct rows to obtain the conditional decision-change rate. The summary script prints the final breach rate and mean impact; it does not calculate this additional rate.

For impact, use `adversarial similarity - clean similarity` for impersonation and `clean similarity - adversarial similarity` for dodging, then average across the 20 pairs. Positive impact means the similarity moved in the intended direction.

The reference evaluation uses Facenet512 for both attack generation and verification. This is a **same-model** check. It does not measure transfer to a different victim model, and it is not the paper's full benchmark. Fresh runs may differ slightly because generation can be nondeterministic.

## Step 7 · Record your work

Use the [sample report and calculation](report-guide.md) to structure one private **2–3 page PDF** containing:

1. Your breach rate for each of the four attacks, beside its reference rate.
2. Generated and failed image counts for each attack. If generation stops early, record the error and counts; do not calculate a 20-pair rate from incomplete output.
3. One example image per attack, with its row ID and pair goal.
4. A short explanation of FaceSM and what this same-model evaluation can and cannot show.
5. The attack repository commit, Python and TensorFlow versions, and exact command.
6. A private location for your generated images and paths CSV, available to the project maintainer on request.
7. A brief explanation of any mismatch or failure.
8. The number of initially correct clean pairs and, for each attack, how many of those changed into breaches. Explain how this differs from the reference rate.

Do not claim these results show cross-model transfer. Keep your report and output files in your private workspace.

## Step 8 · Complete Quiz 2

After the experiment, you can review the [optional practice questions](../quizzes/2-adversarial-attacks.md). To record your answers, submit [Quiz 2](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform). Sign in to your Google account; its verified email is recorded with your response for the project maintainer.

Your private report and Quiz 2 complete the core project. If you want to contribute to the toolkit, continue to the [optional research contribution](4-contribute-an-attack.md).

For discussion practice, use the [concept and interview guide](interview-preparation.md). Explain only the experiments you completed and the results you actually observed.
