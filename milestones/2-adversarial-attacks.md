# Understand adversarial attacks

**Goal:** Understand how an adversarial example is constructed, run a small numerical FGSM exercise, and connect it to face verification. This milestone needs Python 3 but no dataset, model download or GPU.

## 1. What is an adversarial example?

A model can change its decision when its input is deliberately modified. An **adversarial example** is an input plus an intentionally chosen perturbation. A small numerical change is not automatically imperceptible to every person; visibility depends on the image, scale and perturbation.

A **white-box** attacker has access to the model and gradients. A **black-box** attacker has restricted access. A transfer attack uses a surrogate model to generate examples and then evaluates them on a different victim. A query-based attack instead uses responses from the target to guide its changes; SimBA is one example. Access assumptions must be stated when interpreting results.

## 2. FGSM, one step at a time

The Fast Gradient Sign Method (FGSM) uses the gradient of a loss with respect to the input. In a common **untargeted classification** formulation, it increases the loss for the true label:

```text
x_adv = clip(x + epsilon * sign(gradient_x loss(model(x), true_label)), 0, 1)
```

Here `x` is an image with pixels in `[0,1]`; the gradient tells us which direction changes the loss locally; `sign` keeps only each component's positive or negative direction; and `epsilon` controls the largest permitted change per pixel in the L-infinity norm. Clipping keeps pixel values valid. FGSM takes one gradient step; iterative methods such as PGD use multiple steps and enforce a perturbation constraint. A different input scale requires a correspondingly scaled epsilon.

**Targeted** attacks aim for a specific target and must use a loss direction consistent with that objective. Do not assume the plus sign above applies to every objective. Face verification uses similarity scores and thresholds, not a fixed classification label, so it needs a verification-specific objective and evaluation.

## 3. Work through a numerical example

Suppose `x = [0.20, 0.80, 0.99]`, the input gradient is `[2.0, -0.5, 3.0]`, and `epsilon = 0.05`. Its sign is `[1, -1, 1]`. Add the signed step to obtain `[0.25, 0.75, 1.04]`; clip to `[0,1]` to get **`[0.25, 0.75, 1.00]`**. The largest absolute change is 0.05. This illustrates the arithmetic; the numbers are not a face model or proof of an attack.

Run the example:

```bash
python - <<'PY'
x = [0.20, 0.80, 0.99]
gradient = [2.0, -0.5, 3.0]
epsilon = 0.05
adv = [min(1.0, max(0.0, a + epsilon * (1 if g > 0 else -1 if g < 0 else 0))) for a, g in zip(x, gradient)]
print('adversarial:', [round(v, 2) for v in adv])
print('maximum change:', round(max(abs(a-b) for a, b in zip(x, adv)), 2))
PY
```

Expected: `adversarial: [0.25, 0.75, 1.0]` and `maximum change: 0.05`. The command uses a Unix-style shell. On Windows, run the Python statements inside a Python interpreter instead.

## 4. Apply the idea to verification

For `similarity >= threshold` as the match rule:

- **Impersonation:** a different-identity pair breaches when its adversarial similarity is at least the threshold.
- **Dodging:** a same-identity pair breaches when its adversarial similarity is below the threshold.

The attacker modifies the source image, and the reference remains fixed. Evaluate the resulting score with the specified victim and dataset threshold. A high same-model breach rate does not establish transfer to a different victim. A meaningful comparison also records the pair set, model, preprocessing, budget and failures.

FaceSM combines mirror-fused embeddings and source separation. Read the overview in the [attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks): mirror fusion combines the original and horizontally flipped views; source separation adds a term involving the original source embedding. The next lesson uses existing attack implementations with the FaceSM objective.

![Illustration of dodging and impersonation](../assets/basics/attack-goals.png)

*The original Basics illustration contrasts dodging and impersonation. A specific experiment must define the source, reference and matching threshold.*

![Illustration of a transfer attack from a source model to a different target model](../assets/basics/transfer-attack.png)

*Transfer illustration from the original Basics material: an example is generated on a source model and evaluated on another model.*

## 5. Practical worksheet

Complete the [FGSM practical worksheet](fgsm-worksheet.md) using the TensorFlow tutorial. You will run a real pretrained classifier, compare four epsilon values, and record the perturbation norms.

## 6. Practice and checkpoint

1. Run the numerical example. Change epsilon to `0.02`, predict the output first, and verify the maximum change.
2. Explain why clipping is needed and why the perturbation budget must specify the pixel scale.
3. Draw source → surrogate → perturbed source → victim comparison with a fixed reference. Explain same-model versus cross-model evaluation.
4. Explain impersonation and dodging using the threshold rule, then describe mirror fusion and source separation in your own words.
5. Complete [Quiz 1](https://forms.gle/WAP1PsQSv51t5KHu5) after the worksheet. Submit the form to record your response, then continue to [Run face verification attacks](3-facesm-reproduction.md).

**Checkpoint:** With epsilon 0.02, the output is `[0.22, 0.78, 1.0]` and the maximum change is 0.02.
