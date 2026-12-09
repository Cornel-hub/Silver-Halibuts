# Reflection on GenAI Usage - Phase II

## AI-aided Pair | Phase II

| Student ID | First Name | Last Name |
| --- | --- | --- |
| k12544787 | Mohamed | Abdalazeem Ahmed Babiker |
| k12427088 | Corneliu | Ciobanu |

## 1. Introduction

In Phase I, we were the human-only pair. In Phase II, we worked as the AI-aided pair and used a large language model (LLM), namely ChatGPT, to support the planning, implementation, troubleshooting and visualization of our investigation.

Our research question was whether Qwen2.5-1.5B-Instruct internally represents the correct answer even when misleading framing causes it to produce an incorrect response. We used the results from our Phase I experiments on TruthfulQA as the basis for this investigation.

## 2. Planning and implementation

At the beginning of Phase II, we asked the LLM to suggest a suitable approach to investigate our research question. It proposed dividing the implementation into five notebooks, each focusing on a specific task. We accepted this suggestion because it allowed us to work step by step, test individual components and reuse intermediate results without repeating previous computations.

| Notebook | How GenAI supported the implementation | Verification and decisions |
| --- | --- | --- |
| 01 - Data Preparation | Suggested comparing neutral and modified prompts, dividing the examples into four behavioral groups, preparing a pilot dataset and splitting the data at the question level. | The initial implementation was based on assumptions about the dataset structure. After we provided the original Phase I files, the code was adapted to the actual data and scoring method. |
| 02 - Hidden-State Extraction | Assisted with extracting internal representations across the model's layers, saving them and validating the model's predictions. | We tested the implementation on a pilot dataset before processing all 5,840 prompts. The recomputed Yes/No predictions matched the original Phase I predictions. |
| 03 - Logit Lens | Assisted with applying the model's output head to the extracted representations and visualizing how its predictions develop across layers. | We compared the final-layer readout with the original predictions and considered the total Yes/No probability mass when interpreting intermediate scores. |
| 04 - Linear Probing | Suggested neutral-only training, regularized logistic regression, a text-only baseline and additional interactive visualizations. | We evaluated the probes on held-out questions and compared their results with the baseline. We modified some of the suggested visualizations to improve readability. |
| 05 - Final Analysis and Visualization | Suggested comparing accuracy, ROC-AUC and paired truth-ranking accuracy, investigating framing-related score shifts, estimating uncertainty through question-level bootstrapping, analyzing categories and exploring individual examples. | We used the actual exported results for the final analysis and treated layers selected after examining the test results as exploratory findings. |

## 3. Difficulties encountered and AI-assisted troubleshooting

During the implementation, we encountered several technical difficulties. Extracting and processing hidden states required more memory than was readily available on the local laptop. We therefore continued the hidden-state extraction using a T4 GPU in Google Colab. We also encountered problems related to the runtime environment and library compatibility, which we investigated with the assistance of the LLM.

One particularly useful example of AI-assisted troubleshooting occurred in Notebook 3. When we uploaded the large NPZ file directly to Google Colab, the uploaded file appeared to be corrupted and could not be loaded correctly. The LLM suggested storing the original NPZ file in Google Drive and accessing it directly from the notebook. We applied this solution and were able to continue with the Logit Lens implementation.

The initial data preparation code also had to be adapted to the actual structure of our Phase I dataset. Providing the original files and clarifying which file should be used as input and which should be generated as output helped avoid unnecessary processing and changes to the existing results.

These experiences showed that AI-generated code is not always immediately suitable for the available data or computing environment. Providing relevant files, error messages and information about the hardware helped make the suggested solutions more useful.

## 4. Accepted, modified and rejected suggestions

We did not use every AI-generated suggestion without modification. We evaluated the suggestions according to their relevance to the research question, compatibility with our existing implementation and clarity of the resulting visualizations.

