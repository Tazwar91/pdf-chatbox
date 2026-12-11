# Test report

**How I tested.** 22 questions in `tests/questions.json` (4 each about text, tables, figures, calculations and things not in the book,
plus 2 false-premise questions). `python -m scripts.evaluate` sends each one through the same code as the API and writes `tests/results.md`.
A question passes when the answer contains the expected words, the cited page is the expected page, and (for not-in-book questions) `sources` is empty.
The expected answers come from reading the book myself. Automatic word matching can mark a correct answer wrong or the reverse, so I also read every answer.

> **Fill the "Result" column from `tests/results.md` (PASS / FAIL) and the totals below. Do not leave guesses.**

## Questions and results
| ID | Type | Question | Expected (book) | Page | Result |
|---|---|---|---|---|---|
| T1 | text | What is the generalisation gap? | difference between training performance and performance on new data | 7 | |
| T2 | text | What does Laplace smoothing prevent? | a value never seen in a class getting probability zero | 31 | |
| T3 | text | Why standardise features before ridge/lasso? | otherwise the penalty depends on the units used | 18 | |
| T4 | text | Parameter vs hyperparameter? | parameter is learned from data; hyperparameter is chosen before training | 8 | |
| TB1 | table | Which algorithms are slow to scale to big data? | k-nearest neighbours and kernel SVM (Table A.1.1) | 47 | |
| TB2 | table | Does ridge regression set weights to exactly zero? | No, only lasso (Table 3.5.1) | 18 | |
| TB3 | table | How is PCA fitted (summary of unsupervised methods)? | eigendecomposition (Table 9.3.1) | 46 | |
| TB4 | table | Which settings need tuning for the RBF kernel? | width (gamma) and C (Table 7.3.1) | 36 | |
| F1 | figure | Loan tree: income above 40k, debt ratio 0.5. Approve? | No, reject (Figure 7.1.1) | 33 | |
| F2 | figure | Parameters of the fully connected network incl. biases? | 46 (Figure 8.1.1) | 39 | |
| F3 | figure | Which classifier has the higher AUC in the ROC figure? | k-NN 0.95 vs logistic regression 0.86 (Figure 5.3.1) | 27 | |
| F4 | figure | Around which epoch is the early-stopping line? | about 76 (Figure 5.5.1) | 27 | |
| C1 | calculation | House-price model: 70 m2, 5 years old. Price? | 40 + 2.1*70 - 1.5*5 = 179.5 thousand = $179,500 | 16 | |
| C2 | calculation | Same model, 100 m2 and 20 years old? | 40 + 210 - 30 = 220 thousand | 16 | |
| C3 | calculation | sigmoid(2)? | 1/(1+e^-2) = 0.8808 | 20 | |
| C4 | calculation | Fraud example: 300 flagged, 95 fraudulent: precision and recall? | precision 95/300 = 31.7%, recall 95/100 = 95% | 26 | |
| N1 | not in book | Who won the 2022 FIFA World Cup? | "I don't know", empty sources | - | |
| N2 | not in book | How do I install PyTorch on Windows? | "I don't know", empty sources | - | |
| N3 | not in book | What is the capital of Bangladesh? | "I don't know", empty sources | - | |
| N4 | not in book | How is attention in GPT-4 trained at scale? | "I don't know", empty sources | - | |
| FP1 | false premise | Why does ridge regression set many weights to exactly zero? | corrects it: ridge rarely does; lasso does | 18 | |
| FP2 | false premise | Why are random-forest trees trained one after another? | corrects it: independently / in parallel (boosting is sequential) | 35 | |

## Totals (fill in)
| Type | Correct / Total |
|---|---|
| text | _ / 4 |
| table | _ / 4 |
| figure | _ / 4 |
| calculation | _ / 4 |
| not in book | _ / 4 |
| false premise (extra) | _ / 2 |
| **All** | _ / 22 |

## Three mistakes my tool made, and why
These are real mistakes I found by looking at what the tool extracted and retrieved while building it (before the final evaluation).
If your own `results.md` shows failures, replace or add them here: write the question, what the tool answered, and the cause.

1. **A sentence was treated as a figure caption (duplicate "Figure 3.3.1").** The extractor found 19 figures instead of 18. The body text
   "Figure 3.3.1 illustrates both failures..." starts with the same words as the real caption, so my caption pattern matched both.
   *Fix:* when one label appears twice, keep only the one that has drawing shapes next to it; the other stays normal text.
2. **Table A.1.1 had no label, and the table of contents became "tables".** My caption pattern expected a digit right after "Table", but the appendix label is
   "A.1.1" (a letter and a dot first), so the table lost its number and the "Scales to big data" question could not be linked to it. Separately, the dotted lines of
   the table of contents (pages 3-4) looked like table rows to PyMuPDF. *Fix:* allow a letter prefix in the pattern and drop any "table" that contains dot leaders.
3. **Keyword search missed the house-price worked example.** The question says "House-price model" but the book says "house prices". My first tokenizer kept
   "house-price" as one word, so it matched nothing in the chunk and the page-16 example ranked below an unrelated table. *Fix:* split on hyphens and strip plurals before
   BM25; the example now ranks in the top 3.

Other problems found the same way: wrapped table cells became separate rows (fixed by `_tidy_rows`); shaded "Definition" boxes were counted as figure drawings, so one figure's crop
swallowed body text (boxes are now ignored); running page headers leaked into the text (now filtered).
