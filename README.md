# 🧠 NLP End-to-End Text Summarization

A fine-tuned **DistilBART** model for dialogue summarization, trained on the SAMSum dataset and served via a FastAPI web app with a custom UI.

---

## 🚀 Demo

Paste any conversation into the web interface and get a concise summary instantly.

![App UI]()

> **Live at:** `http://localhost:8080` after running `python app.py`

---

## 🏗️ Project Structure

```
nlp-end-to-end-summarization/
│
├── src/
│   └── textSummarizer/
│       ├── components/          # data transformation, training, evaluation
│       ├── config/              # configuration manager
│       ├── entity/              # dataclasses for configs
│       ├── pipeline/            # prediction pipeline
│       └── utils/               # common utilities
│
├── config/
│   └── config.yaml              # paths and model settings
│
├── templates/
│   └── index.html               # web UI
│
├── artifacts/
│   └── model_trainer/
│       └── summarizer-model/    # trained model files (not tracked by git)
│
├── app.py                       # FastAPI server
├── params.yaml                  # training hyperparameters
├── requirements.txt
├── setup.py
└── colab_training_notebook.ipynb  # Colab training notebook
```

---

## 🤖 Model

| Property          | Value                           |
| ----------------- | ------------------------------- |
| Base model        | `sshleifer/distilbart-cnn-12-6` |
| Dataset           | SAMSum (dialogue summarization) |
| Training platform | Google Colab (T4 GPU)           |
| Training time     | ~35 minutes (1 epoch)           |
| Validation loss   | 0.310                           |
| Precision         | fp16                            |

**Why DistilBART over PEGASUS?**
The original project used `google/pegasus-cnn_dailymail` which takes 6–12 hours to train on Colab. DistilBART is ~3× faster with nearly identical ROUGE scores on SAMSum.

---

## ⚙️ How to Run Locally

### Step 1 — Clone the repository

```bash
git clone git hub link
cd nlp-end-to-end-summarization
```

### Step 2 — Create and activate a Conda environment

```bash
conda create -n summary python=3.10 -y
conda activate summary
```

> Use Python 3.10, not 3.8 — newer transformers require it.

### Step 3 — Install dependencies

```bash
pip install -r requirements.txt
pip install -e .
```

### Step 4 — Add your trained model

Download your trained model from Google Drive and place all files into:

```
artifacts/model_trainer/summarizer-model/
```

The folder should contain:

```
config.json
generation_config.json
model.safetensors
tokenizer.json
tokenizer_config.json
vocab.json
merges.txt
special_tokens_map.json
```

### Step 5 — Run the app

```bash
python app.py
```

Then open your browser at:

```
http://localhost:8080
```

---

## 🧪 Training Your Own Model

Open `colab_training_notebook.ipynb` in Google Colab:

1. Mount Google Drive — checkpoints save automatically every 500 steps
2. Install dependencies (Cell 2)
3. Run training (Cell 4) — takes ~35 mins on T4 GPU
4. Test inference (Cell 5)
5. Download `final/` folder from Google Drive into `artifacts/model_trainer/summarizer-model/`

Key training settings in `params.yaml`:

```yaml
model_name: "sshleifer/distilbart-cnn-12-6"
num_train_epochs: 1
per_device_train_batch_size: 2
gradient_accumulation_steps: 8
fp16: true
save_strategy: "steps"
save_steps: 500
```

---

## 🔧 Key Fixes from Original Project

The original `krishnaik06` project had several breaking issues with modern library versions. Here's what was fixed:

| Issue                                            | Fix                                  |
| ------------------------------------------------ | ------------------------------------ |
| `as_target_tokenizer` removed in transformers v5 | Use `text_target=` kwarg instead     |
| `datasets.load_metric` removed                   | Use `import evaluate` library        |
| `max_length` conflict in `.generate()`           | Use `max_new_tokens` instead         |
| `"summarization"` pipeline removed in v5         | Use `AutoModelForSeq2SeqLM` directly |
| `evaluation_strategy` deprecated                 | Use `eval_strategy`                  |
| `tokenizer=` in Trainer deprecated               | Use `processing_class=`              |
| PEGASUS too slow on Colab                        | Switched to DistilBART (~3× faster)  |

---

## 📦 Dependencies

```
transformers>=5.0.0
accelerate>=1.4.0
datasets>=3.0.0
evaluate==0.4.2
rouge_score==0.1.2
torch>=2.2.0
fastapi==0.111.0
uvicorn==0.29.0
PyYAML==6.0.1
python-box==7.2.0
```

---

## 📡 API Endpoints

| Method | Endpoint            | Description                   |
| ------ | ------------------- | ----------------------------- |
| GET    | `/`                 | Web UI                        |
| POST   | `/predict?text=...` | Returns summary of input text |
| GET    | `/train`            | Reruns the training pipeline  |

---

## 👤 Author

**Anil** — built on top of the original project by Krish Naik, with major updates for modern library compatibility and faster training.

GitHub: [@anil-67140](https://github.com/anil-67140)
