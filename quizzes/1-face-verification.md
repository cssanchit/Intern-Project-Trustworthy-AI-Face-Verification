# Quiz 1: Face verification

Choose one answer for each question, then expand the answer key and explain any mistake in your notes. This quiz is self-graded and does not submit responses.

1. What does verification compare? A. One claimed identity with a reference B. A face with every identity in a database C. Two image filenames
2. What is an embedding? A. A decision threshold B. A vector representation of a face C. A person's name
3. With the rule `similarity >= 0.40`, what happens at 0.40? A. Accept B. Reject C. Impossible to decide
4. A genuine pair contains: A. Different identities B. Two images of the same identity C. Any two images
5. If a similarity acceptance threshold rises, which generally becomes more likely? A. False rejects B. False accepts C. Both are guaranteed to decrease

<details><summary>Answer key and explanations</summary>

1. **A.** Verification checks a claimed match; identification searches a collection.
2. **B.** A model maps an image to a numerical representation for comparison.
3. **A.** Equality is included by the specified `>=` rule.
4. **B.** Genuine pairs are same-identity pairs.
5. **A.** A stricter threshold can reject more genuine pairs; the exact rates depend on the score distributions.

</details>

Return to [Milestone 1](../milestones/1-face-verification.md) or continue to [Milestone 2](../milestones/2-adversarial-attacks.md).
