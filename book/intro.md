# Python Case Studies

So far in my Python learning journey, I have taken courses and gone through books to build a solid understanding of the foundations. I have solved many problems and written code to work with, analyze, and plot different types of data. But what I felt was missing was a direct application of Python in a research setting. Using different data, how can Python help in analyzing and answering questions, and how can that be used to come up with new questions?

This was one of the goals of the course I had enrolled in, [Using Python for Research](https://www.edx.org/learn/python/harvard-university-using-python-for-research) by HarvardX on edX. The case studies in this book were initially based on that course. Having gone through that code, I then wanted to implement my own ideas, and all of it has come together in this book.

Every chapter has two parts: the original case study from 2023, and a section called **2026 Additions** with my own questions, new plots and, for some chapters, new data.

## The Chapters

1. [Exploring DNA Sequencing and Analysis](case_study1.ipynb): from a strand of DNA to a protein, where this protein sits in a cell, and what happens when a single letter changes.
2. [Linguistic Analysis of Books](case_study2.ipynb): how many different words a book uses, and how small words like "the" and "but" can reveal its author.
3. [Predictive Insights through Classification Analysis](case_study3.ipynb): a homemade classifier, and how well it can tell good wines from the others.
4. [Analysis of Scotch Whisky Production and Flavor Profiles](case_study4.ipynb): 86 whiskies sorted by flavor, and whether the region decides how they taste.
5. [Analyzing Bird Migration Patterns with GPS Data](case_study5.ipynb): following gulls from Belgium to Africa, and whether they return to the same place every winter.
6. [Deep Dive into Network Analysis and Social Relationships](case_study6.ipynb): who knows whom in two villages in India, and who should hear the news first.

The chapters do not depend on each other, so you can start with any of them.

## What the Second Look Showed

- **Test a model on data it has not seen.** In the first version, the wine classifier was right for 84% of the wines, but it had already seen all of them. With new wines, it reaches 74%.
- **Look at the data before using it.** In the village networks, the row numbers of the file were read as people and connections. The conclusions stayed the same, but some of the numbers changed.
- **A good story needs a check.** It is easy to believe that the region decides the flavor of a whisky. There is a connection, but most regions are spread over several flavor groups.
- **Simple methods can go far.** Counting 116 small words is enough to match 14 books with another book by the same author.

## How to Read This Book

You do not have to know Python to follow the text and the plots. The code is shown next to the results, so you can also see how each plot was made. Every 2026 section ends with a short summary and the sources of its data.

The hand-drawn look of the plots is inspired by [xkcd](https://xkcd.com), the webcomic by Randall Munroe, and their font is [Comic Neue](https://github.com/crozynski/comicneue).

The notebooks and the data are in the [GitHub repository](https://github.com/raj-ch017/python-case-studies). If you find a mistake, please [open an issue](https://github.com/raj-ch017/python-case-studies/issues).
