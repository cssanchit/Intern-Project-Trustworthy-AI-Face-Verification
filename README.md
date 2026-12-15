# Intern Project: Trustworthy AI for Face Verification

![Face verification and adversarial robustness project overview](assets/project-banner.svg)

This student project introduces face verification and the evaluation of adversarial attacks. It combines foundational lessons, practical experiments, quizzes, and an optional research contribution. The material can be used for a summer or winter internship.

[**Start with face verification →**](milestones/1-face-verification.md)

Interested in language models? Explore the [Generative AI project](https://github.com/cssanchit/Intern-Project-Trustworthy-AI-GenAI).

## Why this project matters

Face verification is used to compare a person's face with a reference image. Like other machine learning systems, it can make mistakes, and carefully chosen changes to an image can affect its decisions. Understanding these limitations helps researchers evaluate systems more carefully and develop more reliable technology.

The exercises cover similarity scores, threshold-based decisions, adversarial perturbations, and the distinction between same-model evaluation and transfer to another model. Students document their methods, results, and limitations.

## Before you begin

Start with basic Python, a browser, internet access and a Google account for Colab and quizzes. You can complete lessons 1 and 2 before requesting any data. For an internship, agree a deadline and a private way to share your notebook and reports with the maintainer. Each quiz records your verified Google account email and your answers.

## Project structure

```mermaid
flowchart TD
 A["1 · Decide if two faces match"] --> B["2 · Explore FGSM on a classifier"]
 B --> C["Quiz 1"]
 C --> R["3 · Request dataset access"]
 R -->|After approval| D["Evaluate verification decisions"]
 D --> E["Private report and Quiz 2"]
 E -.-> F["4 · Optional research contribution"]
```

**For each exercise**, write down what you expect before you run it. Keep one result with its settings. Explain whether it matched your prediction and name one thing the result cannot establish.

[Key terms](milestones/1-face-verification.md#key-terms) · [Sample private report](milestones/report-guide.md) · [Interview practice](milestones/interview-preparation.md)

Work through lessons 1–3 in order. The core project ends with the lesson 3 report and Quiz 2. Lesson 4 is optional.

### 1 · Understand face verification

Learn how face images become embeddings, how similarity and thresholds lead to a decision, and how to interpret errors. Keep your pipeline sketch and threshold calculations in your notes.

**[Start lesson 1 →](milestones/1-face-verification.md)**

### 2 · Study adversarial attacks

Learn the ideas behind adversarial examples and FGSM. Run a classifier experiment with different perturbation budgets using the [FGSM worksheet](milestones/fgsm-worksheet.md), save your executed notebook and 1–2 page worksheet report, then submit [Quiz 1 · Face verification and FGSM](https://forms.gle/WAP1PsQSv51t5KHu5).

**[Start lesson 2 →](milestones/2-adversarial-attacks.md)**

### 3 · Run face verification attacks

Apply existing attacks to a fixed set of face pairs, calculate similarity and breach rates, and compare your results with a reference run. At the start of the lesson, request access to the private dataset. You will also need Git, a local Python environment and disk space for model weights and outputs. You can use a CPU, though the experiment can take substantial time. Once you have finished the experiment, save the private 2–3 page report and complete [Quiz 2](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform).

**[Start lesson 3 →](milestones/3-facesm-reproduction.md)**

### 4 · Research contribution

Choose a research paper, adapt a method to face verification, and compare it with an existing baseline. Submit code and **aggregate results only** in a draft pull request. Keep the dataset, file names and individual scores private. The maintainers review contributions before deciding whether to include them.

**[Read the contribution guide →](milestones/4-contribute-an-attack.md)**

## Face verification attack toolkit

This project uses the [face verification attack toolkit](https://github.com/cssanchit/face-recognition-transfer-attacks), a public codebase containing existing attack implementations and adaptations for a shared CNN-based face verification pipeline. Lesson 3 uses existing methods; lesson 4 explains how to propose, implement and evaluate an additional method for review. FaceSM is an objective used with attack methods, not a separate attack.

**To contribute:** Complete lessons 1–3 and Quiz 2, check the existing catalog, and propose a method that is not already implemented. Adapt it, compare its results with an existing attack, and open a draft pull request to the toolkit for review. The [contribution guide](milestones/4-contribute-an-attack.md) explains each step. Accepted contributions are credited; inclusion is decided by the maintainers after review.

The following contributors are credited in the toolkit for implementing, adapting or integrating methods. The research papers' original authors are credited separately in the [attack catalog](https://github.com/cssanchit/face-recognition-transfer-attacks#attack-catalog) and [contributor attribution](https://github.com/cssanchit/face-recognition-transfer-attacks/blob/main/CONTRIBUTORS.md).

- **Vishaka** — Delhi University
- **Ananya Jain** — Jaypee Institute of Information Technology, Noida
- **[Lakshita Sharma](https://github.com/slakshita04)** — Bhagwan Parshuram Institute of Technology
- **Bhumika Singh** — SRM Institute of Science and Technology
- **[Om Singh Rawat](https://github.com/Om-Singh-Rawat)** — IIT Delhi
- **[Chidroopa Kanaparthy](https://github.com/Chidroopakanaparthy)** — Maharaja Agrasen Institute of Technology (MAIT)
- **[Chirag Sharma](https://github.com/chiraagsharma24)** — IIIT Vadodara
- **[Janhavi Kishor](https://github.com/Janhavi187)** — SRM University
- **[Aditi Raj](https://github.com/aditiraj2006)** — IGDTUW
- **[Kkartik Aggarwal](https://github.com/skigeek16)** — Delhi Technological University (DTU)
- **[Keshav Raj](https://github.com/keshavraj220507)** — IIIT Delhi
- **Pratyush Kumar** — KCC Institute of Technology and Management, A.K.T.U.
- **[Charushi](https://github.com/Charushi06)** — IGDTUW
- **[Krish Bansal](https://github.com/KrishBnsl)** — Delhi Technological University (DTU)
- **[Arnav Asthana](https://github.com/Arnav1730)** — IIIT Delhi
- **[Kushal Khemka](https://github.com/Kushalkhemka)** — Delhi Technological University (DTU)
- **[Amogh Saxena](https://github.com/SaxenaAmogh)** — ADGIPS, Delhi
- **[Khushi](https://github.com/Khushi250321)** — IGDTUW
- **[Hiya Trehan](https://github.com/Heya28)** — IGDTUW
- **[Puneet Kumar](https://github.com/puneetkumar-2005)** — Indian Institute of Information Technology, Senapati, Manipur

## Expected outcomes

- An understanding of face verification, its decisions and common errors.
- A practical FGSM notebook and an explanation of your observations.
- Experience running and reporting a face verification experiment with a clear evaluation protocol.
- An optional research implementation and contribution for review.

Record observations and report any errors or incomplete work.

Use the [concept and interview guide](milestones/interview-preparation.md) to practise explaining the work, including its limits, after each stage.

## Getting help

For dataset access, follow [Lesson 3, Step 2](milestones/3-facesm-reproduction.md#step-2--request-data-and-locate-the-pairs). You can finish both earlier lessons and Quiz 1 without the dataset.

For a concept or code question, open a GitHub issue with a small, invented example. Remove personal information, file paths, private links and credentials from error messages and screenshots.
