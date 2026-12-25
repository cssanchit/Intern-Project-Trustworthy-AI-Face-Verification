# Understand face verification

Your phone asks for a PIN even though the face on the screen is yours. Where could the check have gone wrong? Follow two photos through the system, calculate a match score and see how the same score can lead to two decisions. You can do this on paper or in a blank Python cell without a dataset or GPU.

## Key terms

- **Embedding** — a list of numbers a model produces from one face image.
- **Cosine similarity** — a comparison of the directions of two embeddings. A higher score means greater similarity here.
- **Threshold** — the minimum score that counts as a match. A score exactly at the threshold passes.
- **False accept rate (FAR)** — different-person pairs accepted, divided by all different-person pairs.
- **False reject rate (FRR)** — same-person pairs rejected, divided by all same-person pairs. In this exercise every pair gets a score, so this equals the false non-match rate (FNMR).
- **Genuine accept rate (GAR)** — same-person pairs accepted, divided by all same-person pairs.

## 1. Verification and identification

Face recognition uses a facial image to compare identities. In **verification (1:1)**, a person claims an identity and the system compares their image with that identity's reference. In **identification (1:N)**, the system searches among many enrolled identities. This project focuses on verification.

A **genuine pair** contains two images of the same person. An **impostor pair** contains images of different people. These are ground-truth labels; a model's match decision can be wrong.

### See the difference

| Verification: one-to-one | Identification: one-to-many |
|---|---|
| ![A person verifies their identity with a phone](../assets/basics/verification.png) | ![A search compares a face against a database](../assets/basics/identification.png) |

*Illustrations from the original Basics material; illustration credit shown in the images: Natasha Hanacek/NIST.*

## 2. From images to a decision

1. **Detection:** locate the face in each image. A detector may fail or find the wrong face.
2. **Alignment and cropping:** use landmarks such as eye positions to place faces in a more consistent orientation. Poor alignment can change the comparison.
3. **Feature extraction:** a model such as FaceNet or ArcFace converts each crop into an embedding: a vector of numbers representing facial features. Different models can produce different embeddings.
4. **Matching:** compare the two embeddings. Cosine similarity measures their directional agreement; higher scores indicate a closer match in this lesson. With threshold `t`, accept when `similarity >= t`, otherwise reject. Some systems use distances instead, where the direction of the rule is reversed.

```mermaid
flowchart TD
 A["Photo A"] --> AA["Detect, align and crop"]
 B["Photo B"] --> BB["Detect, align and crop"]
 AA --> EA["Embedding A"]
 BB --> EB["Embedding B"]
 EA --> S["Cosine similarity"]
 EB --> S
 S --> Q{"Score ≥ threshold?"}
 Q -->|Yes| Y["Accept the match"]
 Q -->|No| N["Reject the match"]
```

### Follow one pair by hand

Suppose the same model turns two photos into the short example vectors `A = (1, 0)` and `B = (3, 4)`. Real embeddings usually have many more components.

1. Multiply corresponding components and add them. The dot product is `1 × 3 + 0 × 4 = 3`.
2. Compute the lengths. A has length 1 and B has length `√(3² + 4²) = 5`.
3. Divide the dot product by the product of the lengths. The cosine similarity is `3 / (1 × 5) = 0.60`.

![Vector B has length 5 and extends 3 units along A, so the cosine is 0.60.](../assets/basics/cosine-angle.svg)

