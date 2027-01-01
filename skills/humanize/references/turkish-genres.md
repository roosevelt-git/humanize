# Turkish by genre

What counts as natural depends on the genre. A 38-word sentence is ordinary in a press release and odd in a short story. "-mıştır" belongs in
an encyclopedia and not in a blog. So decide the genre first, then judge the text against that genre, not against "human Turkish".

Source: about 30,000 Turkish texts from before 2022, compared with texts that Claude models wrote on the same topics or from ordinary requests.
How it was measured, and the sentence shape of each genre, is in [turkish-measurement.md](turkish-measurement.md). The figures describe what people
did, good and bad writers alike. Section 3 is the exception: it was not measured. They are no target. Read an entry as a portrait of the genre: hear
the voice, then write; the entries are no list of steps.

## 1. Choosing the genre

Ask two questions before touching a sentence: **who is speaking**, and **how do they know what they say?** The genre follows from the answers.

| Family | Genres (`--genre` name) | Who speaks | Where the knowledge comes from |
|---|---|---|---|
| Record | encyclopedia (`ansiklopedi`), academic (`akademik`), rules and contracts (`resmi`) | nobody visible | sources, a method, an authority |
| Report | news (`haber`), notice or press release (`duyuru`) | the newsroom or institution, then named people | named people, quoted |
| Explanation | popular science (`popbilim`), how-to (`nasil`), security and tech (`siber`) | someone who knows, to someone who does not | studies, experience, the product |
| Persuasion | corporate page (`kurumsal`), speech (`konusma`) | "biz" | the speaker's own work or side |
| Opinion | column (`kose`), review (`yorum`) | a named "ben" | what I saw, read, heard, think |
| Experience | blog (`blog`), travel (`gezi`), complaint (`sikayet`) | "ben" | it happened to me |
| Fiction | story (`hikaye`) | a narrator | the narrator's angle |

Emails, work messages and chat are in section 3.

If a text mixes two (a corporate blog post, a news-like announcement), take the genre of the place where it will be read. If you cannot tell and
the choice changes the result, ask.

The most common mistake is a text whose words fit the genre and whose **voice does not**: a column nobody in particular wrote, a complaint
that reads like a petition drafted by a lawyer, a corporate page that talks like an encyclopedia.

## 2. The genres

"Models" here means current Claude models, writing on the same topics or from a one-line request. Shares of whole texts for models rest on six texts
per genre, so read "half" as "often". Where no figure stands, the remark comes from reading the texts side by side. What only older models do is
marked.

### Encyclopedia (`ansiklopedi`)
- **Voice and knowledge.** No visible author. Dates, names, places, dry order. People leave facts unweighted; the reader decides.
- **Models** weigh them ("bu başarı … ilk işaretiydi", "rekabetin temelini attı") and round a paragraph off with meaning. They prefer
  "-mıştır" and "-dır" where people write plain "-dı" (56% of human sentences, at most 14% of model ones).
- **Do:** end at the last fact. "-dı" is fine for events. Keep one name for each thing.

### News (`haber`)
- **Voice and knowledge.** The reporter knows nothing alone; everything comes from someone with a name and a title.
- **Models** let a crowd talk: "uzmanlar belirtiyor", "yetkililer vurguladı". They paraphrase with *belirtti, vurguladı, dikkat çekti, ifade etti*
  four to five times as often as people do. When no source is given they invent a named speaker with a neat quotation.
- **Do:** name the speaker or ask who it was. If the text has a real quotation, keep it whole. "Dedi" may be repeated.

### Column (`kose`)
- **Voice and knowledge.** One person with a position. "Bildiğim kadarıyla", "duyduğuma göre", "yanılmıyorsam" show how sure they are. They argue
  with someone by name, wander off, come back, and leave questions open.
- **Models** oppose "X değil, Y" (about four times as much "değil" as people) and open on a staged scene (turkish.md, 1.2): half of their columns began
  with "geçen hafta", "geçen salı" and the like, 6% of the human ones. Given keywords to use, they also close on a maxim.
- **Do:** keep the author's own position and doubts in the first person. If the text has no position, ask for it. Delete the maxim.

### Academic (`akademik`)
- **Voice and knowledge.** The method speaks. What was measured, on how many, when, with what result.
- **Models** report *that* there was a result: "önemli ipuçları sunmaktadır", "belirleyici olduğu görülmüştür". People write "4,5 kat daha
  fazla etkili olduğu saptanmıştır" and put terms, dates and sample sizes in parentheses, which models hardly use.
- **Do:** keep "-maktadır" and "-mıştır"; they are correct here. Put the finding and its size in place of the comment on it. If the figure is
  missing, ask.

### Popular science (`popbilim`)
- **Voice and knowledge.** An enthusiast who names the study, the researcher, the number of mice.
- **Models** use few real names (about 1 to 2 per 100 words, people 6), oppose "X değil, Y" three times as often, and finish on what the topic
  teaches us about life. Older models also write "araştırmalar gösteriyor ki".
- **Do:** name the study or ask for it. Keep a digression that is in the source.

### How-to and recipe (`nasil`)
- **Voice and knowledge.** Someone who has done it. "Ben yaprak badem kullandım ama bütün badem varsa…" People mix "-ın", "-ebilirsiniz", "-r"
  and "gerekir", repeat the name of the thing in every step (76% different words), and say what goes wrong.
- **Models** give one imperative after another (about half of all sentences against a fifth), all the same
  length, and add "unutmayın" (a third of the texts, people 5%).
- **Do:** steps that are done in one go may share a sentence ("soğanı kavurup salçayı ekleyin"). Keep warnings that protect someone.

