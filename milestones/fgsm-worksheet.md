# FGSM practical worksheet

**Goal:** Run the TensorFlow FGSM tutorial and examine how changing the perturbation budget affects an image classifier. This is a classification exercise; it does not measure attacks on face verification.

## Before you start

Read [Understand adversarial attacks](2-adversarial-attacks.md), then open the [TensorFlow FGSM tutorial](https://www.tensorflow.org/tutorials/generative/adversarial_fgsm). Select **Run in Google Colab**, sign in if needed, and save your own copy. A CPU runtime is sufficient. The tutorial downloads the pretrained MobileNetV2 model, its class labels, and a sample image, so internet access is needed. Run the cells in order and record any errors.

The [three-number example](2-adversarial-attacks.md#3-work-through-a-numerical-example) used a scale from 0 to 1. Here the scale runs from −1 to 1, a span of 2. A step of 0.05 covers 2.5% of that span. Keep the worksheet values as given and calculate both norms on this scale.

## Your tasks

1. Run the tutorial cells in order once. Find the cell defining `create_adversarial_pattern`: `tape.watch(input_image)` tells TensorFlow to track the input, and `tape.gradient(loss, input_image)` calculates its gradient. The tutorial sets `pretrained_model.trainable = False`; it does not update model weights. Identify the original predicted label and confidence, the loss used to calculate the input gradient, and the input range used by MobileNetV2. In your own words, explain what the gradient sign and epsilon do.
2. Using the **same image and model**, run FGSM with epsilon values **0, 0.01, 0.05, and 0.1**. Keep the tutorial's input scaling and other settings fixed. Change the `epsilons` list in the final experiment cell; rerun that cell. If a value fails, report the error rather than inventing a result.
3. Complete the table below. Compare each label with the epsilon 0 label. Confidence is the model's top predicted class confidence; do not interpret it as a guarantee that the prediction is correct.

| Epsilon | Predicted label | Confidence (%) | Label changed from epsilon 0? | Observed L∞ | Observed L2 |
|---:|---|---:|---|---:|---:|
| 0 | | | No | | |
| 0.01 | | | | | |
| 0.05 | | | | | |
| 0.1 | | | | | |

4. Show the original image and the results for **at least two nonzero epsilon values**. To calculate both norms for each row, add **one new code cell** after the tutorial cell containing `perturbations = create_adversarial_pattern(image, label)`. Paste the following code and run it once. It measures the difference between the clipped image and the original on the model's `[-1, 1]` scale.

```python
for eps in [0.0, 0.01, 0.05, 0.1]:
    adv = tf.clip_by_value(image + eps * perturbations, -1, 1)
    delta = adv - image
    linf = tf.reduce_max(tf.abs(delta)).numpy()
    l2 = tf.norm(tf.reshape(delta, [-1]), ord=2).numpy()
    print(f'epsilon={eps:.2f}  L-infinity={linf:.6f}  L2={l2:.6f}')
```

L∞ is the largest absolute component change; L2 is the Euclidean norm across all image components. Clipping can make the observed changes smaller than the un-clipped step. The same numeric epsilon has a different meaning on a different input scale.

For epsilon 0, both norms should be zero. For each other row, L∞ should be no greater than epsilon, apart from tiny floating-point rounding. If you see `NameError` for `image` or `perturbations`, run the preceding tutorial cells in order and rerun this cell. Write down the error if a download or runtime step still fails.

5. Explain why predictions or confidence might change, what each norm measures, and one limitation of drawing conclusions from a single image. Report what you observe even if the label stays the same.

## Keep your work

Keep a private copy of your executed notebook and a **1–2 page PDF** containing the table, images, explanation, environment details (Python and TensorFlow versions), and sources. If a mentor requests a review, share your copy privately with that person as a Viewer. Do not include private face images or dataset links in a public issue or pull request.

[Return to Lesson 2 for the checkpoint and Quiz 1 →](2-adversarial-attacks.md#6-practice-and-checkpoint)
