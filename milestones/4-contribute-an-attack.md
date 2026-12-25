# Read a paper and contribute an attack

## Your goal

Choose a recent research paper, implement one attack or transfer-improvement method that is not already in our public repository, and evaluate it on the same face verification sample used in the previous step. Share your code and results for review. If the maintainers can verify the work and consider it suitable, they may include it in the [public attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks).

This lesson is optional. Start after finishing Lessons 1–3 and both quizzes.

## 1. Select a research paper

1. Browse [TransferAttack](https://github.com/Trustworthy-AI-Group/TransferAttack) for research ideas. Choose a recent paper and read its method and experimental setup. TransferAttack targets image classification and uses PyTorch; our face verification pipeline uses TensorFlow, so its code may need adaptation. The paper's original code, if available, can help you understand the method.
2. Check the [public attack catalog](https://github.com/cssanchit/face-recognition-transfer-attacks#attack-catalog), its [attack folders](https://github.com/cssanchit/face-recognition-transfer-attacks/tree/main/attacks), and the attack registry in `core/transfer_attack_core.py`. Many methods have already been contributed by earlier students. Check related names and variants as well as the exact name. A documented but incomplete method is not automatically a new contribution.
3. Choose a method that is not already implemented in the public repository. Write down the paper link, the method name, what it does, and which existing implementations you checked.
4. Open an issue in the [learning repository](https://github.com/cssanchit/Intern-Project-Trustworthy-AI-Face-Verification/issues) describing your choice. The maintainer can identify overlap or suggest changes. You can continue reading and planning while waiting for feedback.

## 2. Implement the method

Fork the public attack repository and create a branch for your work. Read its [usage guide](https://github.com/cssanchit/face-recognition-transfer-attacks/blob/main/docs/usage.md). Adapt the paper's method to the repository's face verification pipeline, and document how to select and run it. Give credit to the paper authors and any code you use. Explain what you changed for face verification and any differences from the paper.

Start with a few approved image pairs. Check that the output files are created, the image range is correct, and the perturbations stay within the chosen budget. Record errors or failed pairs. Then run the full 20-pair sample from the previous step. If you use FaceSM, identify it as the **objective** and report its settings separately from the attack method.

## 3. Compare your results

Start with five **invented** pairs. Both methods lead to three incorrect verification decisions. Before reading on, find the pairs where they disagree.

![Methods A and B both have errors on pairs 1 and 2. Only A has an error on 3 and only B on 4. Both are correct on 5.](../assets/basics/paired-review.svg)

This is a **paired comparison**. Each method sees the same examples. Here one error disappears on pair 3 and another appears on pair 4, so the total stays at 60%. In your private notes, count how often only A, only B, both or neither produced an error. Those four counts should add up to the number of complete pairs. Share only aggregate counts.

Use the same 20 pairs from the private dataset package in [the previous lesson](3-facesm-reproduction.md), Facenet512 attacker and evaluator, preprocessing, dataset thresholds, attack goals and objective settings as the [reference results](reference-results.md), when your method supports them. Record and explain any necessary differences.

Run your method and at least one existing attack under the **same settings and on the same pairs**. Use a separate output directory for each run. The previous reference table is useful context; label your newly generated baseline results separately.

The previous lesson's evaluation and summary helpers are written for its four named attacks. They do **not** automatically evaluate a new attack. Add or provide code that evaluates your new output against the same reference image and produces clean and adversarial similarities for each row. Calculate the threshold-based breach and impact using the rules in the previous lesson. Check that all 20 distinct row IDs are present and that each output belongs to the correct pair; report missing scores as failures. Include your evaluation and summary code with the contribution so the maintainer can repeat the calculation.

For each method, report:

- The number of pairs requested, images generated, valid pairs evaluated and failures.
- Breach counts and rates overall, separately for impersonation and dodging, and separately for LFW and VGGFace2. Include the number of pairs used in each rate.
- Mean impact, perturbation norm and budget. Use the definitions in [Run face verification attacks](3-facesm-reproduction.md).
- The repository commit, exact commands, software versions, model names, thresholds, objective, attack settings, any random seed and approximate runtime.

The 20-pair experiment uses the same model for generation and evaluation. It is a small reproducibility check; it does not by itself measure transfer or prove that a method is generally better. If you also evaluate on a different victim model, identify that model, use its matching dataset thresholds, and compare all methods under the same protocol. Discuss a larger reference evaluation with the maintainer.

This small sample cannot establish that a method is generally better. Do not change the sample or thresholds just to improve the result. A clear, reproducible implementation and an honest comparison are useful even when the new method does not score higher; discuss further evaluation with the maintainer.

## 4. Share your work for review

Prepare a short report with the paper link, your implementation and adaptation, a results table, any failures, and the steps needed to repeat your work. Explain what the results show and their limits, including any cases where your method did not improve the matched baseline.

**Before your first push**, review the files and changes in every commit on your branch. A public fork and a draft pull request are both visible to others.

| Include in the public contribution | Keep in your private workspace |
|---|---|
| Code, paper credit, setup notes and commands with placeholder paths | Credentials, private paths, student IDs and Drive links |
| Aggregate counts, rates, averages and limitations | The archive, `pairs-20.csv`, filenames, row IDs and per-pair scores |
| A short summary of the comparison | Face images, generated images, raw logs and the full Lesson 3 PDF |

Push the reviewed branch to your fork. Open a **draft pull request** against the [public toolkit](https://github.com/cssanchit/face-recognition-transfer-attacks), link the proposal issue and explain how to reproduce the aggregate table. Share any requested private material only through the agreed private channel.

The maintainer will review attribution, code and results and independently check the comparison on approved data. Respond to the review comments. The maintainers decide whether to merge the contribution.
