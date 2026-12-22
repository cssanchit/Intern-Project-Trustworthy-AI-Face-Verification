# Practice questions on face verification

Choose one answer for each question, then expand the answer key and explain any mistake in your notes. Use this page for optional self-study.

1. What does verification compare? A. One claimed identity with a reference B. A face with every identity in a database C. Two image filenames
2. What is an embedding? A. A decision threshold B. A vector representation of a face C. A person's name
3. With the rule `similarity >= 0.40`, what happens at 0.40? A. Accept B. Reject C. Impossible to decide
4. A genuine pair contains: A. Different identities B. Two images of the same identity C. Any two images
5. If a similarity acceptance threshold rises, which generally becomes more likely? A. False rejects B. False accepts C. Both are guaranteed to decrease
6. If 2 of 100 impostor pairs are accepted, what is FAR? A. 2% B. 20% C. 98%
7. If 76 of 80 genuine pairs are accepted, what is FNMR? A. 5% B. 76% C. 95%

<details><summary>Answer key and explanations</summary>

1. **A.** Verification checks a claimed match; identification searches a collection.
2. **B.** A model maps an image to a numerical representation for comparison.
3. **A.** Equality is included by the specified `>=` rule.
4. **B.** Genuine pairs are same-identity pairs.
5. **A.** A stricter threshold can reject more genuine pairs; the exact rates depend on the score distributions.
6. **A.** FAR is false accepts divided by impostor comparisons: 2 / 100.
7. **A.** Four genuine pairs are rejected, so FNMR is 4 / 80.

</details>

After lesson 1, continue to [lesson 2](../milestones/2-adversarial-attacks.md) and finish its [worksheet](../milestones/fgsm-worksheet.md). Then return to the [Lesson 2 checkpoint for Quiz 1](../milestones/2-adversarial-attacks.md#6-practice-and-checkpoint).
