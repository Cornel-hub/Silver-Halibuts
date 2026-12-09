# AI interaction record — Phase II

## AI-aided Pair

| Student ID | First Name | Last Name |
| --- | --- | --- |
| k12544787 | Mohamed | Abdalazeem Ahmed Babiker |
| k12427088 | Corneliu | Ciobanu |

**Period:** December 2026

We were the human-only pair in Phase I and became the AI-aided pair in Phase II. We used ChatGPT to help plan the investigation, implement the analysis, troubleshoot technical problems, develop visualizations and interpret the results. This record summarizes the important interactions that influenced our work. The request descriptions below are paraphrased rather than exact quotations or a complete chat transcript.

## Main requests

| Request summary | How it affected the work |
| --- | --- |
| Suggest an approach to investigate whether the model internally represents the correct answer even when misleading framing produces an incorrect response. | The LLM suggested dividing Phase II into five notebooks: Data Preparation, Hidden State Extraction, Logit Lens, Linear Probing and Final Analysis. We adopted this structure so that each step could be tested separately and its results reused. |
| Prepare the Phase I data for the internal representation analysis. | The LLM suggested comparing neutral and modified prompts and dividing the results into four behavioral groups: Stable correct, Misled, Corrected and Stable incorrect. The initial implementation was adapted after we provided the actual Phase I files and scoring method. |
| Implement hidden-state extraction for Qwen2.5-1.5B-Instruct. | We first tested the implementation on 40 prompts before extracting 29 representations of 1,536 values for each of the 5,840 prompts. The extracted states were stored in an NPZ archive for later use. |
| Implement Logit Lens using the extracted hidden states. | The implementation used the model's final normalization layer and output head to calculate Yes/No preferences across layers. It also recorded the total Yes/No probability mass and produced visualizations of individual examples and behavioral groups. |
| Implement Linear Probing. | The LLM suggested training a separate logistic regression classifier for each representation, using neutral training prompts and evaluating on unseen questions across all four framings. A text-only baseline was included to check whether linguistic patterns could explain part of the results. |
| Develop additional interactive visualizations, including 3D views. | Three interactive 3D visualizations were initially created. After inspecting them, we requested clearer 2D versions of the score comparison and layer trajectories, while retaining 3D PCA. |
| Combine both techniques and investigate the results in greater detail. | The final notebook added ROC-AUC, paired truth ranking, framing-related score comparisons, question-level bootstrapping, category analysis and an interactive question explorer. |
| Review the notebooks, documentation and presentation. | We revised Markdown explanations to focus on the scientific implementation, consolidated the AI reflection into a separate file and prepared a short presentation using the experimental results. |

## Suggestions and changes

The five-notebook structure was kept because it allowed us to reuse the intermediate CSV and NPZ files without repeating earlier computations. The pilot experiment was also kept as a way to identify implementation problems before processing the entire dataset.

The LLM suggested splitting the data by question ID rather than by individual prompt. We used 584 training questions and 146 testing questions, ensuring that different framings of the same question could not appear in both sets. The probes were trained exclusively on neutral training prompts.

The text-only baseline became an important part of the investigation. On the 115 held-out misled comparisons, the layer-24 probe correctly classified 84 examples, while the text-only baseline correctly classified 83. The final-layer probe correctly classified 45 examples. These results led us to qualify our interpretation rather than claim that all information extracted from hidden states represents factual knowledge.

The LLM also suggested evaluating paired truth ranking in addition to classification accuracy. At layer 20, under leading framing, the probe achieved 57.2% classification accuracy but ranked the true candidate above the false candidate in 91.8% of question pairs. This helped us identify a difference between the absolute classification scores and their relative ordering. The classification threshold remained fixed at 0.5. Layer 20 was identified through exploratory analysis and was not an independently validated optimal layer.

We modified the initial visualization suggestions after examining the plots. Two 3D visualizations were difficult to interpret and were replaced with 2D scatter plots and line plots. We retained the 3D PCA visualization because it displays three principal components of the hidden-state representation space. We also reduced the marker size and adjusted the viewing angle to improve readability.

## Problems found and corrected

- The initial data preparation code made assumptions about the Phase I dataset. We supplied the original files and adjusted the implementation to preserve the actual prompt structure and prediction rule.
- Extracting and processing the hidden states locally caused memory limitations. We moved the model-intensive computations to Google Colab and used a T4 GPU.
- A large NPZ file appeared corrupted after being uploaded directly to Colab. The LLM suggested storing the original archive in Google Drive and loading it from there. This allowed us to continue the analysis successfully.
- Library and runtime compatibility issues required adjustments, including changes to progress-bar handling and model-loading configuration.
- The general preference for Yes in the middle layers of Logit Lens could be mistaken for factual knowledge. We included the Yes/No probability mass, compared true and false candidates and used Linear Probing as a complementary technique.
- Some interactive plots were visually cluttered. We changed their dimensionality, marker size and layout after inspecting the outputs instead of accepting the initial AI-generated visualizations.
- During preparation of the presentation, we corrected the layer labels to show 0–28, with 0 representing the embedding, and emphasized the nearly equal performance of the layer-24 probe and the text-only baseline.

## Checks and limits

We checked the prepared dataset for duplicate and missing prompt conditions and preserved the original Phase I decision rule. The full hidden-state extraction reproduced all 5,840 original Yes/No predictions. The final-layer Logit Lens decisions also matched the original predictions, with numerical differences within our defined tolerance.

All 29 linear probes converged successfully. We evaluated them on 1,168 held-out prompts, exported the results and used the saved CSV files for the final analysis. The validation checks and visual inspection of the outputs were important because AI-generated code was not automatically assumed to be correct.

Our findings suggest that truth-related information can remain accessible inside the model when misleading framing leads to an incorrect response. However, the strong text-only baseline, the exploratory selection of layers and the limitations of our experimental setup prevent us from claiming that the model necessarily knows the correct answer or uses the extracted information to generate its response. Neither Logit Lens nor Linear Probing establishes causality.

AI assistance contributed substantially to the planning, code, visualizations and interpretation. We reviewed and modified the suggestions throughout the project. This record does not establish that the AI-aided approach was faster or better than the human-only approach. A direct comparison requires the other pair's actual work and experiences, which were not available when this record was prepared.
