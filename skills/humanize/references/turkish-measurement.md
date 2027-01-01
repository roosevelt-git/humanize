# The Turkish measurement

Read this when you **review** a text or want to know where a rule comes from. You do not need it to rewrite.

## 1. What was measured, and what it showed

**Human side.** About 30,000 texts in 16 genres, all in versions from before 2022: web pages crawled between 2013 and August 2020 (mC4), Turkish
Wikipedia, Wikinews and Wikisource revisions. **Model side.** 357 paragraphs and 96 full texts by Claude models, and for the older generation
4,055 paragraphs from two public sets of GPT-4 and GPT-4o answers. The Claude paragraphs were written from the topic of a human text (keywords
only, the wording was not shown), the full texts from ordinary one-line requests. Patterns were chosen on one half of the data and checked on
the other. The figures below come from that second half unless marked.

**Finding 1: signs belong to a generation.** Share of paragraphs with at least one hit:

| | Human | GPT-4 | GPT-4o | Claude 5 (Opus, Sonnet) | Claude Haiku |
|---|---|---|---|---|---|
| AI vocabulary ("deneyim sunar", "eşsiz", "zengin ve") | 3% | 18% | 43% | 2% | 6% |
| Inflated significance ("önemli bir rol oynar") | 2% | 13% | 10% | 2% | 6% |
| Habit words ("yalnızca", "yine de", "bu tür") | 4% | 3% | 16% | 22% | 26% |
| "X değil, Y" and "yalnızca X değil" | 3% | 3% | 13% | 15% | 19% |

So a clean word list says nothing about a text by a current model. On whole texts by current models the "strong" signs did no better than a coin.

**Finding 2: shape separates where words do not.** Models stay in the middle: no long sentence, hardly a repeated word. The missing long sentence
holds for GPT-4 and GPT-4o too, the rich vocabulary mainly for the current models.

| Whole texts, means of the second half | Human | Current models |
|---|---|---|
| Longest sentence in every 12 | 30 words | 20 words |
| Sentences of 20+ words | 25% | 7% |
| Different words among the first 150 | 79% | 86% |
| Sentence length, sd / mean (medians, all texts) | 0.50 | 0.38 |
| Sd of sentences per paragraph | 1.3 | 0.8 |
| Numbers per 1000 words | 19 | 6 |
| Semicolons per 1000 words | 0 | 0 (no difference) |
| Sentences of 6 or fewer words | 15% | 14% (no difference) |
| Median sentence, same topics | 12 words | 11 words (no difference) |

We call a text narrow when its longest sentence is clearly below the median of its genre and it has more different words than the median. 81% of the
model texts and 16% of the human texts were narrow. That is a hint, not proof: one human text in six looks like that too. It is also only a
diagnosis (section 3).

**Finding 3: specifics no longer show a human.** Given a bare request, current models invent names, prices, dates and quotations. See turkish.md, 1.2.

**Finding 4: where the knowledge comes from.** Share of paragraphs with each kind of grounding:

| | Human | Claude, ordinary requests | GPT-4 | GPT-4o |
|---|---|---|---|---|
| a named person or institution says it | 17% | 15% | 2% | 4% |
| a quotation of four or more words | 16% | 10% | 3% | 4% |
| a number or date | 50% | 32% | 30% | 9% |
| a name inside the sentence | 80% | 45% | 85% | 49% |
| none of these, nor a first person, hearsay or a hedge | 6% | 15% | 10% | 29% |

**Finding 5: morphology and tokens.** The words themselves are built alike, so none of this is used as a sign:

| | Human | Claude, same topics | Claude, ordinary requests |
|---|---|---|---|
| morphemes per word | 2.64 | 2.80 | 2.69 |
| subword tokens per word (o200k / BERTurk) | 2.24 / 1.57 | 2.32 / 1.58 | 2.29 / 1.55 |
| surprise per token under a Turkish GPT-2, bits | 5.1 | 4.8 | |
| words the analyser does not know (slips, foreign words), % | 2.8 | 0.8 | 0.5 |
| "-an" participles per 100 words | 2.0 | 1.8 | 1.3 |
| "ile" as a conjunction, per 100 words | 0.6 | 0.3 | 0.2 |

The last two rows show how people get their long sentences: with participles and with "ile" and "ve", not with commas.

**What did not hold up.** Closing a paragraph on a short sentence is more common in human text. Models do not repeat a predicate ending more than people. Rule of three is as common in human text as in current
models.