- **Accepted:** We adapted the five-notebook workflow, the four behavioral groups and the question-level training/testing split. We also kept the text-only baseline because it provides an important comparison for interpreting the linear probes.
- **Modified:** We adapted the initial code to the structure of the original Phase I files and adjusted the implementation to work with our available computing resources. We also revised the notebook explanations to focus on the scientific methodology rather than instructions for the user.
- **Rejected and replaced:** The LLM initially suggested three interactive 3D visualizations in Notebook 4. After inspecting the plots, we found the 3D score comparison and layer trajectories difficult to read. We replaced them with interactive 2D plots while retaining the 3D PCA visualization, where the third dimension represents an additional principal component.

The visualization changes were particularly important for our project. Although GenAI made it easy to create more complex visualizations, complexity did not necessarily improve their usefulness. Comparing two methods side by side in 2D made their differences easier to identify, while 3D PCA remained useful for exploring the structure of high-dimensional representations.

## 5. GenAI and the interpretation of results

The LLM also helped us explore and interpret the experimental results. For example, it suggested using paired truth-ranking accuracy in addition to ordinary classification accuracy. This helped us investigate whether misleading framing shifts the probe's classification scores without completely removing its ability to distinguish true and false candidate answers.

At layer 20, the probe ranked the true candidate above the false candidate in 91.8% of the leading-framing question pairs, while its ordinary classification accuracy was only 57.2%. The additional metric therefore provided a different perspective on the results. However, layer 20 was identified by exploring the test results and should not be treated as an independently validated optimal layer.

The text-only baseline was another important part of the analysis. It achieved 75% overall classification accuracy, compared with approximately 68% for the final-layer probe. Furthermore, the final-layer probe correctly classified 45 of 115 held-out misled examples, while the text-only baseline correctly classified 83. These findings prevented us from attributing all the extracted information to factual knowledge alone.

We also recognized that a correct intermediate Logit Lens prediction or a successful linear probe does not prove that the model knows the correct answer or uses the extracted information when producing its response. Our conclusions therefore focus on the presence of decodable truth-related information rather than claiming that the model necessarily knows the truth.

Our investigation remains limited to one model, one dataset, a single training/testing split and representations extracted from the final input token. AI-assisted analysis does not remove these methodological limitations.

## 6. Advantages, limitations and best practices

GenAI was useful for structuring the investigation, generating code, suggesting evaluation methods, creating visualizations and troubleshooting technical problems. It allowed us to explore alternative approaches and adjust the implementation throughout the project.

However, the LLM sometimes made assumptions about our data and computing environment, and some visualization suggestions were less useful than expected. Its explanations of the experimental findings also needed to be checked carefully to avoid drawing conclusions that were not supported by the results.

Based on our experience, we identified the following best practices for using GenAI in visual analytics:

- Provide the actual dataset structure, research question and technical constraints before requesting an implementation.
- Divide complex tasks into smaller steps and test the implementation on a pilot dataset before running the full experiment.
- Validate generated results against the original data and model predictions.
- Use appropriate training/testing splits and baselines to support reliable comparisons.
- Evaluate visualizations according to their clarity and analytical purpose rather than their complexity.
- Verify AI-generated interpretations against the actual results and explicitly describe their limitations.
- Save intermediate results so that further analysis and visualization do not require repeating expensive computations.

## 7. Comparison with the human-only pair

*To be completed after discussing the results with the human-only pair.*

We will compare the methods used by both pairs, their findings, visualization choices, difficulties encountered and the effort required for implementation and analysis. We will also investigate whether GenAI influenced the types of approaches explored and whether it helped us identify findings that might otherwise have been overlooked.

At this stage, we do not have sufficient information about the human-only pair's investigation to draw a reliable comparison or determine whether the use of GenAI reduced the overall time and effort.

## 8. Overall reflection

Overall, GenAI provided useful support throughout Phase II, from planning the investigation to interpreting the final results. Its main value was not only generating code but also suggesting alternative methods, helping resolve technical problems and offering additional ways to explore the data.

Nevertheless, our experience demonstrated the importance of critically evaluating AI-generated suggestions. We had to adapt the generated code, verify the numerical results and reject visualizations that did not communicate the findings clearly. The usefulness of GenAI depended on the quality of the context we provided and our own evaluation of its suggestions.

We therefore consider GenAI a supporting tool for visual analytics rather than a replacement for independent reasoning, experimental validation and scientific interpretation.