### Corporate page (`kurumsal`)
- **Voice and knowledge.** "Biz", who we are, what we do, where, for whom. Human pages are often clumsy and full of praise themselves, so do not
  take them as a model of quality. What they have is the inventory: square metres, brands, districts, certificates, the founder's name.
- **Models** write values instead ("kalite, güven ve özen"), hold "-yoruz" from start to end (people alternate it with "-dır",
  "-maktadır" and "-r"), and, asked for a page without data, **invent** a founding year (four of six did), a team size and a customer count.
- **Do:** state service, scope, place, conditions. Any figure you cannot trace to the user goes to "To check". "Sunmaktayız" is common here
  and may stay; "yapıyoruz" is lighter.

### Security and technology (`siber`)
- **Voice and knowledge.** Product and version names, dates, CVE numbers, who found it. Long sentences (32).
- **Models** give the textbook definition, a list of three measures and a sentence saying that they matter (a third of the texts, people
  13%).
- **Do:** start with what happens or what is done. Terms stay as professionals say them (log, SOC, sızma testi), but
  this copy is often translated: read turkish-voice.md first. A definition stays only if this
  reader needs it. Never strengthen a promise about scope, retest or guarantee.

### Complaint (`sikayet`)
- **Voice and knowledge.** It happened to me, in this order. "-dı" chained with commas and "dediler". Dates, order numbers, the name of the branch.
  Anger shows in the order of events and not in adjectives. Mistakes are common.
- **Models** close with a petition ("talep ediyorum" in a third of the texts, people 7%), stay calm, and have every document ready.
- **Do:** keep the author's order, spoken words and temper. Correct only what hampers reading. One demand, once.

### Review (`yorum`)
- **Voice and knowledge.** I watched it, I read it, I ate there. Claims are personal: "bence", "beni sarmadı".
- **Models** hand out one strength, one weakness, a "yine de" (two thirds of the texts, people 9%) and a recommended audience. "Ama" is twice as
  frequent as in human reviews.
- **Do:** let the review be one-sided if the author is. Do not add a counterweight for balance.

### Rules, contracts, official text (`resmi`)
- **Voice and knowledge.** The authority. "-r", "-dır", passive, defined terms repeated without exception.
- **Models** use the same endings and terms. The difference is length: people put a rule, its conditions and its exceptions into one sentence
  (44 words, the longest of all genres).
- **Do:** change little. **Never** swap a term, a modal ("-abilir", "zorunludur") or a condition for style. Only delete praise and explanation of
  why the rule is important.

### Notice, press release (`duyuru`)
- **Voice and knowledge.** The institution. The first sentence holds who, what, when and where at once, hence long sentences (38).
- **Models** cut it into small sentences and name fewer people and bodies by their full name. Given little to say, they fill in with a mood:
  "anlamlı bir etkinlik", "önemi bir kez daha vurgulandı".
- **Do:** put who, what and when in the first sentence and leave size and other details for the next. Keep titles and names complete. Then the
  condition, the date, the contact. Nothing else.

### Travel (`gezi`)
- **Voice and knowledge.** Either a guide ("-r", "-dır", prices, hours, distances) or a diary ("gittik, gördük"). Choose one.
- **Models** write the diary and invent a local who says something wise or funny: a short quotation with "dedi" stood in half of their texts and in
  1% of the human ones. Older models write the brochure instead ("eşsiz", "büyüleyici").
- **Do:** route, price, hour, what was closed. People and quotations only if the user met them.

### Blog (`blog`)
- **Voice and knowledge.** "Ben", in the middle of something. Tenses mix, a sentence breaks off, a parenthesis or ":)" turns up, "Ve" and "Ama" open
  sentences. The reason for writing may be small.
- **Models** mention hardly any real place, brand or person, find a lesson, and end on a quiet image.
- **Do:** leave the text unfinished if it is. No lesson the author did not draw.

### Story (`hikaye`)
- **Voice and knowledge.** A narrator with an angle, who judges and exaggerates. Short sentences are normal: 37% have six words or fewer.
- **Models** make everything quiet ("sessiz", "sis", "derin bir nefes" about four times as often), let characters speak in aphorisms, and close with
  a reversal in one short sentence.
- **Do:** do not touch plot, names or dialogue, and add no image of your own. Cut the sentence that explains what the scene has shown.

### Speech (`konusma`)
- **Voice and knowledge.** "Biz" and "siz", for the ear. Repetition is a tool. The argument needs long sentences with a list in them (33).
- **Models** speak in slogans of ten words and oppose "X değil, Y" (about three times the human rate).
- **Do:** keep greetings and formulas, they belong. Turn two or three slogans into one argument with a reason. One opposition per speech is enough.

## 3. Messages (not measured)

These come from editing such texts, not from the measurement, so there are no figures and no `--genre` name.

### Email and work message
- **Voice and knowledge.** One person writes to another who knows the background. What happened, what it means, what is needed from the reader and by when.
- **Models** open with "Umarım bu mesaj sizi iyi bulur", wrap the news in "sizinle şeffaf bir şekilde paylaşmak istiyoruz" and close with "çekinmeden
  ulaşabilirsiniz".
- **Do:** put the news first. Keep "Merhaba" and "Saygılarımla". Cut the author's thanks or apology to one short sentence and add none of your own.
  Keep record numbers, severity levels and the words the team uses (WAF, bypass, workaround); if the message may leave the team, name the plainer words
  in your notes. If it does not say what the reader should do, ask. Do not write the request yourself.

### Chat message and forum post
- **Voice and knowledge.** Someone thinks while typing. Short, questions in the order they came up, half sentences.
- **Models** turn it into a small article: an introduction, a list, a closing question.
- **Do:** keep the order and the questions. Do not answer the questions in the text.
