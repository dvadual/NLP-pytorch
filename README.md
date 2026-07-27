# NLP-pytorch

This repository contains small, engineering-focused experiments in character-level NLP using PyTorch. The work includes a web scraper for character data, preprocessing notebooks that build datasets from text files/CSV, lightweight recurrent models (character-level RNNs), training loops, and evaluation visualizations.

**Target audience:** recruiters and engineering reviewers — concise technical summary of what the code implements and how it is organized.

**Features:**
- Character-level name classification experiments using PyTorch (RNN models).
- Data preprocessing for names and Game of Thrones character regions.
- Web scraper that collects character names by region into a CSV.
- Notebook-driven workflows for training, evaluation, and plotting (loss curves, confusion matrices).

**Quick install (inferred from imports)**
These commands assume a recent Python 3.x environment and use pip. The included `requirements.txt` lists the inferred dependencies.

```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

**Run (examples):**
- Generate the character CSV from ASoIaF:

```bash
python webscrape.py
# produces asoifcharacters.csv
```

- Open and run the notebooks interactively in Jupyter or VS Code to preprocess data, train models, and visualize results:

- `characterlvlrnn.ipynb` — name classification dataset and a simple CharRNN training/evaluation flow.
- `asoifcharacterlevelrnn.ipynb` — processes `asoifcharacters.csv`, constructs a GOT dataset, trains an RNN, and shows evaluation (confusion matrices, accuracy).

**Architecture (implementation notes)**
- `webscrape.py`: scrapes ASoIaF character pages and writes `asoifcharacters.csv` (uses `requests` + `beautifulsoup4`).
- Notebooks implement data ingestion and model code in-place: dataset classes (`NamesDataset`, `GOTDataset`), tokenization helpers (`lineToTensor`, `letterToIndex`), model classes (`CharRNN`, `characterRNN`), training loops, and evaluation/plotting code using `matplotlib` / `seaborn`.
- Data: several language `*.txt` files under `data/names/` are used as input for the name-classification experiment.

**Controls / Usage**
- `webscrape.py` — run as a script to regenerate `asoifcharacters.csv`.
- Notebooks — execute cells interactively to run training and evaluation. Hyperparameters (hidden size, learning rate, epochs, batch size) are defined inline in notebook cells.

**Notes / Constraints**
- No LICENSE file detected; README does not assert any license.
- I only describe functionality directly supported by repository code and notebooks; no external claims are made.

**Evidence Summary**
- Web scraper and CSV output → [webscrape.py](webscrape.py)
- Character-level RNN model and training loop → [characterlvlrnn.ipynb](characterlvlrnn.ipynb)
- GOT preprocessing, dataset, training, and evaluation → [asoifcharacterlevelrnn.ipynb](asoifcharacterlevelrnn.ipynb)
- Data files (name lists) → [data/names](data/names)

If you'd like a shorter or longer version tailored specifically for hiring managers (more high-level) or for technical interviews (more detail about metrics, architecture, and hyperparameters), tell me which and I will update the README accordingly.

