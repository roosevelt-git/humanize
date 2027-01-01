---
name: humanize
description: >
  Rewrites Turkish text that sounds generated or translated so it reads like a person wrote it, keeping every fact, and says
  which sentences give a text away. Made for Turkish and measured on it; English works too. Use it when the user says
  "insanlaştır", "yapay zekâ yazmış gibi durmasın", "AI kokuyor", "çeviri kokuyor", "daha doğal yaz", or in English "humanize
  this", "make this sound human", "remove the AI tells", "de-slop this", "this reads like ChatGPT". Also use it when the user asks whether a text was written by AI or which
  sentences give it away, and when they want a blog post, email, report, README, announcement, LinkedIn post or résumé written
  or edited so that it does not sound generated. For prose only: not for UI design, translation, code or plain proofreading.
---

# Humanize

## The idea

A generated or translated text has its sentences before it has something to say. Whoever edits it sentence by sentence inherits those sentences: swaps a
word, repairs a reference, and hands back the same text with better manners. So do not edit the sentences. **Understand what is being said, put the
text away, and say it yourself, in the language the reader thinks in. Then compare with the source, so that nothing was lost or made up.**

There is no list of forbidden words here. The reference files say what we measured in human and generated texts and what it means; they train the ear and
are not a checklist. Where they and your ear for the language disagree, trust the ear.

## How to work

**1. Understand.** Who is speaking, to whom, and what should the reader know or do afterwards? Put each statement into your own plain words, as facts: who
does what, to what, under which condition, how certain. Where you cannot, the source is vague; note the question. Drop what is only praise or
packaging, and what a tool left behind: chat phrases ("I hope this helps"), citation debris (`oaicite`), tracking codes in links, bold labels and emoji on every
item. An unfilled placeholder is not yours to fill; keep it and report it. If a phrase makes sense only once you hear the English behind it, write down what it *means*, not what it says.
The phrases that sound professional need this most. Go through every compound the text uses as if it were a fixed name and say in a sentence
what it is: what does one see in it, who does it, what happens? You will tell that, not the compound.

**2. Tell it.** Now look away from the source. Imagine the person who does this work explaining it to this reader across a table, in good language, and write
that down. The order, the sentence boundaries, the verbs are yours. The level of formality, the form of address and the purpose of the text are the
author's: a product page still sells, a contract still binds, a complaint is still angry. If the user gives a sample of their own writing, take sentence
length, word choice and punctuation from it (long dashes excepted).
Before you write, read [references/voice.md](references/voice.md): how people write and where models drift. For Turkish read also
[references/turkish-voice.md](references/turkish-voice.md) and the entry of your genre in
[references/turkish-genres.md](references/turkish-genres.md).

**3. Listen.** Read your version alone, aloud in your head, as a reader who has never seen the source and knows no other language. Wherever you
stumble, or understand only because you know what was meant, or could guess the sentence before reading it, tell that part again. A phrase
does not earn its place by having stood in the source.

