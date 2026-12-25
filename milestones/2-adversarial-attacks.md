# Understand adversarial attacks

**Goal:** Understand how an adversarial example is constructed, try the Fast Gradient Sign Method (FGSM) on a numerical example, and connect it to face verification. You can run the numerical example in a blank Python 3 notebook in Colab. The worksheet then downloads a sample image and a pretrained classifier. A CPU runtime is sufficient for both exercises.

## 1. What is an adversarial example?

A model can change its decision when its input is deliberately modified. An **adversarial example** is an input plus an intentionally chosen perturbation. A small numerical change is not automatically imperceptible to every person; visibility depends on the image, scale and perturbation.

A **white-box** attacker has access to the model and gradients. A **black-box** attacker has restricted access. A transfer attack uses a surrogate model to generate examples and then evaluates them on a different victim. A query-based attack instead uses responses from the target to guide its changes; SimBA is one example. Access assumptions must be stated when interpreting results.

## 2. FGSM: use backpropagation to change the image

### Start with familiar model training

Imagine a classifier that should recognize a dog. It receives an image, produces a prediction, and a **loss function** measures how different that prediction is from the correct label. During training, backpropagation computes how the loss changes with each model weight. An optimizer uses those gradients to adjust the weights, usually to **reduce** the loss. The training image is treated as fixed.

```text
Training: image → model → prediction → loss
                       ← backpropagation ←
          keep image fixed; update model weights to reduce loss
```

### Now keep the model fixed and ask about the input

With FGSM, the trained model's weights stay fixed. We run the image through the model and use backpropagation to calculate the gradient of the loss **with respect to the input image**. This gradient tells us how a small increase or decrease in each input component would locally affect the loss. We use it to change the image, not to train the model.

```text
FGSM:     image → fixed model → prediction → loss
             ← backpropagate to the input ←
          keep weights fixed; change image to increase loss
```

An image is a grid of pixels; a colour pixel typically has red, green and blue components. The input gradient has a value for each of these components. For an **untargeted classification** example, we want to increase the loss for the correct label. If a component's gradient is positive, increasing that component locally increases the loss; if it is negative, decreasing the component locally increases the loss. A zero gradient gives no step for that component. These are local directions, not a guarantee that the model's final prediction will change.

### How much may a pixel change?

We do not want to change the image without a limit. **Epsilon** (`ε`) sets the maximum allowed absolute change for each pixel component, measured on the model's input scale. This is an **L∞ (L-infinity) budget**. FGSM takes the *sign* of each gradient value, keeping only `+1`, `−1`, or `0`, and takes one step of size `ε` in that direction. It uses the direction, not the gradient's magnitude.

There are two distinct limits:

1. **Perturbation budget:** each component of the adversarial image must stay within `ε` of its original value.
2. **Valid input range:** the final component must also stay in the model's allowed range. For an image scaled to `[0, 1]`, clip a value above 1 to 1 and a value below 0 to 0. This can make the actual change smaller than `ε`.

For example, if a component starts at `0.99`, its gradient is positive, and `ε = 0.05`, the proposed value is `1.04`. Clipping produces `1.00`, so the actual change is `0.01`. The other components still have their own maximum change of `0.05`.

### Put the steps together

1. Choose an image and its correct label; keep the trained model's weights fixed.
2. Run a forward pass and calculate the classification loss.
3. Backpropagate to find the gradient of the loss with respect to the input image.
4. Add `ε × sign(gradient)` to the original image, then clip to the valid input range.
5. Run the changed image through the model and compare its prediction with the original. Report what happened, even if the prediction did not change.

For input values in `[0, 1]`, the untargeted classification step is:

```text
x_adv = clip(x + epsilon * sign(gradient_x loss(model(x), true_label)), 0, 1)
```

`x` is the original image and `x_adv` is the resulting image. This formula takes **one** step; iterative methods such as PGD take several steps and enforce a perturbation budget. Always state the input scale: the same numeric epsilon has a different meaning in `[0, 1]` and `[-1, 1]`. The TensorFlow worksheet uses `[-1, 1]`.

A **targeted** attack aims for a particular outcome, so its loss and direction must match that goal; do not assume the plus sign above applies to every objective. Face verification compares embeddings and thresholds rather than assigning a fixed classification label, so its attack objective and evaluation differ from this example.

## 3. Work through a numerical example

Take three input values `[0.20, 0.80, 0.99]`. With gradient `[2.0, −0.5, 3.0]`, the signs tell us to move up, down and up. Predict which component will move the least when the step size is 0.05.

