# Design, evaluate and contribute a new attack

## Goal

Choose an adversarial attack or transfer improvement that has not already been implemented in the [public face recognition attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks), adapt it to face verification, and produce results the maintainers can reproduce. If the method and results pass review, the maintainers may accept the contribution into that repository.

Complete the first three lessons and Quiz 2 before starting. Keep the approved face data, generated faces, private links and identity documents out of public issues and repositories.

## 1. Choose a method

1. Browse [TransferAttack](https://github.com/Trustworthy-AI-Group/TransferAttack) for ideas and read the original paper or source for a candidate method.
2. Check the [public repository's attack catalog](https://github.com/cssanchit/face-recognition-transfer-attacks#attack-catalog), its [attack folders](https://github.com/cssanchit/face-recognition-transfer-attacks/tree/main/attacks), and the attack registry in `core/transfer_attack_core.py`. Previous students have already contributed many methods. Check aliases, variants and adaptations, not just the method name. A method described in a folder may be incomplete or not runnable; do not present it as a new contribution solely for that reason.
3. Pick a method not already implemented there. Write its paper link, proposed attack name, main idea, why it may transfer, and what you checked. Explain any meaningful difference if it resembles an existing method.
4. Open an issue in the [learning repository](https://github.com/cssanchit/face-verification-learning/issues) with your proposal and links. Do not include private data or credentials. The maintainer can flag duplication or feasibility concerns before you spend time implementing it. Continue reading and planning while waiting for feedback.

## 2. Implement and document

Fork the public attack repository into your GitHub account and create a branch. Implement the method in the shared face verification pipeline, preserving existing attribution and following its contribution instructions. Explain how the original method was adapted from its source task, the loss direction for impersonation and dodging, perturbation norm and budget, image scaling, number of steps, any randomness, dependencies and configuration. FaceSM is an objective, not an attack; if you use it, state the objective and source weight separately from the attack method.

First run a small smoke check on a few authorized pairs. Check that output files are created, inputs are in the expected range, and perturbations obey the stated budget in the correct scale. Record failures rather than silently dropping them. Do not publish the images or private paths.

## 3. Produce comparable results

Start with the exact [20-pair reference sample](pairs-20.csv) used in the previous lesson. Use the same attacker, victim, preprocessing, dataset-specific thresholds, attack goals and FaceSM settings as the [reference run](reference-results.md), unless the method requires a different setting. Record every difference and explain why. Run your method and at least one existing attack with the **same configuration and pair set**; use the previous four reference rates as context, and report any fresh baseline run separately. The 20-pair figures are same-model results and cannot establish transfer.

For each attack report:

- Total requested pairs, generated outputs, valid evaluated pairs and failures; explain missing or failed cases.
- Breach counts and rates separately for impersonation and dodging, and for each dataset, as well as the overall result. Give numerators and denominators. Use `similarity >= threshold` for an impersonation breach and `similarity < threshold` for a dodging breach.
- Mean impact using the formula in [Run face verification attacks](3-facesm-reproduction.md), and the perturbation norm and budget. Include the code to derive your numbers from the recorded scores.
- Attacker and victim, pair list version, thresholds, image preprocessing, attack settings, objective, random seeds if applicable, runtime, software environment and exact commands.

If you want to claim **cross-model transfer**, evaluate the same generated examples on at least one different victim model using that victim's matching dataset thresholds. Report the attacker–victim pair and all settings, and compare methods under the same protocol. Do not call a same-model result transfer. Coordinate with the maintainer before using a larger reference set or proposing a broader benchmark; do not imply that 20 pairs establish general superiority.

## 4. Submit for review

Prepare a concise report and a reproducibility package:

1. A table comparing your method with the matched baseline, with counts, rates, impact and failures, broken down as above. Describe strengths, limitations and any unexpected result; do not claim an improvement without a matched comparison.
2. Source/paper attribution, a plain-language explanation of the method and face-verification adaptation, and a list of related methods already checked.
3. Code, configuration, dependency versions, commit IDs and commands to regenerate and evaluate results. Provide non-sensitive aggregate tables and, where permitted, a paths or score manifest with private paths removed. Make raw data and any face images available **privately** only when the maintainer asks.
4. Open a **draft pull request** from your fork to the public attack repository. Link your proposal issue and report, summarize the results and disclose limitations. Never include the dataset, generated faces, student IDs, tokens, or private links in the pull request.

The maintainer will inspect the method, check duplication and attribution, review the code, and independently reproduce the results with authorized data. Address review feedback and provide any requested private artifacts. A promising result is an invitation to review, not a guarantee of acceptance. The maintainers decide whether to merge the pull request into the public repository after verification.
