# Catalogue of signs

Adapted from Wikipedia, [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), revision of
27 December 2026 ([oldid 1393530099](https://en.wikipedia.org/w/index.php?oldid=1393530099)), and its subpages *Style*, *Markup* and
*Signs of AI use in comments*, by Wikipedia contributors. Licensed under CC BY-SA 4.0, as is this file. The text is condensed and
reworded. The advice after each arrow and the notes marked "beyond Wikipedia" are ours; the guide itself only describes.

## Contents

1. Eras
2. Content
3. Language and grammar
4. Formatting
5. Text written for the user, not the reader
6. Technical debris
7. Citations
8. Comments, email, change summaries
9. Signs of human writing
10. What does not count as evidence
11. Limits of detection

## 1. Eras

The signs change with the models. Give more weight to those that fit the time the text was written.

| Period | Typical signs |
|---|---|
| 2023 to mid-2024 | *delve, tapestry, testament, intricate, pivotal, vibrant, boasts, garner, meticulous, underscore, Additionally*; promotional tone; "In conclusion"; *it's important to note*; knowledge cutoff notices |
| Mid-2024 to mid-2025 | *align with, enhance, fostering, showcasing, highlighting, crucial*; em dashes; bold; emoji headings |
| Mid-2025 to mid-2026 | *emphasizing, enhance, highlighting, showcasing*; stress on media coverage and sources |
| Since mid-2026 | hedging (*should be treated as … rather than …*); sources that *identify* something; vague connection (*associated with*); no em dashes at all, only full stops and commas |

## 2. Content

**Significance, legacy, broader trends.** An ordinary detail becomes a symbol of something larger. *stands/serves as, is a testament
to, pivotal/crucial/key role, underscores its importance, reflects broader, enduring legacy, setting the stage for, marks a shift,
turning point, evolving landscape, indelible mark, deeply rooted, part of the wider.* Sometimes the text first admits the subject is
minor and then inflates it anyway ("Though it saw only limited application, it contributes to the broader history of…"). For species,
ecosystem role and conservation status get inflated. → Write the concrete effect if there is one, otherwise delete.

**It shaped the discussion.** *has shaped discussions about, sparked debate, prompted broader reflection*, usually followed by a list of
three. → Who said what, and where? If there is no answer, delete.

**Coverage and sources.** *independent coverage, featured in, profiled in, national media outlets, maintains an active social media
presence.* The text describes publications about the subject, not the subject. → Say what the publication reported and drop the rest.

**A source that "identifies".** *The article identified Hirn as…, His CV also records…, is listed in.* An undisputed fact is reported like
testimony. → "Hirn was the union's attorney." The source goes in a note.

**Superficial analysis.** A comment tied to the end of the sentence with *-ing*: *, highlighting…, underscoring…, reflecting…,
ensuring…, contributing to…, fostering…* It is sometimes pinned on a named source that never said it. → End the sentence at the fact.
If the comment is the source's own, ask the user to confirm it.

**Vague connection.** *associated with, connected to, in connection with.* "Was associated with leadership of X" → "ran X". If the relation
is unknown, ask.

**Vague attribution and overgeneralising.** *Experts argue, observers have noted, several publications* (when there is one), *such as* (when
the list is complete). → Name the source and get the count right.

**Challenges and future.** *Despite its [praise], X faces several challenges… Despite these challenges…* and then an upbeat ending. The
formula is the sign, not the mention of problems.

**Hedging and instructions for use.** *should be treated as tradition rather than evidence; does not establish that…; based on available
information; not widely documented; should not be confused with.* The older form is *it's important to note*. Missing information gets
filled with guesses ("likely…"), and a person "keeps personal details private". → State a real doubt once, plainly. Leave out what
is not known.

**"Awards and Recognition".** Section titles of the form "X and Y", this one above all. → Choose a title that carries the content, or
dissolve the section.

## 3. Language and grammar

**AI vocabulary.** *Additionally, align with, boasts, bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering,
garner, highlight* (verb)*, interplay, intricate, landscape* (abstract)*, meticulous, pivotal, robust, showcase, tapestry* (abstract)*,
testament, underscore* (verb)*, valuable, vibrant.* They travel together: where there is one there are others. Grok also overuses
*causal, empirical, correlate*. Take the list literally, because the synonyms are not overused. Even so, a synonym does not fill an
empty sentence.

**Avoiding "is" and "has".** *serves as, stands as, functions as, represents, boasts, features, offers, holds the distinction of being,
refers to, began his career as, ventured into politics as a candidate.* → *is, has, was.*

**Negative parallelism.** Three forms: *not just X, but also Y*; *it's not X, it's Y* or *no X, no Y, just Z*; *Y rather than X* (common in
newer models). It can stretch over several sentences. → Say the positive part.

**Rule of three.** Three adjectives or three short phrases make thin analysis look complete. It is a stronger sign where nobody bothers
with style, such as a commit message.

**"A, particularly B".** *the guidelines, particularly the ones on notability* → *the guidelines on notability.*

**Elegant variation** (older models). One person becomes "the artist", "the master" and "the creative genius" in turn. → Repeat the name or
use a pronoun. Schools in Italy, among others, teach pupils to avoid repetition, so this proves nothing alone.

**Defining the title.** *"List of songs about Mexico" is a curated compilation…*, *X refers to…* → Start with the subject itself.

## 4. Formatting

- Every Main Word Capitalised in headings. Sentence case is more natural.
- Mechanical bold, with the same term emphasised every time.
- `- **Header:** text` lists. → Turn into a paragraph, or drop the bold header.
- Emoji in front of headings or list items.
- `---` between sections, skipped heading levels, headings with no text under them.
- Two- or three-row tables that could be a sentence.
- Curly quotes and apostrophes (ChatGPT, DeepSeek). Word, macOS and iOS make them too, so they prove nothing alone.
- Em dashes (2022 to September 2026), spaced and used for sales-style emphasis. In July 2026 Claude was the only model that used them more
  than professional writers. Their complete absence is a sign of newer models. → Replace all of them, and en dashes too (see
  SKILL.md). Do it with varied punctuation, not only with full stops and commas.

## 5. Text written for the user, not the reader

- Chat: *I hope this helps, Certainly!, You're absolutely right!, Would you like…, let me know, here is a…*
- Instructions: *If you plan to add this…*, HTML comments like `<!-- Verify before publishing -->`, "drafting note", "source audit".
- Placeholders: `[Your Name]`, `INSERT_SOURCE_URL`, `2025-XX-XX`, `example.com/article1`.
- Knowledge cutoff and refusal: *as of my last knowledge update, as an AI language model.*
- Closings that repeat the text: *In summary, In conclusion, Overall.*

→ Delete chat and instructions. Do not fill placeholders: leave them and report them, or delete them with their sentence if it is empty
anyway. In a real template keep the placeholders, and leave the wording of contracts and official forms alone.

## 6. Technical debris

| Source | Debris |
|---|---|
| ChatGPT | `contentReference[oaicite:0]`, `oai_citation`, `turn0search0`, `utm_source=chatgpt.com`, `utm_source=openai` |
| Copilot | `utm_source=copilot.com` |
| Gemini | `[cite: 1]`, `[span_1](start_span)`, `<mark>` |
| Grok | `grok-card`, `grok_render_citation_card_json`, `referrer=grok.com` |
| DeepSeek | `【85†L261-269】` |
| Perplexity | `[attached_file:1]`, `[web:1]`, `ppl-ai-file-upload` |
| Not identified | `:::writing{variant="document" id="12345"}` |

`**bold**`, `##` and code fences pasted where Markdown is not rendered are a sign as well. Markdown itself is not; developers use it all the
time. When you delete a citation marker, tell the user that the claim now has no source.

## 7. Citations

- Several links that never existed, or links to a site's home page where an article is cited.
- Invalid DOIs or ISBNs, or a DOI that leads to a different paper.
- Books cited without pages, or for something the book does not say.
- Sources listed but never used in the text.

→ Editing the prose does not solve these. Mark the doubtful source and check it if the user wants. Never invent a replacement.

## 8. Comments, email, change summaries

- Letter formulas: *I hope this message finds you well, I am writing to, Thank you for your time and consideration*, a "Subject:" line in the
  body.
- Assurances: *I am committed to, I assure you, I have carefully reviewed, moving forward I will ensure.*
- Understanding: *I understand your concerns regarding…, I understand the importance of…*
- Half an apology: *I apologize for any inconvenience this may have caused.* → Say what happened and apologise for that.
- Passing the ball back: *If there are specific issues, please point them out. I'd be happy to…*
- Also *To clarify,*, *respectfully*, *concrete examples*, and a short comment split into titled sections.

**Change summaries.** *Improved clarity, flow, and readability; ensured compliance with…; while preserving the original meaning; addressed
reviewer feedback; added sourced content.* People do not list what they left alone or state the obvious. → Say what you changed and why.
*Beyond Wikipedia:* the same formula turns up in commit messages, pull requests and release notes.

Newer texts say these things in other words. Look at the job the sentence does.

## 9. Signs of human writing

- Plain *is* and *has*: *there is a, it has a.*
- Plain verbs: *wrote* (not *authored*), *moved* (*relocated*), *used* (*utilized*), *tried* (*attempted*), *died* (*passed away*).
- Definite statements: *one of the best, the only, the first.*
- Qualifiers: *very, perhaps, tends to.*
- The occasional roundabout phrase: *in order to, as a result of, the fact that.*
- The author can explain their choices. The text is older than the launch of ChatGPT (30 November 2022).

## 10. What does not count as evidence

Perfect grammar. Formal, academic or "fancy" prose. Bland or "robotic" prose. A mix of formal and casual. Connectors on their own. Missing
sources. Odd formatting, or flawless formatting.

## 11. Limits of detection

- In one 2025 study people did no better than chance. With German theses they recognised 57% of AI texts and 64% of human ones. In a preprint,
  experts who use language models a lot caught 90% and wrongly flagged 3.3% of human texts.
- Automatic detectors (GPTZero, Pangram) beat chance but have error rates that matter. Paraphrasing and changes to formatting throw them off.
- People's language is moving towards that of the models, so the line is blurring.
- Style differs from model to model. The marks of one may be missing in another.