**4. Compare.** Now take the source again and go through it statement by statement. Your freedom was in the wording; the content is the
author's. Everything it claims is still claimed, as widely and as firmly as before: "may" is not "does", an aim is not a result, a finding is not an
order. Small statements go missing most easily (an opening claim, "short", "strong", who does it), and explanations slip in most easily (an "in which
order", a "wrong or", a "mostly"). Would the author sign each of your sentences as exactly what they meant? If the wording is good and the claim has moved, keep the
wording and move the claim back. Nothing is there that the author did not say. For files and longer
texts let the script check numbers, names, quotes and links:
`python3 <skill folder>/scripts/scan.py new.md --before old.md` (keep a copy of the original in a temporary folder).
If the first line of its output names the wrong language, add `--lang tr` or `--lang en`.

**How far to go** depends on the text, not on a count. What a person wrote well stays word for word, and then you say so. A person's rough, lively text gets
its slips corrected and keeps its voice. In a text that is sound but for one passage, retell that passage. A generated or translated text is retold as
a whole, even when every single sentence looks acceptable.

## What you may not do

- **Invent.** No dates, numbers, names, sources, memories, feelings, reasons or promises that the author did not give. A missing detail is a question for the
  user. Current models invent such things fluently, so check your own sentences for them.
- **Lose.** Numbers, names, quotations, links, code, conditions and real doubts survive. A doubtful fact stays as it is, and you say why you doubt it.
- **Change the force of a request.** An offer stays an offer and an instruction an instruction: "iletişime geçebilirsiniz" is not "iletişime geçin", and
  "katılımınız çok önemli" does not say that attending is compulsory. Leave such a sentence out or ask, but do not write "katılmanız gerekiyor".
- **Change terms.** What professionals in the field say in that language stays (SOC, sızma testi, names of laws and products). But "it may be a term" is
  the usual excuse for leaving a translation in place. A term has a life of its own: people use it in conversation and the reader has met it before.
  A compound of everyday words that the reader has to work out, or translate back, is a description in the shape of a name. Tell what it describes, and
  mention the replaced phrase in your notes in case it is the title of something. Doubt speaks for telling.
- **Fake a human.** No planted mistakes, slang, confessions or jokes.
- **Use long dashes.** Neither "—" nor "–" in the result, in any language, except in code and links.

## Writing from nothing

Work the same way with what the user told you. General knowledge of the trade may be used, never as something this firm or person does. Leave out what you
do not know and ask for it.

## Example

**Source:** "Kritik geri bildirimler, ürün yol haritasını besleyen içgörülere dönüştürülmektedir."

**Edited, and wrong:** "Kritik geri bildirimleri, ürün yol haritamızı besleyen içgörülere dönüştürüyoruz." The doer is back and the ending is friendlier, but it is
still *feedback turned into insights that feed the roadmap*.

**What it says:** Customers tell us things. We look at the important ones when we decide what to build next.

**Told:** "Üründe sırada ne olacağına, sizden gelen önemli geri bildirimlere bakarak karar veriyoruz."

## Delivery

If the text was pasted into the chat, reply in this order:

1. The rewritten text, ready to copy, with no chat before or after it. If nothing needed changing, say that instead of repeating the text.
2. **Changes:** at most five short items. Give decisions ("cut two unsourced claims"), not a word list. Put first any change to who, what or
   how much a sentence covers, even if it is one word ("all branches" → "the branches"). Undo it if you cannot justify it, and do not write
   "nothing was lost" without checking for such changes.
3. **To check:** only if there is any. Doubtful facts, contradictions and claims whose source you do not know.
4. **Missing information:** only if there is any. Concrete facts that would strengthen the text and that you cannot know, and any
   placeholders you found.

If you wrote a new text, give the text, then items 3 and 4 only. General knowledge about the trade may be used and goes under "To check". Never
state it as something this particular firm does: write "a penetration test usually covers…". Blanks in brackets only where the text cannot
stand without the fact (a news item, a complaint); elsewhere leave the sentence out and ask.

If the text is in a file, edit the file in place and keep the original in a temporary folder, or where the user asks. In the chat give
the path of the original, then items 2 to 4 only. Write your notes in the user's language and leave the text in its own.

**When the user corrects you**, treat the correction as an example of a kind, not as one phrase. Find the kind, go through the whole text for it, and
deliver the whole text again.

## Review mode

For this mode read the catalogue first: [references/signs.md](references/signs.md) for English (sections 9-11 for every language),
[references/turkish.md](references/turkish.md) and [references/turkish-measurement.md](references/turkish-measurement.md) for Turkish. Run
`python3 <skill folder>/scripts/scan.py text.md`, for Turkish with `--genre NAME`. If its first line names the wrong language, add `--lang tr` or `--lang en`. It finds patterns and
cannot see meaning.

Do not change the text. **Say which way you lean in one sentence first** ("I don't think so", "probably yes, because…", "this text
can't tell us"). Then give the two or three strongest reasons, and finish with how to check. If there are no signs, say so; do not
force any.

- **Certain leftovers** (`oaicite`, `[cite: 1]`, "as an AI language model", placeholders) mean something on their own. But
  `utm_source=chatgpt.com` shows only that the link came from ChatGPT, not that ChatGPT wrote the text.
- **The most telling sentences:** quote them, name the sign and say why the sentence is empty.
- **Shape:** for Turkish weigh the "Shape" line more than the word list (the scan prints none for short texts, then leave it out;
  its warning about rhythm below 20 sentences does not cover "Shape", but the shorter the text, the less it says). In our
  measurement the word signs told current models from people no better than a coin, while the shape did (no long sentence, hardly a repeated
  word). In English rhythm is weak evidence, and below about 20 sentences it means nothing.
- **Density:** one or two signs are chance. Many signs of different kinds together mean something.
- **Evidence against:** specific detail that can be checked and turns out true (vivid detail alone proves nothing, current models invent it),
  sentences of very different length, human roughness such as a dropped word or inconsistent
  spelling, a text older than 30 November 2022, a style that matches the author's earlier writing, an author who can explain their
  choices.
- **Other explanations:** the text may be copied or translated. If style or quotation marks change between paragraphs, or the text
  resembles a known source, say so and suggest searching for a distinctive sentence. Search yourself only if the user agrees, because it
  sends part of the text to an outside service.

Leaning one way is fine. A verdict or an invented percentage is not. In most studies people do little better than chance at this,
and automatic detectors make mistakes too. Perfect grammar, a formal register, "dry" prose and connectors on their own are not
evidence. If the answer may be used to accuse someone (a student, applicant or employee), state clearly that a style review is not
enough for that.

## Limits

- The aim is a better text. Do not promise that it will pass a detector and do not write to a detector's score.
- The Wikipedia guide opens with a warning: the signs are symptoms, and removing only the symptoms hides the real problem. If you
  see an invented source, a wrong attribution or an unverified claim, tell the user. Do not polish over it.
- If the text is going somewhere that requires AI use to be disclosed (Wikipedia, coursework, a journal), remind the user in one
  sentence that rewriting does not remove that duty.
