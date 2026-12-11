# Intern Project: Trustworthy AI for Face Verification

![Illustration of the learning journey from face verification to adversarial robustness](assets/project-banner.svg)

**Curious about how a face verification system makes a decision—and how that decision can be challenged?** This open, self-paced project takes you from the basics to hands-on experiments and an optional research contribution. It can be used as a 2–3 month summer or winter project, at a pace that works for you.

[**Start with face verification →**](milestones/1-face-verification.md)

## Why this project matters

Face verification is used to compare a person's face with a reference image. Like other machine learning systems, it can make mistakes, and carefully chosen changes to an image can affect its decisions. Understanding these limitations helps researchers evaluate systems more carefully and develop more reliable technology.

Here you will learn to ask useful questions: What does a similarity score actually mean? How does an adversarial example change a decision? Does an attack work on another model, or only the one used to create it? You'll learn to support your answers with experiments rather than assumptions.

## Your learning path

Follow the steps in order. Each builds on the previous one; you do not need the project dataset for the first two.

### 1 · Understand face verification

Learn how face images become embeddings, how similarity and thresholds lead to a decision, and how to interpret errors. Practice with worked examples and diagrams.

**[Start lesson 1 →](milestones/1-face-verification.md)**

### 2 · Explore adversarial attacks

Learn the ideas behind adversarial examples and FGSM. Run a classifier experiment with different perturbation budgets using the [FGSM worksheet](milestones/fgsm-worksheet.md), then submit [Quiz 1](https://forms.gle/WAP1PsQSv51t5KHu5).

**[Start lesson 2 →](milestones/2-adversarial-attacks.md)**

### 3 · Run face verification attacks

Apply existing attacks to a fixed set of face pairs, calculate similarity and breach rates, and compare your results with a reference run. Request dataset access when you reach this step, then complete [Quiz 2](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform).

**[Start lesson 3 →](milestones/3-facesm-reproduction.md)**

### 4 · Explore a research contribution

Choose a research paper, adapt a method to face verification, and compare it with an existing baseline. Share your code and results through a draft pull request for review. This is an advanced step; a contribution is considered for inclusion after review, and acceptance is not guaranteed.

**[Explore the contribution guide →](milestones/4-contribute-an-attack.md)**

## What you'll take away

- An understanding of face verification, its decisions and common errors.
- A practical FGSM notebook and an explanation of your observations.
- Experience running and reporting a face verification experiment with a clear evaluation protocol.
- A chance to read research, implement an idea and participate in an open-source review.

You don't need to know everything at the start. Work through the examples, record what you observe, and ask questions when you get stuck.

## Before you begin

You should be comfortable with basic Python and reading simple code. Steps 1 and 2 introduce the concepts and use a browser and Google Colab; a Google account and internet connection are needed for the worksheet and quizzes. Step 3 also needs Git, a local Python environment, enough disk space for dependencies and model weights, and approved access to the face crops. A GPU is not required, but the four-attack run can take substantial time on a CPU. Step 4 is an advanced research project: it requires reading a paper, adapting code, running experiments and working with GitHub. Ask for help when needed.

Quiz 1 covers verification and FGSM; Quiz 2 covers the attack experiment and transfer. The Google Forms record responses and collect email addresses for the project maintainer; Quiz 1 uses a signed-in Google account and Quiz 2 asks you to enter an email address. Keep your worksheet, experiment report and outputs privately. The quizzes do not submit your reports automatically. If you are doing this as an internship, agree a private submission method and deadline with the maintainer.

## Getting help

For conceptual or code questions, open a GitHub issue without including private images, dataset links, credentials, or personal information. For dataset access, use the request form linked in step 3. Do not post personal details or dataset links in a public issue.
