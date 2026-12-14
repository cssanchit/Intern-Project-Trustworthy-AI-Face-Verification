# Explain your face verification work

Use this guide after completing the relevant lesson. Answer in your own words and refer to your actual notebook or report. You can practise the first two sections without access to the face dataset. If you did not run a later experiment, describe what you learned rather than presenting it as completed work.

Return to the relevant material when you need a refresher: [face verification](1-face-verification.md), [adversarial attacks](2-adversarial-attacks.md), the [FGSM worksheet](fgsm-worksheet.md), or the [face attack experiment](3-facesm-reproduction.md).

## 1 · Explain a verification decision

Draw the path from two images to an accept or reject decision. Identify detection, alignment, embeddings, similarity and the threshold. Explain the difference between a genuine pair and a model's decision.

- At a similarity threshold of 0.40, is a genuine pair scoring 0.38 a false accept or a false reject? What about an impostor pair scoring 0.50?
- If 2 of 100 impostor pairs are accepted and 4 of 80 genuine pairs are rejected, calculate FAR and FNMR. Why are their denominators different?
- What generally happens to false accepts and false rejects when the acceptance threshold increases? Why must a threshold be associated with a model, dataset and evaluation protocol?

**Check:** The genuine pair is a false reject and the impostor pair is a false accept. FAR is 2%; FNMR is 5%. A stricter similarity threshold generally reduces false accepts and increases false rejects for a fixed set of scores.

## 2 · Explain your FGSM practical

Use one row of your own worksheet table to explain the input, model, loss, gradient, epsilon and output. Describe why backpropagation changes the image while the model weights stay fixed. Explain the input scale, clipping, L∞ and L2, and why a changed confidence does not necessarily mean a changed label.

Be ready for: “What would you conclude if epsilon increased but the predicted label stayed the same?” A defensible answer reports the observed confidence and norms, and notes that one image does not establish general robustness.

## 3 · Explain an attack evaluation

If you completed lesson 3, describe the source and reference, impersonation and dodging goals, fixed pairs, Facenet512 model, FaceSM objective, thresholds and one attack. Distinguish the attack method from the objective. Show how one clean and adversarial score leads to a decision using the applicable threshold; use anonymous pair IDs and keep images and file paths private.

Suppose 20 pairs produce 18 final breaches, but only 15 were correctly classified before the attack, of which 13 became breaches. The final breach rate is 18/20 = 90%; the conditional decision-change rate is 13/15 ≈ 86.7%. The remaining five final breaches were already breaches on the clean input. Explain why the two rates answer different questions. Do not treat these illustrative numbers as your results.

Explain why the reference run measures **same-model** behavior, not transfer, and why its 20-pair sample cannot establish general performance. Discuss at least one failure, uncertainty or next test, such as evaluating on another model using an appropriate threshold and the same pairs.

## 4 · Prepare a short project explanation

In about two minutes, cover: the problem, what you personally did, one result with its denominator and settings, what it means, and one limitation or follow-up. If you contributed code, distinguish your changes from existing implementations and explain how another person can reproduce the comparison. Do not imply that a draft contribution was merged or that a result was independently verified unless that happened.

## Mock interview

Show one table from your private report to your supervisor. Answer without reading your notes.

1. Which pairs belong in the denominator for a false accept rate?
2. If two thresholds tie on accuracy, what would make you choose one over the other?
3. Why might the final error count exceed the number of decisions that changed?
4. Why do four perfect reference rates leave the ranking unresolved?

For each answer, point to a number or use the lesson 1 example. Distinguish your own measurements from the supplied reference.
