<h1 align="center">Python Case Studies</h1>

Six case studies that use Python to explore data, from DNA and whisky to migrating birds and village networks.

**[Read the book online](https://raj-ch017.github.io/python-case-studies/)**

![Four maps with the routes of four gulls from Belgium to Portugal, Spain and Morocco, one color for each season](images/gull_routes.png)

*Routes of four gulls in four seasons, from the bird migration chapter. Each gull returns to almost the same place every winter.*

<h2 align="center">The Chapters</h2>

The original case studies are from 2023 and are based on the course [Using Python for Research](https://www.edx.org/learn/python/harvard-university-using-python-for-research) by HarvardX on edX. In 2026, I added a new section to each of them, with my own questions and plots.

| Chapter | Original case study | 2026 additions |
|:--|:--|:--|
| [1. DNA](book/case_study1.ipynb) | Translating DNA into a protein | Crossing the cell membrane, every possible mutation |
| [2. Books](book/case_study2.ipynb) | Word counts in several languages | Recognizing an author by small words |
| [3. Wine](book/case_study3.ipynb) | Building a k-Nearest Neighbors classifier | Testing it on new wines, comparing it with other models |
| [4. Whisky](book/case_study4.ipynb) | Grouping 86 whiskies by flavor | Region and flavor, finding a similar whisky |
| [5. Birds](book/case_study5.ipynb) | Flight patterns of three gulls | Four years of gulls: routes, departures and night flights |
| [6. Networks](book/case_study6.ipynb) | Similar people and their connections in two villages | Maps of the networks, how news spreads |

To read it on your own computer, install Jupyter Book 2 and start it from the `book` folder:

```
pip install "jupyter-book>=2"
cd book
jupyter-book start
```

<h2 align="center">Folders</h2>

- `book/`: the notebooks, with one for each chapter, and the images, settings, plot style and fonts of the book
- `datasets/`: the data, with one folder for each case study
- `images/`: the picture on this page

<h2 align="center">How to run it</h2>

Install the packages from the main folder, then open a notebook from the `book` folder:

```
pip install -r requirements.txt
```

Two data files of the original case studies are not in this repository: the 102 books of chapter 2 and the bird data of chapter 5. The results are saved in the notebooks, but those cells cannot be run again. The 2026 sections include all their data.

<h2 align="center">Data</h2>

- **DNA:** National Center for Biotechnology Information, [NM_207618.2](https://www.ncbi.nlm.nih.gov/nuccore/NM_207618.2)
- **Books:** [Project Gutenberg](https://www.gutenberg.org/)
- **Wine:** [Wine Quality dataset](https://archive.ics.uci.edu/dataset/186/wine+quality), UC Irvine Machine Learning Repository
- **Whisky:** [Scotch whisky dataset](https://www.kaggle.com/datasets/koki25ando/scotch-whisky-dataset), Kaggle
- **Birds:** [Lesser black-backed gulls breeding in Belgium](https://zenodo.org/records/22083084), Research Institute for Nature and Forest (INBO)
- **Networks:** [The Diffusion of Microfinance](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/U3BIHX), Harvard Dataverse

The sources of the 2026 sections are listed at the end of each chapter.

<h2 align="center">Credits</h2>

- **Course:** [Using Python for Research](https://www.edx.org/learn/python/harvard-university-using-python-for-research), by Jukka-Pekka Onnela, HarvardX on edX
- **Style of the plots:** inspired by [xkcd](https://xkcd.com), the webcomic by Randall Munroe, and based on the [xkcd style of Matplotlib](https://matplotlib.org/stable/gallery/showcase/xkcd.html)
- **Font of the plots:** [Comic Neue](https://github.com/crozynski/comicneue), by The Comic Neue Project Authors, under the SIL Open Font License