![The third component starts at 0.99 and stops at 1.00, moving just 0.01. The first two move by 0.05 each.](../assets/basics/clip-example.svg)

The third component has the largest gradient magnitude, yet it moves the least because it is near the upper limit. The worksheet measures the changes **after clipping**.

Copy the entire block into **one Python code cell** in a blank Colab notebook. Press **Shift + Enter**. This example uses only Python and three numbers.

```python
x = [0.20, 0.80, 0.99]
gradient = [2.0, -0.5, 3.0]
epsilon = 0.05

adv = []
for value, slope in zip(x, gradient):
    # Keep just the direction. A zero slope leaves the component unchanged.
    direction = 1 if slope > 0 else -1 if slope < 0 else 0
    proposed = value + epsilon * direction
    # Clip each proposed value to the valid range for this example.
    adv.append(min(1.0, max(0.0, proposed)))

changes = [abs(after - before) for before, after in zip(x, adv)]
print("adversarial:", [round(v, 2) for v in adv])
print("maximum change:", round(max(changes), 2))
```

You should see `adversarial: [0.25, 0.75, 1.0]` and `maximum change: 0.05`. The last component moves only 0.01. Explain why before trying a different epsilon.

Now compare two ways to describe the same change. **L∞** takes the largest absolute change, 0.05. **L2** measures the length of the whole change vector, just like the embedding length in Lesson 1. Here it is `√(0.05² + 0.05² + 0.01²) ≈ 0.0714`. L2 can exceed epsilon even when every component stays within budget.

Try this in the same cell after the previous code. Compare the result with a change to just one component.

```python
for delta in (changes, [0.05, 0, 0]):
    print("L∞", round(max(map(abs, delta)), 4),
          "L2", round(sum(d*d for d in delta)**0.5, 4))
```

Both have L∞ of 0.05. Only the second has L2 of 0.05. Neither number tells you whether the predicted label changed.

## 4. Apply the idea to verification

For `similarity >= threshold` as the match rule:

- **Impersonation:** a different-identity pair breaches when its adversarial similarity is at least the threshold.
- **Dodging:** a same-identity pair breaches when its adversarial similarity is below the threshold.

The attacker modifies the source image, and the reference remains fixed. Evaluate the resulting score with the specified victim and dataset threshold. A high same-model breach rate does not establish transfer to a different victim. A meaningful comparison also records the pair set, model, preprocessing, budget and failures.

FaceSM combines mirror-fused embeddings and source separation. Read the overview in the [attack repository](https://github.com/cssanchit/face-recognition-transfer-attacks): mirror fusion combines the original and horizontally flipped views; source separation adds a term involving the original source embedding. The next lesson uses existing attack implementations with the FaceSM objective.

### Read the decision before and after

Use a threshold of **0.40** for these invented scores. Read each row from left to right.

| True identity | Original score | Changed score | Outcome |
|---|---|---|---|
| Same person | 0.65 → accept | 0.35 → reject | False reject (dodging) |
| Different people | 0.30 → reject | 0.45 → accept | False accept (impersonation) |
| Different people | 0.30 → reject | 0.39 → reject | Still correct |

**Check yourself.** The last score rose by 0.09. Why did the decision stay the same? What if the final score were exactly 0.40?

![Illustration of a transfer attack from a source model to a different target model](../assets/basics/transfer-attack.png)

*Transfer illustration from the original Basics material: an example is generated on a source model and evaluated on another model.*

## 5. Practical worksheet

Complete the [FGSM practical worksheet](fgsm-worksheet.md) using the TensorFlow tutorial. You will run a real pretrained classifier, compare four epsilon values, and record the perturbation norms.

## 6. Practice and checkpoint

1. Run the numerical example. Change epsilon to `0.02`, predict the output first, and verify the maximum change.
2. Explain why clipping is needed and why the perturbation budget must specify the pixel scale.
3. Draw source → surrogate → perturbed source → victim comparison with a fixed reference. Explain same-model versus cross-model evaluation.
4. Explain impersonation and dodging using the threshold rule, then describe mirror fusion and source separation in your own words.

**Check your calculation.** With epsilon 0.02, the output is `[0.22, 0.78, 1.0]` and the maximum change is 0.02.

**Quiz 1 covers Lessons 1 and 2.** Once you’ve finished the worksheet, open [Quiz 1 · Face verification and FGSM](https://forms.gle/WAP1PsQSv51t5KHu5). Sign in with your Google account. The form records your verified email and answers. Submit once, then return here.

[Continue to Lesson 3 · Request dataset access →](3-facesm-reproduction.md)
