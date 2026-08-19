# PyTorch NLP experiments

This repository contains a compact set of PyTorch-based experiments for character-level NLP. The implementation covers three related workflows: a web scraper for ASoIaF character data, name-classification experiments built from the language-name datasets under [data/names](data/names), and a Game of Thrones character-region classification workflow that uses the scraped CSV and recurrent neural network training notebooks.

## What changed in the current implementation

The latest work adds and refines the following pieces:

- [webscrape.py](webscrape.py): a scraper for ASoIaF character pages that writes [asoifcharacters.csv](asoifcharacters.csv).
- [characterlvlrnn.ipynb](characterlvlrnn.ipynb): a notebook that builds a name-classification dataset from [data/names](data/names), tokenizes characters into tensors, and trains a character-level RNN.
- [asoifcharacterlevelrnn.ipynb](asoifcharacterlevelrnn.ipynb): a notebook that loads the scraped CSV, builds a region-label dataset, trains a recurrent model, and reports evaluation metrics.
- [asoifcharacterlvlrnntrial2.ipynb](asoifcharacterlvlrnntrial2.ipynb) and [asoifcharacterlevelrnntrial3.ipynb](asoifcharacterlevelrnntrial3.ipynb): additional trial notebooks that explore alternative training loops, model variants, and evaluation output.

## Implementation notes

- Data preprocessing converts character strings into tensor representations using per-character indexing.
- The notebooks define dataset classes, tokenization helpers, and recurrent model classes for training and inference.
- The Lightning-based trial uses PyTorch Lightning training loops and logs training and validation metrics.
- The manual training notebooks track loss curves and report accuracy-oriented evaluation output.

## Validation and tests

No dedicated automated test suite is present in the repository. Validation is currently notebook-based:

- the notebooks split data into train and test subsets,
- training runs emit loss curves and epoch-level metrics,
- one trial notebook reports a test accuracy of 56.23% from a completed evaluation run.

## Installation

Python 3.x and the packages listed in [requirements.txt](requirements.txt) are required:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Generate the scraped character dataset:

```bash
python webscrape.py
```

Then open the notebooks in Jupyter or VS Code to run preprocessing, training, and evaluation.

## Evidence summary

- Web scraping and CSV output — [webscrape.py](webscrape.py) and [asoifcharacters.csv](asoifcharacters.csv)
- Name-classification dataset and RNN training — [characterlvlrnn.ipynb](characterlvlrnn.ipynb)
- ASoIaF region-classification workflow — [asoifcharacterlevelrnn.ipynb](asoifcharacterlevelrnn.ipynb)
- Trial notebooks with alternative training and evaluation setups — [asoifcharacterlvlrnntrial2.ipynb](asoifcharacterlvlrnntrial2.ipynb) and [asoifcharacterlevelrnntrial3.ipynb](asoifcharacterlevelrnntrial3.ipynb)
- Input data — [data/names](data/names)

No license file is present in the repository, so no license is listed here.