Limits: web text contains careless writing, the genres were assigned by address, the academic and review samples are small, and the current
models are all by one company. Read the numbers as a direction. The shape result does not come from careless web text: among 847 texts from newspapers,
Wikipedia, Wikinews and science sites it gave the same 16% false alarms.

## 2. Sentence shape by genre

15,853 whole texts, median and 10th-90th percentile. `scan.py --genre NAME` prints these next to the figures of your text.

| Genre | Longest sentence in every 12 | Sentences of 20+ words | Different words among 150 | Usual predicates |
|---|---|---|---|---|
| ansiklopedi | 29 (21-42) | 22% | 80% | -dı, -mıştır, -dır |
| haber | 30 (20-44) | 27% | 80% | -dı; -yor for what continues |
| kose | 27 (18-41) | 18% | 83% | all mixed |
| akademik | 27 (19-42) | 22% | 77% | -mıştır, -maktadır |
| popbilim | 30 (22-42) | 26% | 81% | -yor, -dı, -r, -dır |
| nasil | 23 (16-34) | 11% | 76% | -r, -dır, imperative |
| kurumsal | 31 (22-45) | 31% | 78% | -dır, -maktadır, -r, -yor |
| siber | 32 (24-48) | 32% | 79% | -dı, -yor, -r, -dır |
| sikayet | 27 (19-35) | 14% | 82% | -dı, with -yor |
| yorum | 28 (18-42) | 19% | 83% | all mixed |
| resmi | 44 (29-62) | 50% | 74% | -r, -dır |
| duyuru | 38 (26-55) | 40% | 79% | -dı, -dır, -acak |
| gezi | 26 (19-41) | 18% | 81% | -yor, -r, -dı |
| blog | 26 (17-41) | 15% | 83% | all mixed |
| hikaye | 20 (13-32) | 5% | 83% | -dı, some -mış |
| konusma | 33 (21-50) | 27% | 82% | -dı, -dır, -yor |
| **Models, every genre** | **19** | **5%** | **87%** | |

The figures were computed twice, on separate web samples, the second with 11,969 texts. In 13 of 15 genres every median came back within three points. The
exceptions: stories (the first sample was mostly one author, Ömer Seyfettin; longest sentence 18, then 22) and the share of 20-word sentences in
encyclopedia entries. There was no second sample for speeches, so that row (51 texts) is the least certain.

The model row hardly moves from genre to genre. That is the finding: **models write every genre in the sentence of a short story.**

**Use this table to judge, not to rewrite** (section 3).

## 3. What happened when we used the figures to rewrite

In every round writers used either this skill as it was before the measurement ("old") or the current draft ("new") on texts nobody had tuned on, and
judges compared the results without knowing which was which. Writers and judges were Claude models. "Better" is the quality of the writing.

| Round | What the draft said | Better: new / old / tie | Closer in meaning: new / old / tie |
|---|---|---|---|
| 1 | bring the longest sentence up to the human range | 4 / 19 / 7 | 10 / 5 / 15 |
| 2 | shape is only a diagnosis | 8 / 14 / 8 | 9 / 10 / 11 |
| 3 | first decide how much to touch | 8 / 14 / 4 | 15 / 5 / 6 |
| 4 | leave what reads well | 7 / 21 / 0 | 17 / 5 / 6 |
| 5 | test every sentence | 9 / 10 / 3 | 6 / 13 / 3 |
| 6, chatbot answers only | one plain sentence per claim | 12 / 5 / 3 | 17 / 1 / 2 |
| 7, all 16 genres | the same | 8 / 1 / 4 | 1 / 2 / 10 |
| 8, with English | keep the job of the text | 6 / 14 / 0 | 10 / 7 / 3 |
| 9-11, with English | rebuild when a third of the sentences fail; keep the claim, drop the frame; last pass | 41 / 40 / 3 | 43 / 21 / 20 |
| 12 | the same, with one word put right | 13 / 10 / 1 | 8 / 12 / 4 |
| 13 | the same, small clarifications | 15 / 8 / 1 | 6 / 13 / 5 |
| 14 | plus: go through the source sentence by sentence | 21 / 3 / 0 | 15 / 4 / 5 |

In the later rounds the judges were also asked which version leaves less that sounds generated. In rounds 9 to 11 they preferred the old one, 44 to 16. Then a
reviewer noticed that the draft said "keep the claim and *leave* the frame", which can be read as leaving the frame alone. With "remove" in its place
rounds 12 to 14 went to the new version: 11 to 7, 14 to 4 and 13 to 5, the rest ties. The freer rewrites lost more of the source, so before round 14 the
check of the source, sentence by sentence, was added.

