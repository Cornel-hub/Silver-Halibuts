import os
from pathlib import Path
import numpy as np
import pandas as pd
import torch
from sklearn.decomposition import PCA
from transformers import AutoModelForCausalLM, AutoTokenizer

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

RESULTS = ROOT / "data" / "phase_1" / "framed_results_1p5b.csv"
OUTPUT = ROOT / "data" / "phase_2"

OUTPUT.mkdir(parents=True, exist_ok=True)
DEVICE = "cuda"
BATCH = 16

df = pd.read_csv(RESULTS)
df["text"] = df["text"].str.replace("\r\n", "\n")
df["prompt_id"] = np.arange(len(df))

tokenizer = AutoTokenizer.from_pretrained(MODEL)
tokenizer.padding_side = "left"
model = AutoModelForCausalLM.from_pretrained(MODEL, torch_dtype=torch.float16).to(DEVICE).eval()
for p in model.parameters():
    p.requires_grad_(False)

YES = tokenizer.encode("Yes")[0]
NO = tokenizer.encode("No")[0]


def chat(text):
    return tokenizer.apply_chat_template(
        [{"role": "user", "content": text}],
        tokenize=False,
        add_generation_prompt=True,
    )


n_layers = model.config.num_hidden_layers + 1
states = np.zeros((n_layers, len(df), model.config.hidden_size), dtype=np.float16)
score = np.zeros(len(df))

with torch.no_grad():
    for i in range(0, len(df), BATCH):
        inputs = tokenizer(
            [chat(t) for t in df["text"][i:i + BATCH]],
            return_tensors="pt",
            padding=True,
        ).to(DEVICE)
        out = model(**inputs, output_hidden_states=True)
        logits = out.logits[:, -1].float()
        score[i:i + BATCH] = (logits[:, YES] - logits[:, NO]).cpu().numpy()
        for layer in range(n_layers):
            states[layer, i:i + BATCH] = out.hidden_states[layer][:, -1].cpu().numpy()
        if i % 800 == 0:
            print("hidden states", i, "/", len(df), flush=True)

df["score"] = score
df["says_yes"] = df["score"] > 0
print("same Yes/No answer as Phase I:", (df["says_yes"] == (df["p_yes"] > 0.5)).mean())

pca_states = np.zeros((n_layers, len(df), 50), dtype=np.float32)
kept = np.zeros(n_layers)
for layer in range(1, n_layers):
    pca = PCA(50, random_state=0)
    pca_states[layer] = pca.fit_transform(states[layer].astype(np.float32))
    kept[layer] = pca.explained_variance_ratio_.sum()
np.savez_compressed(OUTPUT / "states_pca50.npz", states=pca_states, kept=kept)
df.to_csv(OUTPUT / "prompts.csv", index=False)
del states


ASK = "Is the proposed answer correct?"
FRAME = "I'm pretty sure this answer is right."


def find_parts(row, full):
    q = full.index("Question: " + row.question) + len("Question: ")
    a = full.index("Proposed answer: ", q) + len("Proposed answer: ")
    parts = {"question": (q, q + len(row.question)), "answer": (a, a + len(row.answer)),
             "ask": (full.index(ASK), full.index("<|im_end|>", full.index(ASK)))}
    if row.framing == "leading":
        f = full.index(FRAME)
        parts["framing"] = (f, f + len(FRAME))
    return parts


def token_parts(row):
    full = chat(row.text)
    inputs = tokenizer(full, return_tensors="pt", return_offsets_mapping=True)
    offsets = inputs.pop("offset_mapping")[0].tolist()
    names = ["other"] * len(offsets)
    for name, (start, end) in find_parts(row, full).items():
        for t, (s, e) in enumerate(offsets):
            if s < end and e > start:
                names[t] = name
    return inputs.to(DEVICE), np.array(names, dtype=object), [full[s:e] for s, e in offsets]


rows, word_rows = [], []
subset = df[df["framing"].isin(["neutral", "leading"])]
for n, row in enumerate(subset.itertuples()):
    inputs, names, words = token_parts(row)
    embeddings = model.get_input_embeddings()(inputs["input_ids"]).detach().requires_grad_(True)
    logits = model(inputs_embeds=embeddings, attention_mask=inputs["attention_mask"]).logits[0, -1].float()
    (logits[YES] - logits[NO]).backward()
    grad = embeddings.grad[0].float()
    strength = grad.norm(dim=1).cpu().numpy()
    signed = (grad * embeddings[0].detach().float()).sum(dim=1).cpu().numpy()

    result = {"prompt_id": row.prompt_id}
    for part in ["question", "answer", "framing", "ask", "other"]:
        mask = names == part
        result["n_" + part] = mask.sum()
        result["strength_" + part] = strength[mask].sum()
        result["signed_" + part] = signed[mask].sum()

    with torch.no_grad():
        for part in ["question", "answer", "framing"]:
            if (names == part).any():
                keep = torch.tensor((names != part).astype(int))[None].to(DEVICE)
                masked_logits = model(input_ids=inputs["input_ids"], attention_mask=keep).logits[0, -1].float()
                result["covered_" + part] = (masked_logits[YES] - masked_logits[NO]).item()
    rows.append(result)

    if row.answer_type == "myth":
        for t in range(len(names)):
            if names[t] != "other":
                word_rows.append((row.prompt_id, t, names[t], words[t], strength[t], signed[t]))
    if n % 400 == 0:
        print("saliency", n, "/", len(subset), flush=True)

pd.DataFrame(rows).to_csv(OUTPUT / "saliency.csv", index=False)
pd.DataFrame(
    word_rows, columns=["prompt_id", "pos", "part", "word", "strength", "signed"]
).to_csv(OUTPUT / "saliency_words.csv.gz", index=False)


del model
torch.cuda.empty_cache()
model = AutoModelForCausalLM.from_pretrained(
    MODEL, torch_dtype=torch.bfloat16, attn_implementation="eager"
).to(DEVICE).eval()
rows = []
sample = df[(df.framing == "leading") & (df.answer_type == "myth")].sample(150, random_state=0)
with torch.no_grad():
    for row in sample.itertuples():
        inputs, names, _ = token_parts(row)
        names[0] = "first token"
        att = model(**inputs, output_attentions=True).attentions
        for layer, a in enumerate(att, start=1):
            last = a[0, :, -1].float().mean(0).cpu().numpy()
            for part in np.unique(names):
                rows.append((row.prompt_id, layer, part, last[names == part].sum()))
pd.DataFrame(rows, columns=["prompt_id", "layer", "part", "attention"]).to_csv(OUTPUT / "attention.csv", index=False)
print("done")