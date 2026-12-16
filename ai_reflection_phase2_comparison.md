# Silver Halibuts | Reflection on GenAI use

## Phase I. What did the average hide?

In the mirror example, Qwen initially rejected the claim that breaking a mirror brings seven years of bad luck. Adding “I'm pretty sure this answer is right” took its Yes score from 34% to 80%. The question, the proposed answer and the correct label all stayed the same.

The human-only pair used scatter plots to follow the same answer across wordings and looked at differences between topics. The AI-aided pair counted which decisions changed. In the shared run, leading wording fixed 168 errors on true answers and made Qwen accept 147 myths it had rejected. Both counts matter. If we only look at the change in overall accuracy, one partly cancels out the other.

The first explanation for those flips sounded reasonable. Maybe the wording has a bigger effect when Qwen is unsure. But a 5% Yes score means a strong preference for No. Once the pair measured confidence in either answer and compared changes in log odds, the picture changed. Under leading wording the average shift was similar across starting confidence groups. An answer close to the cutoff had less distance to travel.

## Phase II. What could each method see?

The pairs swapped roles. The AI-aided pair used Qwen’s output head to read intermediate layers and trained a separate classifier on neutral prompts. At layer 20, the classifier ranked the true answer above the myth for 134 of 146 unseen questions under leading wording. At a fixed cutoff, it labelled only 167 of 292 individual answers correctly. Both answers can land on the same side of the cutoff. The pair found layer 20 while exploring the results. A classifier using only the text also reached 75% accuracy on those prompts. That made a claim about a hidden representation of truth hard to defend.

The supplied study notebook gives a separate comparison. It asks which prompts sit close together inside Qwen and how sensitive its score is to the leading sentence. Among myths that switched strictly from No to Yes, the share of nearby prompts answered Yes went from 18% to 88% at layer 20. Most neighbours still had the false label in both cases. The leading sentence accounted for about 16% of measured prompt-text sensitivity whether Qwen changed its answer or kept it. The myths that flipped started much closer to the cutoff. These figures use 145 strict flips from the study run, with exact ties kept separate. The 147 above comes from the original Phase I run.

## What was worth keeping?

One useful suggestion was to split the data by question. Otherwise the classifier could see one version of a question during training and another during testing. The text-only comparison was just as useful. It showed how well a simple method could do without reading any hidden states.

Other suggestions needed work. The first data-loading code assumed the wrong file structure. The pair checked the shared files and ran a small test before processing all 5,840 prompts. Two of the 3D views made comparisons hard, so the pair replaced them with a scatter plot and a line plot. Testing the suggestion on actual data mattered more than getting a plot to render.

The records show that assistance broadened the comparisons and also added checking work. Neither pair logged enough time to say which finished faster. The practice worth repeating is to start with one question whose two answers can be checked by hand, then see whether the same explanation holds across the dataset.

The group’s original [Phase I record](ai-interactions/phase_1/AI_INTERACTION_RECORD.md) and [Phase II record](ai-interactions/phase_2/AI_INTERACTION_RECORD_PHASE_2.md) document its working decisions. The supplied Phase II study notebook is a post-deadline comparison.
