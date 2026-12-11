# Milestone 2: Understand adversarial attacks

**Goal:** Explain attack goals, perturbations and transfer, and distinguish an attack result from a model evaluation. No dataset or GPU is required.

## Learn

An adversarial example is an input deliberately modified to affect a model's output. A perturbation budget limits how much the input may change; the meaning of the budget depends on the image scale and norm. In face verification, an impersonation attack attempts to make different identities match. A dodging attack attempts to make two images of the same identity fail to match.

A surrogate is the model used to generate an attack. A victim is the model used to evaluate it. When the victim is different and has not been used for attack generation, a successful attack can demonstrate cross-model transfer. Testing on the same model measures a different setting.

FaceSM combines mirror-fused embeddings with a source-separation term. The [attack code repository](https://github.com/cssanchit/face-recognition-transfer-attacks) contains the existing implementations used in the next milestone.

## Do

1. Describe impersonation and dodging using the threshold rule from Milestone 1. State which side of the threshold counts as a breach for each goal.
2. Draw an attack pipeline showing a source image, reference image, surrogate, perturbation and victim. Label which image is modified.
3. Explain the difference between same-model evaluation and cross-model transfer. Explain why a high same-model breach rate alone cannot establish transfer.
4. Read the FaceSM overview in the linked repository. Explain mirror fusion and source separation in two or three sentences each.
5. Write a one-page summary and complete [Quiz 2](../quizzes/2-adversarial-attacks.md). Review its explanations before continuing.

**Done when:** Your explanations distinguish the two attack goals, the two evaluation settings and the role of the perturbation budget.
