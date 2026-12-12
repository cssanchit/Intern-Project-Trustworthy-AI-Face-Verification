# Intern Project: Trustworthy AI for Face Verification

![Face verification and adversarial robustness project overview](assets/project-banner.svg)

This student project introduces face verification and the evaluation of adversarial attacks. It combines foundational lessons, practical experiments, quizzes, and an optional research contribution. The material can be used for a summer or winter internship.

[**Start with face verification →**](milestones/1-face-verification.md)

## Why this project matters

Face verification is used to compare a person's face with a reference image. Like other machine learning systems, it can make mistakes, and carefully chosen changes to an image can affect its decisions. Understanding these limitations helps researchers evaluate systems more carefully and develop more reliable technology.

The exercises cover similarity scores, threshold-based decisions, adversarial perturbations, and the distinction between same-model evaluation and transfer to another model. Students document their methods, results, and limitations.

## Project structure

Follow the steps in order. Each builds on the previous one; you do not need the project dataset for the first two.

### 1 · Understand face verification

Learn how face images become embeddings, how similarity and thresholds lead to a decision, and how to interpret errors. Practice with worked examples and diagrams.

**[Start lesson 1 →](milestones/1-face-verification.md)**

### 2 · Study adversarial attacks

Learn the ideas behind adversarial examples and FGSM. Run a classifier experiment with different perturbation budgets using the [FGSM worksheet](milestones/fgsm-worksheet.md), then submit [Quiz 1](https://forms.gle/WAP1PsQSv51t5KHu5).

**[Start lesson 2 →](milestones/2-adversarial-attacks.md)**

### 3 · Run face verification attacks

Apply existing attacks to a fixed set of face pairs, calculate similarity and breach rates, and compare your results with a reference run. Request dataset access when you reach this step, then complete [Quiz 2](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform).

**[Start lesson 3 →](milestones/3-facesm-reproduction.md)**

### 4 · Research contribution

Choose a research paper, adapt a method to face verification, and compare it with an existing baseline. Share your code and results through a draft pull request for review. This is an advanced step; a contribution is considered for inclusion after review, and acceptance is not guaranteed.

**[Read the contribution guide →](milestones/4-contribute-an-attack.md)**

## Face verification attack toolkit

This project uses the [face verification attack toolkit](https://github.com/cssanchit/face-recognition-transfer-attacks), a public codebase containing existing attack implementations and adaptations for a shared CNN-based face verification pipeline. Lesson 3 uses existing methods; lesson 4 explains how to propose, implement and evaluate an additional method for review. FaceSM is an objective used with attack methods, not a separate attack.

**To contribute:** Complete lessons 1–3 and Quiz 2, check the existing catalog, and propose a method that is not already implemented. Adapt it, compare its results with an existing attack, and open a draft pull request to the toolkit for review. The [contribution guide](milestones/4-contribute-an-attack.md) explains each step. Accepted contributions are credited; inclusion is decided by the maintainers after review.

The following contributors are credited in the toolkit for implementing, adapting or integrating methods. The research papers' original authors are credited separately in the [attack catalog](https://github.com/cssanchit/face-recognition-transfer-attacks#attack-catalog) and [contributor attribution](https://github.com/cssanchit/face-recognition-transfer-attacks/blob/main/CONTRIBUTORS.md).

- **Vishaka** — Delhi University
- **Ananya Jain** — Jaypee Institute of Information Technology, Noida
- **[Lakshita Sharma](https://github.com/slakshita04)** — Bhagwan Parshuram Institute of Technology
- **Bhumika Singh** — SRM Institute of Science and Technology
- **Om Singh Rawat** — IIT Delhi
- **[Chidroopa Kanaparthy](https://github.com/Chidroopakanaparthy)** — Maharaja Agrasen Institute of Technology (MAIT)
- **[Chirag Sharma](https://github.com/chiraagsharma24)** — IIIT Vadodara
- **Janhavi Kishor** — SRM University
- **Aditi Raj** — IGDTUW
- **[Kkartik Aggarwal](https://github.com/skigeek16)** — Delhi Technological University (DTU)
- **Keshav Raj** — IIIT Delhi
- **Pratyush Kumar** — KCC Institute of Technology and Management, A.K.T.U.
- **[Charushi](https://github.com/Charushi06)** — IGDTUW
- **[Krish Bansal](https://github.com/KrishBnsl)** — Delhi Technological University (DTU)
- **Arnav Asthana** — IIIT Delhi
- **[Kushal Khemka](https://github.com/Kushalkhemka)** — Delhi Technological University (DTU)
- **[Amogh Saxena](https://github.com/SaxenaAmogh)** — ADGIPS, Delhi
- **Khushi** — IGDTUW
- **Hiya Trehan** — IGDTUW
- **Puneet Kumar** — Indian Institute of Information Technology, Senapati, Manipur

## Expected outcomes

- An understanding of face verification, its decisions and common errors.
- A practical FGSM notebook and an explanation of your observations.
- Experience running and reporting a face verification experiment with a clear evaluation protocol.
- An optional research implementation and contribution for review.

Record observations and report any errors or incomplete work.

Use the [concept and interview guide](milestones/interview-preparation.md) to practise explaining the work, including its limits, after each stage.

## Before you begin

You should be comfortable with basic Python and reading simple code. Steps 1 and 2 introduce the concepts and use a browser and Google Colab; a Google account and internet connection are needed for the worksheet and quizzes. Step 3 also needs Git, a local Python environment, enough disk space for dependencies and model weights, and approved access to the face crops. A GPU is not required, but the four-attack run can take substantial time on a CPU. Step 4 is an advanced research project: it requires reading a paper, adapting code, running experiments and working with GitHub. Ask for help when needed.

Quiz 1 covers verification and FGSM; Quiz 2 covers the attack experiment and transfer. Both Google Forms require sign-in and record your verified Google account email with your response for the project maintainer. Keep your worksheet, experiment report and outputs privately. The quizzes do not submit your reports automatically. If you are doing this as an internship, agree a private submission method and deadline with the maintainer.

## Getting help

For conceptual or code questions, open a GitHub issue without including private images, dataset links, credentials, or personal information. For dataset access, use the request form linked in step 3. Do not post personal details or dataset links in a public issue.