Imagine stretching B to (6, 8). Its length doubles to 10 and the dot product doubles to 6. Their ratio stays at 0.60 because the angle stays the same. For nonzero vectors, [cosine similarity](https://en.wikipedia.org/wiki/Cosine_similarity) ranges from −1 for opposite directions to +1 for the same direction. A score of 0.60 does **not** mean a 60% chance that the faces belong to the same person.

**Predict the decision.** What happens at thresholds 0.60 and 0.61? Does changing the threshold change either embedding?

<details>
<summary>Check your answer</summary>

At 0.60 the pair passes because equality counts. At 0.61 it fails. The embeddings and score stay fixed. To know whether either decision was correct, you still need the true identity label.

</details>

## 3. Read score distributions

A model produces many scores across a dataset. The genuine and impostor distributions can overlap: an unusual genuine pair may score low, and a similar-looking impostor pair may score high. A threshold turns each score into a decision, so its position controls the trade-off between the two error types.

![Illustrative distribution of genuine-pair similarities](../assets/basics/genuine-scores.png)

*Example genuine-pair scores from the original Basics material; these are illustrative data, not universal cutoffs.*

![Illustrative overlap between genuine and impostor scores](../assets/basics/impostor-scores.png)

*The overlapping regions show why no threshold necessarily separates every pair.*

## 4. Measure mistakes

A **false accept** occurs when an impostor pair is accepted; a **false reject** occurs when a genuine pair is rejected. For a specified dataset and threshold:

- **FAR** = false accepts / all impostor comparisons.
- **GAR** = genuine accepts / all genuine comparisons.
- **FNMR** = false rejects / all genuine comparisons = `1 - GAR` for the same comparisons and decision rule.

Example: among 100 impostor pairs, 2 are accepted, so FAR is 2%. Among 80 genuine pairs, 76 are accepted, so GAR is 95% and FNMR is 5%. A higher similarity threshold generally reduces false accepts and increases false rejects; actual rates depend on the scores. Compare models only with a clearly specified dataset, threshold selection procedure and operating point. Check performance across datasets rather than assuming one dataset represents every condition.

![Illustration of false acceptance rate](../assets/basics/far.png)

*FAR measures the fraction of impostor comparisons that are incorrectly accepted.*

![Illustration of genuine acceptance rate](../assets/basics/gar.png)

*GAR measures the fraction of genuine comparisons accepted. These charts illustrate a particular model and dataset.*

## 5. Practice and checkpoint

1. Draw the pipeline above and explain what each stage outputs.
2. Genuine pairs A and B score 0.38 and 0.60 respectively. Impostor pairs C and D score 0.30 and 0.50 respectively. At threshold 0.40, write “accept” or “reject” for each pair. Circle each decision that is wrong for the given identity label.
3. Using the four decisions, calculate FAR, GAR and FNMR. Explain what happens to each pair if the threshold changes to 0.55.
4. In a short paragraph explain one cause of error and why a single score is not proof of identity.

<details>
<summary>Check your decisions and move the threshold in Python</summary>

![At 0.40, genuine A is rejected and impostor D is accepted. B and C are correct.](../assets/basics/pair-cutoff.svg)

Imagine sliding the purple line to the right. D moves to the reject side once the threshold passes 0.50. A was already rejected. Neither score changes.

Run this in a blank Python 3 cell. Each group has two pairs, so one mistake changes its error rate by 50 percentage points.

```python
genuine = [0.38, 0.60]   # A, B
impostor = [0.30, 0.50]  # C, D
for threshold in (0.40, 0.55):
    far = sum(s >= threshold for s in impostor) / len(impostor)
    gar = sum(s >= threshold for s in genuine) / len(genuine)
    print(f"{threshold:.2f}  FAR {far:.0%}  GAR {gar:.0%}  FNMR {1-gar:.0%}")
```

At 0.40 all three rates are 50%. At 0.55 FAR falls to zero, while GAR and FNMR stay at 50%. Only B passes.

</details>

### Which threshold would you choose?

Keep the same four pairs. Suppose you are reviewing a phone unlock system. A wrong match lets someone else in. A missed match makes the owner enter a PIN. Compare the two thresholds above with a third option, 0.35.

1. Predict which decision will change when you lower the threshold from 0.40 to 0.35. Check all four scores.
2. Recommend a threshold for this example. Give the number of false accepts and false rejects, and explain the cost you prioritised.
3. Name one new condition you would test before recommending a threshold for real users.

#### Test your choice on new pairs

Write down your chosen threshold and your reason **before opening the new scores**. Treat A–D as your validation set, where you make decisions. Use E–H as a small test set to see how your choice holds up.

<details>
<summary>Reveal the four new pairs</summary>

- Genuine pairs E and F score 0.55 and 0.40.
- Impostor pairs G and H score 0.56 and 0.36.

Apply your original threshold once. Remember that a score equal to the threshold counts as a match. Record which pairs pass and count both kinds of error.

</details>

**Keep in your notes.** Write two sentences comparing your validation and test results. If you now want to change your threshold, explain why you would need fresh pairs to evaluate that change fairly.

<details>
<summary>Check your reasoning</summary>

| Threshold | Accepted pairs | False accepts | False rejects | Correct |
|---|---|---|---|---|
| 0.35 | A, B, D | D | None | 3/4 |
| 0.40 | B, D | D | A | 2/4 |
| 0.55 | B | None | A | 3/4 |

Lowering the threshold from 0.40 to 0.35 changes only A. At 0.35 and 0.55, accuracy is the same, but the mistakes have different costs.

**Example recommendation.** I would choose 0.55 for this exercise because preventing an incorrect unlock matters more to me than an extra PIN prompt. I would test the same rule in low light to see whether more owners are rejected.

**Test results.** Read the row for the threshold you chose.

| Threshold | Accepted pairs | False accepts | False rejects |
|---|---|---|---|
| 0.35 | E, F, G, H | G, H | None |
| 0.40 | E, F, G | G | None |
| 0.55 | E, G | G | F |

If you adjusted the threshold after seeing E–H, those pairs would have influenced your choice. They would then be part of your validation data.

With only two pairs of each type, one error changes the corresponding rate by 50 percentage points. Choose a real threshold on a larger validation sample and evaluate it on a separate test set.

</details>

For extra practice, try the [face verification questions](../quizzes/1-face-verification.md). Continue to [lesson 2](2-adversarial-attacks.md) and its worksheet before submitting Quiz 1, which covers both lessons.
