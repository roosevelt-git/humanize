# humanize

A skill for Claude Code (and other agents that read `SKILL.md`) that rewrites Turkish text that sounds generated or translated, so it reads like a person wrote it. It also tells you which sentences give a text away.

It is made for Turkish: the rules come from our own measurement of about 30,000 Turkish texts in 16 genres. English works too, based on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), but we do not develop that side further.

## Example

Before:

> Kritik geri bildirimler, ürün yol haritasını besleyen içgörülere dönüştürülmektedir.

After:

> Üründe sırada ne olacağına, sizden gelen önemli geri bildirimlere bakarak karar veriyoruz.

The first sentence is "feedback is turned into insights that feed the roadmap" in Turkish words. The second says what happens.

In English, before:

> Founded in 2019, our company has grown into a dynamic team of 14 that plays a pivotal role in the logistics industry. Our software isn't just a tracking tool — it's a comprehensive solution that enhances operational efficiency. 60% of our customers reduced delivery delays in the first month, underscoring the value of our platform.

After:

> We started in 2019 and there are 14 of us. We make tracking software for logistics companies. In their first month, 60% of our customers reduced delivery delays.

It then asks you how much shorter the delays got, because that number would help the text and it will not make one up.

## Install

Clone it and link the skill folder:

```sh
git clone https://github.com/roosevelt-git/humanize.git
mkdir -p ~/.claude/skills
ln -s "$PWD/humanize/skills/humanize" ~/.claude/skills/humanize
```

The scanner needs Python 3.9 or later and nothing else.

## Use

Say what you want in your own words:

- "şu yazı AI kokuyor, düzelt", with the text pasted or a file path
- "bunu yapay zekâ mı yazmış, nereden belli?" (it reviews and leaves the text alone)
- "bunun için bir duyuru yaz, yapay zekâ yazmış gibi durmasın"
- "humanize this"

You can also call it by name: `/humanize`.

## How it works

Swapping "pivotal" for "important" leaves the sentence as empty as it was, and mending a translated sentence leaves it translated. So the skill does not
work through a list of signs. It asks what the text says, puts the text away, tells it in the language of the reader, and then compares with the source.

It has to keep every number, name, quote, link and condition, and it may not add facts. When something is missing it tells you. When a claim looks wrong it leaves the claim in place and says why.

The lists of signs are still there, for the other question: "did AI write this?"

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

For Turkish, `--genre` compares the sentence shape with human texts of the same genre:

```sh
python3 skills/humanize/scripts/scan.py yazi.md --genre kose
```

It gives no "AI score". One sign proves nothing, and people use all of these phrases too.

## What the Turkish measurement found

We collected about 30,000 Turkish texts in 16 genres, from encyclopedia entries and contracts to complaints and short stories, all in versions from
before 2022. Against them we set 357 paragraphs and 96 full texts by current Claude models and about 4,000 paragraphs by GPT-4 and GPT-4o. Patterns were
chosen on one half and checked on the other.

- **Word lists age.** Phrases such as "deneyim sunar" or "eşsiz" stand in 43% of GPT-4o paragraphs, 3% of human ones and 2% of those by current Opus and
  Sonnet models. On whole texts by current models the strong word signs did no better than a coin.
- **Shape lasts.** Current models write every genre in sentences of up to about 20 words and rarely repeat a word. People go to 20 words in a story, 38 in
  a press release and 44 in a contract. 81% of model texts and 16% of human ones are narrow for their genre in both respects.
- **Vivid detail proves nothing.** Asked for a column or a company page, current models invent the neighbour, the founding year and the customer count.
- **Shape is a diagnosis, not a recipe.** A draft of this skill told the writer to lengthen sentences. Blind judges preferred the rewrites made without
  that rule, so it is gone.
- **Guidelines beat rules.** On subtle word-for-word translations from English a longer rule list changed nothing (17 of 54 left before, 16.5 after);
  guidelines brought it down to 10 or 11. Some still get through, and freer telling can shift a claim, so read the result. In English the skill is level with its first version.

The older belief that "-maktadır" is an AI habit is wrong for Turkish: on company pages 18% of human sentences end that way and almost none by current
models. Details, genre table and limits are in
[turkish-measurement.md](skills/humanize/references/turkish-measurement.md). Corrections and larger samples are welcome.

## Limits

- It does not promise to beat AI detectors and does not write to their scores.
- The scanner's comparison recognises a name only inside a sentence or in parentheses. If a name appears only as the first word of a sentence or after a colon and the rewrite drops it, you get no warning.
- The scanner tells only Turkish and English apart. Text in another language is taken for one of the two.
- A review can tell you which way a text leans. It cannot prove who wrote it, so do not use it to accuse a student or an applicant.
- If you must disclose AI use (Wikipedia, coursework, journals), rewriting does not change that.
- The current-model side of the Turkish measurement is one company's models, and the human side includes careless web text.
- English patterns come from the Wikipedia guide, and we have not measured how often they appear in human English beyond seven older Wikipedia articles.

## Files

```
skills/humanize/SKILL.md               the instructions
skills/humanize/references/signs.md    catalogue of signs, adapted from Wikipedia
skills/humanize/references/voice.md    how people write and where models drift
skills/humanize/references/turkish-voice.md  thinking in Turkish instead of translating
skills/humanize/references/turkish.md  catalogue of Turkish signs, for reviewing; punctuation
skills/humanize/references/turkish-genres.md  16 Turkish genres, email and chat: voice, source of knowledge, typical mistakes
skills/humanize/references/turkish-measurement.md  the measurement, for reviewing
skills/humanize/scripts/scan.py        the scanner
tests/                                 python3 -m unittest discover tests
```

## Thanks

Thanks to Mr.Gedik ([@h4ck2s3c](https://twitter.com/h4ck2s3c) on Twitter).

## License

The code and this README are under the [MIT license](LICENSE). The skill's text (`SKILL.md` and `references/`) adapts Wikipedia, so it is under [CC BY-SA 4.0](LICENSE-CC-BY-SA-4.0.txt), with credit to the contributors of [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). This project is not affiliated with Wikipedia or the Wikimedia Foundation.
