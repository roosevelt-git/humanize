# humanize

A skill for Claude Code (and other agents that read `SKILL.md`) that finds the signs of AI writing in a text and rewrites it so it reads like a person wrote it. It works on English and Turkish.

It is based on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), the field guide Wikipedia editors keep for spotting generated text. That guide covers English only, so the Turkish part comes from a small measurement of our own.

## Example

Before:

> Founded in 2019, our company has grown into a dynamic team of 14 that plays a pivotal role in the logistics industry. Our software isn't just a tracking tool — it's a comprehensive solution that enhances operational efficiency. 60% of our customers reduced delivery delays in the first month, underscoring the value of our platform.

After:

> We started in 2019 and there are 14 of us. We make tracking software for logistics companies. In their first month, 60% of our customers reduced delivery delays.

It then asks you how much shorter the delays got, because that number would help the text and it will not make one up.

## Install

As a plugin, inside Claude Code:

```
/plugin marketplace add roosevelt-git/humanize
/plugin install humanize@humanize
```

Or clone it and link the skill folder:

```sh
git clone https://github.com/roosevelt-git/humanize.git
mkdir -p ~/.claude/skills
ln -s "$PWD/humanize/skills/humanize" ~/.claude/skills/humanize
```

The scanner needs Python 3.9 or later and nothing else.

## Use

Say what you want in your own words:

- "humanize this", with the text pasted or a file path
- "did AI write this? what gives it away?" (it reviews and leaves the text alone)
- "write a release note for this, and don't make it sound generated"
- "şu yazı AI kokuyor, düzelt"

You can also call it by name: `/humanize` if you linked the folder, `/humanize:humanize` if you installed the plugin.

## How it works

Swapping "pivotal" for "important" leaves the sentence as empty as it was. The skill asks what each sentence tells the reader, states that directly, and deletes the sentence if there is nothing. Language comes second and formatting last.

It has to keep every number, name, quote, link and condition, and it may not add facts. When something is missing it tells you. When a claim looks wrong it leaves the claim in place and says why.

## The scanner

`scan.py` lists the signs with line numbers. With `--before` it also shows which numbers, names, quotes and links were lost or added in a rewrite. You can run it on its own:

```sh
python3 skills/humanize/scripts/scan.py draft.md
python3 skills/humanize/scripts/scan.py new.md --before old.md
```

```
Comparison: 233 → 122 words, certain+strong signs 21 → 0, placeholders 1 → 0
  Sentence length sd/mean 0.45 → 0.53 (a drop means a flatter rhythm)
  No difference in numbers, names, quotes or links.
```

It gives no "AI score". One sign proves nothing, and people use all of these phrases too.

## What the Turkish measurement found

We cut 12 Turkish Wikipedia articles from before June 2022 into 86 passages of about 18 sentences and compared them with 7 texts of similar length written by Claude Haiku.

| | Human, median | Model, median |
|---|---|---|
| Passages with a bare "…önemlidir / kritiktir" ("this is important") | 6% | 71% |
| Sentences of 25 words or more | 14% | 0% |
| Numbers per 1000 words | 37 | 0 |
| Parentheses per 1000 words | 4 | 0 |
| "-maktadır / -mektedir" per 1000 words | 5 | 0 |

The ending "-maktadır", often taken for an AI habit, was more common in the human texts. Even sentence length, another popular test, turned out to be weak: about one in five human passages of 20 sentences is as even as the average model text.

The sample is small, comes from one model and mixes genres, and the Turkish patterns were tuned on it. Treat the numbers as a direction. The ranges are in [turkish.md](skills/humanize/references/turkish.md). Corrections and larger samples are welcome.

## Limits

- It does not promise to beat AI detectors and does not write to their scores.
- The scanner's comparison recognises a name only when it stands inside a sentence. If a name appears only as the first word of a sentence and the rewrite drops it, you get no warning.
- A review can tell you which way a text leans. It cannot prove who wrote it, so do not use it to accuse a student or an applicant.
- If you must disclose AI use (Wikipedia, coursework, journals), rewriting does not change that.
- English patterns come from the Wikipedia guide, and we have not measured how often they appear in human English beyond seven older Wikipedia articles.

## Files

```
skills/humanize/SKILL.md               the instructions
skills/humanize/references/signs.md    catalogue of signs, adapted from Wikipedia
skills/humanize/references/turkish.md  Turkish patterns and the measurement
skills/humanize/scripts/scan.py        the scanner
tests/                                 python3 -m unittest discover tests
```

## License

The code and this README are under the [MIT license](LICENSE). The skill's text (`SKILL.md` and `references/`) adapts Wikipedia, so it is under [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt), with credit to the contributors of [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). This project is not affiliated with Wikipedia or the Wikimedia Foundation.
