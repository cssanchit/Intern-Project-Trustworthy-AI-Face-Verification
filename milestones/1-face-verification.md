# Milestone 1: Understand face verification

**Goal:** Explain how a system decides whether two face images belong to the same person. No dataset or GPU is required.

## Learn

A verification system compares a claimed identity with a reference image. It typically detects a face, aligns and crops it, converts the crop into an embedding (a vector of numbers), and compares the two embeddings using a similarity score. It accepts a match when the score meets a chosen threshold. Verification is a one-to-one comparison; identification searches among multiple identities.

## Do

1. Draw the pipeline from two input images to the final match or non-match decision. Label detection, alignment, embedding, similarity and threshold.
2. Explain in your own words what a genuine pair and an impostor pair are. Give one example of each without using real people's images.
3. Suppose the match rule is `similarity >= 0.40`. Decide whether scores 0.39, 0.40 and 0.70 are accepted. Explain how changing the threshold can change false accepts and false rejects.
4. Explain why lighting, pose and image quality can change a comparison. Describe one limitation of relying on a single score.
5. Write a one-page summary and complete [Quiz 1](../quizzes/1-face-verification.md). Review the explanations before continuing.

**Done when:** Your diagram, decisions and summary are clear enough for another learner to reproduce your reasoning.
