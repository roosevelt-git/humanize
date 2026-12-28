---
name: humanize
description: >
  Finds the signs of AI writing in a text and rewrites it so it reads like a person wrote it, keeping every fact. Works on
  English and Turkish; based on Wikipedia's "Signs of AI writing" guide. Use it when the user says "humanize this", "make this
  sound human", "remove the AI tells", "de-slop this", "this reads like ChatGPT", or in Turkish "insanlaştır", "yapay zekâ yazmış
  gibi durmasın", "AI kokuyor", "daha doğal yaz". Also use it when the user asks whether a text was written by AI or which
  sentences give it away, and when they want a blog post, email, report, README, announcement, LinkedIn post or résumé written
  or edited so that it does not sound generated. For prose only: not for UI design, translation, code or plain proofreading.
---

# Humanize

## What goes wrong

A language model leans towards the likeliest sentence. Rare, specific facts drop out and praise that would fit any subject takes
their place: "inventor of the first train-coupling device" turns into "a revolutionary titan of industry". The text gets vaguer
and louder at the same time. Most of the signs below come from that drift.

So swapping words does not help. Replace "plays a pivotal role" with "serves a key function" and the sentence is as empty as
before, and the reader can tell. Ask of every sentence: **what does the reader learn here?** If there is something, say it
directly. If there is nothing, delete the sentence.

## What to protect

- **Add no facts.** Specific detail makes a text human; invented detail makes it false. Do not make up dates, numbers, names,
  sources, memories or opinions. Thanks, feelings, promises and reasons the author did not give count as inventions too. If a
  detail is missing, cut or simplify the sentence and ask the user for the detail when you deliver.
