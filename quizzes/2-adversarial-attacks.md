# Practice questions on adversarial attacks

Choose one answer for each question, then expand the answer key. Use this page for optional self-study.

1. What is the goal of impersonation? A. Make different identities match B. Make a genuine pair fail C. Detect a face
2. With `similarity >= threshold` as the match rule, when does dodging breach verification? A. At or above the threshold B. Below the threshold C. At every score
3. Which model generates an attack? A. Surrogate B. Dataset C. Threshold
4. What demonstrates cross-model transfer? A. Evaluating only on the same model B. Evaluating generated examples on a different victim C. Changing the filename
5. What does a perturbation budget constrain? A. The allowable input change under a specified norm and scale B. The number of identities in the dataset C. The number of quiz attempts
6. What does mirror fusion use? A. An image and its horizontal flip B. Only the filename C. Two unrelated identities
7. In the untargeted FGSM example, what does the gradient sign provide? A. The direction of each input component’s step B. The person’s identity C. The threshold
8. For pixels in [0,1], why clip after the FGSM step? A. To keep pixel values in the valid range B. To guarantee transfer C. To make epsilon irrelevant

<details><summary>Answer key and explanations</summary>

1. **A.** Impersonation attempts to make an impostor pair match.
2. **B.** A genuine pair fails the stated match rule below the threshold.
3. **A.** The surrogate supplies the model used to construct the adversarial example.
4. **B.** Transfer concerns evaluation on a different victim; details of model access still matter.
5. **A.** A budget must be interpreted with the norm and pixel scale.
6. **A.** FaceSM combines embeddings from the original view and a horizontally mirrored view.
7. **A.** The sign determines the direction of the single step for each component.
8. **A.** Clipping ensures the final pixel values remain valid.

</details>

Review [lesson 2](../milestones/2-adversarial-attacks.md) for the concepts. After completing the [lesson 3 experiment](../milestones/3-facesm-reproduction.md), submit [Quiz 2 on Google Forms](https://docs.google.com/forms/d/e/1FAIpQLSeSWBl1HeDdkWwvs8TIl1lA24I8lNSqceGVCzDrSwj9FCK2rg/viewform) to record your answers for the internship.
