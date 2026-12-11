# Read a paper and contribute an attack

## Your goal

Choose a recent research paper, implement one attack or transfer-improvement method that is not already in our public repository, and evaluate it on the same face verification sample used in the previous step. Share your code and results for review. If the maintainers can verify the work and consider it suitable, they may include it in the [public attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks).

Complete the first three steps and Quiz 2 before starting.

## 1. Select a research paper

1. Browse [TransferAttack](https://github.com/Trustworthy-AI-Group/TransferAttack) for research ideas. Choose a recent paper and read its method and experimental setup. The paper's original code, if available, can help you understand the method.
2. Check the [public attack catalog](https://github.com/cssanchit/face-recognition-transfer-attacks#attack-catalog), its [attack folders](https://github.com/cssanchit/face-recognition-transfer-attacks/tree/main/attacks), and the attack registry in `core/transfer_attack_core.py`. Many methods have already been contributed by earlier students. Check related names and variants as well as the exact name. A documented but incomplete method is not automatically a new contribution.
3. Choose a method that is not already implemented in the public repository. Write down the paper link, the method name, what it does, and which existing implementations you checked.
4. Open an issue in the [learning repository](https://github.com/cssanchit/face-verification-learning/issues) describing your choice. The maintainer can identify overlap or suggest changes. You can continue reading and planning while waiting for feedback.

## 2. Implement the method

Fork the public attack repository and create a branch for your work. Adapt the paper's method to the repository's face verification pipeline. Give credit to the paper authors and any code you use. Explain what you changed for face verification and any differences from the paper.

Start with a few approved image pairs. Check that the output files are created, the image range is correct, and the perturbations stay within the chosen budget. Record errors or failed pairs. Then run the full 20-pair sample from the previous step. If you use FaceSM, identify it as the **objective** and report its settings separately from the attack method.

## 3. Compare your results

Use the [same 20 pairs](pairs-20.csv), Facenet512 attacker and evaluator, preprocessing, dataset thresholds, attack goals and objective settings as the [reference results](reference-results.md), when your method supports them. Record and explain any necessary differences.

Run your method and at least one existing attack under the **same settings and on the same pairs**. The previous reference table is useful context; label your newly generated baseline results separately. For each method, report:

- The number of pairs requested, images generated, valid pairs evaluated and failures.
- Breach counts and rates overall, separately for impersonation and dodging, and separately for LFW and CelebA. Include the number of pairs used in each rate.
- Mean impact, perturbation norm and budget. Use the definitions in [Run face verification attacks](3-facesm-reproduction.md).
- The repository commit, exact commands, software versions, model names, thresholds, objective, attack settings, any random seed and approximate runtime.

The 20-pair experiment uses the same model for generation and evaluation. It is a small reproducibility check; it does not by itself measure transfer or prove that a method is generally better. If you also evaluate on a different victim model, identify that model, use its matching dataset thresholds, and compare all methods under the same protocol. Discuss a larger reference evaluation with the maintainer.

## 4. Share your work for review

Prepare a short report with the paper link, your implementation and adaptation, a results table, any failures, and the steps needed to repeat your work. Explain what the results show and their limits, including any cases where your method did not improve the matched baseline.

Open a **draft pull request** from your fork to the public attack repository. Link your proposal issue and report, and describe how to run your code. The maintainer will review the implementation, attribution and results, and independently check the work using the approved data. Respond to feedback and provide any requested files privately. Promising results do not guarantee acceptance; the maintainers decide whether to merge the contribution.

Keep face images, generated images, dataset links, identity documents, tokens and private file paths out of public issues and pull requests. Share any required private artifacts with the maintainer through the agreed private channel.