- **Lose no facts.** Numbers, names, quotes, links, code, conditions and real doubts stay. Do not turn "may" into "does", and do
  not strip the source from a sourced claim. What goes is *evaluation* ("this is very important"). A sentence that carries advice,
  a condition or a claim stays, in simpler words, even when it is general. To tell them apart, ask whether the sentence could turn
  out to be false and whether it stops making sense when you swap the subject. Two noes mean it is empty. ("Olive oil is a major
  part of the region's economy" could be false, so keep it and ask for the share.) Adjectives of praise about the author's own product
  ("powerful, flexible, lightweight") are evaluation, unless the text backs them with a fact. If the whole text is generalities, style will
  not save it: shorten it and say which concrete information is missing.
- **Keep the author's voice.** Do not change the level of formality, the form of address or the terminology. If the user gives a
  sample of their own writing, take sentence length, word choice and punctuation from it. In a chat message lower case and spoken forms
  ("idk", "bakıcam") are voice, not mistakes.
- **Do not fake humanity.** No deliberate typos, slang, "honestly", "let's be real", invented anecdotes or forced jokes. They are
  one more artificial layer.
- **No em dashes and no en dashes.** The result contains neither "—" nor "–", in any language, even if the original or the author's sample
  has them. Inside a sentence use a comma, parentheses, a colon or a new sentence. In ranges use a hyphen ("2019-2021"). Put dialogue in
  quotation marks. In a quotation replace the dash too, keep every word, and say so under "Changes". Only code and links keep theirs,
  because a change would break them. The scan lists what is left under "Formatting".
- **Do not overcorrect.** Lists of three and "additionally" are not banned. People use them; the problem is density. A
  text reduced to full stops, commas and equally short sentences is a sign of newer models.
- **Keep the force of a request.** "It is of great importance that staff contact the help desk" is an instruction. Write "staff
  need to contact the help desk", not a polite suggestion. Do not strengthen one either: "your participation is critical" does not say
  that attending is compulsory. Delete it or ask, but do not write "you must attend".
- **Report doubtful facts, do not fix them.** Leave the statement as it is and say why you doubt it when you deliver.
- **Leave good sentences alone.** If the scan is clean and the text already reads as if a person wrote it, say so and correct only
  spelling, punctuation, run-on sentences and plain slips such as a missing word. If a slip can be repaired in more than one way, leave it
  and ask. Keep the author's words. A synonym ("noticed" → "saw", "gözlemledik" → "gördük") does not make
  the text better, only less theirs.

## Steps

1. **Pick the mode.**
   - *Rewrite* (default): there is a text and it should read as human.
   - *Review*: "did AI write this?", "what gives it away?" Do not change the text; go to "Review mode".
   - *Write*: a new text is wanted. Write by the same principles, then apply steps 4 and 5 to your own draft.
2. **Get to know the text.** Language, genre, reader, purpose. Ask the user only if the answer would really change the result.
3. **Back up and scan.** First copy the original to a temporary folder; step 5 needs it. Then run the script in this skill's folder:
   `python3 <skill folder>/scripts/scan.py text.md`
   If its first line names the wrong language, add `--lang tr` or `--lang en`.
   The script finds patterns and cannot see meaning. Treat its list as hints and read the text yourself. For English read
   [references/signs.md](references/signs.md), for Turkish read [references/turkish.md](references/turkish.md). Review mode needs no
   backup, but also read sections 9-11 of signs.md. "Strong" in the output means the pattern is rare in human text; a single
   match can still be chance. For other languages the script only finds chatbot artifacts and formatting reliably, so rely on
   your own reading.
4. **Rewrite**, in this order: content (empty and inflated sentences), then language, then formatting. Work on whole paragraphs
   and avoid patching sentence by sentence. Once the empty sentences are gone, the order and the links between the rest change
   too, and the text usually gets shorter.
5. **Verify.** Compare with the backup:
   `python3 <skill folder>/scripts/scan.py new.md --before old.md`
   Account for every LOST and ADDED line and fix those you did not intend. The script checks only numbers, names, quotes and links,
   so compare claims, conditions and doubts yourself, sentence by sentence. Then read the new text from the top and ask "what still
   gives this away?" Fix what you find; one pass is enough. Getting the counter to zero is not the goal.
6. **Deliver.**

## What to look for and what to do

| Sign | Typical form | What to do |
|---|---|---|
| Inflated significance | *pivotal moment*, *testament to*, "önemli bir rol oynamaktadır" | Write the concrete effect, or delete |
| Importance label | *access control is another key area*, "güven bu işin temelidir" | Delete it and start with the concrete sentence that follows |
| Tacked-on commentary | *, highlighting…*, *, underscoring…*, "…önemini vurgulayarak" | End the sentence at the fact |
| Vague attribution | *experts argue*, *studies show*, "uzmanlara göre" | Name the source. If unknown: keep the claim and ask for the source when the argument depends on it, otherwise cut it and say so |
| Coverage instead of content | *was featured in…*, *X identified him as…* | State the information and move the source to a note or parentheses |
| Vague connection | *associated with*, *in connection with* | Name the relation: ran, founded, bought |
| Challenges and future | *despite these challenges*, "tüm bu zorluklara rağmen" | Keep a concrete problem, drop the formula |
| Needless hedging | *should be treated as… rather than…*, *it is important to note* | State a real doubt once, plainly |
| Negative parallelism | *it's not X, it's Y*, *not just X but Y*, "sadece X değil, aynı zamanda Y" | Say Y. Mention X only if someone actually believes it |
| Ornate verb | *serves as*, *boasts*, "olarak öne çıkmaktadır" | *is*, *has*, "-dır", "var" |
| Rule of three | *fast, secure and scalable* | Keep it if there really are three things, otherwise keep the one that matters |
| Flat rhythm | every sentence 10-15 words, every paragraph 3-4 sentences, examples in every sentence | Join connected thoughts, cut examples to one |
| AI vocabulary | *crucial*, *robust*, *seamless*, "kapsamlı", "bütüncül" | Delete, or write the concrete version |
| Formatting | **Bold header:** on every item, emoji, `---`, Title Case Headings | Plain paragraphs, simple lists where needed |
| Leftovers | *I hope this helps*, `[Your Name]`, `utm_source=chatgpt.com`, `oaicite` | Delete chatter and technical debris. Do not fill placeholders: leave them and report them, or delete them with their sentence if that sentence is empty anyway. In a template they belong, and only the sentences around them are edited |

Current models use fewer pet words but kept the structure. A text with a clean word list can still feel generated, so look at the
"Structure" line of the scan and check whether the text contains any numbers, names or events. Rhythm is weak evidence: the ranges for
human and model text overlap, and below about 20 sentences the figure means nothing.

The same goes for a formula in new words. Readers recognise the *job* a sentence does: "I'm happy to address any concerns" and
"I will gladly resolve any issues" are the same empty sentence.

Make room for what human writing has and model output lacks: *is* and *has*, plain verbs (*wrote*, *used*, *died*), definite
statements (*the first*, *the only*, *one of the best*), measured qualifiers (*very*, *perhaps*, *tends to*), sentences of different
lengths, parentheses and questions, and in English semicolons (in Turkish the model texts had more of those, see turkish.md). Use them
where the text supports them. Do not sprinkle them in.

## Example

**Original:** Founded in 2019, our company has grown into a dynamic team of 14 that plays a pivotal role in the logistics industry.
Our software isn't just a tracking tool — it's a comprehensive solution that enhances operational efficiency. 60% of our customers
reduced delivery delays in the first month, underscoring the value of our platform.

**Rewritten:** We started in 2019 and there are 14 of us. We make tracking software for logistics companies. In their first month,
60% of our customers reduced delivery delays.

**To ask the user:** How much shorter did the delays get? Which work does "operational efficiency" refer to?

## Delivery

If the text was pasted into the chat, reply in this order:

1. The rewritten text, ready to copy, with no chat before or after it. If nothing needed changing, say that instead of repeating the text.
2. **Changes:** at most five short items. Give decisions ("cut two unsourced claims"), not a word list. Put first any change to who, what or
   how much a sentence covers, even if it is one word ("all branches" → "the branches"). Undo it if you cannot justify it, and do not write
   "nothing was lost" without checking for such changes.
3. **To check:** only if there is any. Doubtful facts, contradictions and claims whose source you do not know.
4. **Missing information:** only if there is any. Concrete facts that would strengthen the text and that you cannot know, and any
   placeholders you found.

If the text is in a file, edit the file in place and keep the original in a temporary folder, or where the user asks. In the chat give
the path of the original, then items 2 to 4 only. Write your notes in the user's language and leave the text in its own.

## Review mode

Do not change the text. **Say which way you lean in one sentence first** ("I don't think so", "probably yes, because…", "this text
can't tell us"). Then give the two or three strongest reasons, and finish with how to check. If there are no signs, say so; do not
force any.

- **Certain leftovers** (`oaicite`, `[cite: 1]`, "as an AI language model", placeholders) mean something on their own. But
  `utm_source=chatgpt.com` shows only that the link came from ChatGPT, not that ChatGPT wrote the text.
- **The most telling sentences:** quote them, name the sign and say why the sentence is empty.
- **Density:** one or two signs are chance. Many signs of different kinds together mean something.
- **Evidence against:** unexpected specific detail, varied sentence length, human roughness such as a dropped word or inconsistent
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