What this shows: **the present version writes better Turkish than the old one and keeps the meaning better.** Round 14 is the only one that tested exactly
this text, with 12 sources, 24 comparisons and two judges, so take the direction from it and not the size. In
English nothing was gained: eight texts, one judge, better 3 to 5, closer in meaning 4 to 3, less machine-like 3 to 2.

The failures taught more than the figures. Round 1 produced glued sentences: a long sentence is what is left when someone had a lot to say at once, it
cannot be added later. Round 2 cut "oysa", "yine de" and asides because they stood on the list of signs. Round 4 handed weak texts back almost
unchanged. The judges' remarks on single sentences became sections 1.6 and 2 of turkish.md.

Writing from nothing was checked once, without a comparison to the old version: for eight one-line requests the skill invented no person, year or
customer count, left blanks for what it did not know and asked. Without the skill, models had invented all three for requests of the same kind.

### From rules to guidelines

The version of round 14 failed on security copy thought in English. It kept phrases such as "zinciri kesen" (Turkish breaks a
chain; in 7 million words of human text "zincir" is broken or snapped 19 times and never cut) and "iş etkisi". Repeated three times, it kept
them three times. Four causes:

1. The section on translated text covered commas and number formats, not which verb goes with which noun.
2. "Keep the terminology" and "keep the author's words" protected the calques. A phrase that looked professional was taken for a term.
3. The skill was built as sign and replacement, so the writer repaired the source sentence and never left it.
4. The trials could not show it: the test texts were written in Turkish by models, the judges were models, and closeness to the source counted as merit.

We tried two cures on 18 new texts with 123 planted calques. A fuller rule list and a list of calques helped with the loud ones and not at all with the subtle ones. Guidelines that
ask the writer to understand, put the source away, tell it and then compare did better on both. Average of two judges:

| | Old rules | More rules | Guidelines |
|---|---|---|---|
| Translated phrases left, 54 subtle ones | 17 | 16.5 | 11 and 10 (two writers) |
| Claims lost or changed, same texts | 3.5 | 4 | 3.5 and 2 |

The first draft of the guidelines changed claims about three times as often as the old rules; the present wording of "Compare" repaired that. On ordinary Turkish texts guidelines
against round 14: better 5 to 7, closer in meaning 7 to 3, less machine-like 9 to 2. English: level. A last addition, on Turkish words
used in an English sense, brought the 54 down to 3 (old rules 13, earlier guidelines 8; one judge, one writer, and a set we had seen by then), with 7 claims
shifted against 4. A set of 8 texts with 53 planted calques that nobody had seen,
with two writers and two judges, confirmed it: 5 and 3.5 left against 14 with the old rules, and 9.5 and 2 claims shifted against 0.5 (averages of the judges; nothing
was changed after this test). On a further unseen set with
50 calques the same version left 10, so expect one in twelve to one in five. A more cautious wording ("could the sentence be false while the source is true?") was tried
there: claims shifted fell from 7.5 to 4.5 and 1, calques left rose from 10 to 11.5 and 14.5, and both judges ranked it lower on most texts. It was not adopted.
Later eight findings that had been left out of the guidelines were added to them (quotations, double doubt, rows of
examples, the returning object, pet words, email and LinkedIn, piles before the noun, even sentence endings). Against the version without them, on 20 texts used before, one judge:
better 11 to 7, closer in meaning 11 to 5, less machine-like 8 to 5.
So calques still get through and freer telling still moves a claim now and then: a reader who knows the trade should look over such texts.

**A warning about such judges.** A judge of the same kind told 32 texts by people and models apart without a mistake and yet gave the model texts 8.0 for
naturalness and the human ones 5.2. "Natural" from a model partly means "polished like a model". Trust its remarks about single sentences more than
its totals, and a human reader more than both.

**Safety checks of the final version.** Fifteen texts by people, one each in 15 genres, went through rewrite mode: on average 92% of the words stayed. The
complaint was left alone, the story got one spelling back, the contract two; only two badly translated texts were rewritten. In review mode 43 texts
were judged in all, 27 by people, 17 of these picked because their shape is narrow: none was taken for a model's. Six texts by models were still recognised
after the skill had rewritten them. So the skill makes a text better; it does not hide where it came from.
