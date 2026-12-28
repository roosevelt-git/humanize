# Signs of AI writing in Turkish

The Wikipedia guide covers English only. This file is a Turkish counterpart and is not taken from Wikipedia. It was checked against a
small measurement on 28 December 2026. The human side is 12 Turkish Wikipedia articles in their versions from before June 2022, cut into 86
passages of about 18 sentences. The model side is 7 texts of similar length by one model, Claude Haiku (encyclopedia entries, a blog post, a
LinkedIn post, a product page). An eighth text, an email, was left out of the table because it is a template. The genres do not match fully and the sample is small, so read the numbers as a direction, not a threshold.

Articles used: Ankara, Mimar Sinan, Kahve, Orhan Pamuk, Boğaziçi Köprüsü, Bilgisayar güvenliği, Kapadokya, Futbol, Kurtuluş Savaşı, Zeytin,
Linux, Türk Hava Yolları.

## Contents

1. What the measurement showed
2. Structure: what gives current models away
3. Formulas and vocabulary
4. Email, LinkedIn, marketing copy
5. Translationese
6. Punctuation
7. The circumflex (â, î, û)
8. Things that look like signs and are not

## 1. What the measurement showed

| | Human, median (10th-90th percentile) | Model, median (lowest-highest) |
|---|---|---|
| Passages with at least one "…önemlidir / kritiktir / şarttır." | 6% | 71% |
| Sentences of 25 words or more | 14% (0-28) | 0% (0-6) |
| Numbers per 1000 words | 37 (7-81) | 0 (0-15) |
| Parentheses per 1000 words | 4 (0-17) | 0 (0-0) |
| Semicolons per 1000 words | 0 (0-8) | 8 (4-18) |
| Sd of sentences per paragraph | 1.6 (0.8-3.7) | 0.5 (0.4-0.8) |
| Sentence length, sd / mean | 0.45 (0.33-0.62) | 0.35 (0.23-0.50) |
| "-maktadır / -mektedir" per 1000 words | 5 (0-19) | 0 (0-4) |

The importance label separates the two best. Sentence rhythm is weak by itself: the ranges overlap, and among human passages of 20 sentences
about one in five is as even as the average model text. With fewer than 20 sentences ignore it. Numbers and parentheses depend on genre, and
an encyclopedia has more of both than a blog post.

Hunting for stock phrases ("gözler önüne sermektedir", "çığır açan") found nothing at all in three of the eight texts the model wrote. What gives
current output away is smooth sentences that say nothing.

## 2. Structure: what gives current models away

**Importance label.** The text says the topic matters and does not say why.
- "Erişim yönetimi de önemli bir başlıktır. Her çalışan yalnızca işi için gereken verilere erişmelidir."
- → "Her çalışan yalnızca işi için gereken verilere erişmeli."

**Signpost sentence.** The paragraph opens by announcing its topic: "Bir diğer konu ise sınırlar.", "Gizlilik bizim için önemlidir." Delete the
signpost and start with the second sentence.

**Closing with a maxim.** The paragraph or the text ends on a verdict that would fit anywhere: "Güven, uzaktan çalışmanın temelidir.", "Küçük
alışkanlıklar, büyük kayıpların önüne geçmenin en etkili yoludur." Delete it. A text can end on its last concrete fact.

**Setting up a misconception to correct it.** A view nobody holds is stated and then refuted: "Bilgi güvenliği çoğu zaman teknik bir konu gibi
görülür. Oysa…", "yalnızca bir tat değil, kültürel bir değerdir". Say the second part directly.

**Raining examples.** Every generalisation comes with three or four examples: "Müşteri bilgileri, finansal veriler ve kaynak kodları gibi kritik
varlıklar". Keep the example the reader needs. If the whole list is needed keep it, but not in one sentence after another.

**Even rhythm.** (Weak alone, see section 1.) All sentences run 10-15 words and all paragraphs 3-4 sentences. Join two connected thoughts in one long sentence, or give a
result in a short one. Do it where the meaning asks for it, not at random.

**No specifics.** There is no number, name, date, place, product or event. "Yıllık yağış oldukça düşüktür", "çok sayıda ziyaretçi ağırlar". Use the
detail if the text or the user has it. If not, cut the sentence and ask; do not invent a number.

**No asides.** Human writing interrupts itself: it expands an abbreviation, names an exception, adds a note. An aside that is already in the text
can go in parentheses.

## 3. Formulas and vocabulary

These are dense in older models and in so-called corporate writing.

| Job | Formulas |
|---|---|
| Inflating importance | önemli/kritik/hayati bir rol oynamaktadır, büyük önem taşımaktadır, dönüm noktası, kilometre taşı, gözler önüne sermektedir, vazgeçilmez bir parçası, köklü geçmiş, bir kanıtı niteliğindedir |
| Tacked-on commentary | "Bu durum … önemini vurgulamaktadır", "… değerini ortaya koymaktadır", "… vurgulayarak / pekiştirerek / zenginleştirerek", önemli katkı sağlamaktadır |
| Ornate predicate | olarak öne çıkmaktadır, olarak karşımıza çıkmaktadır, olarak hizmet vermektedir, işlevi görmektedir, ile dikkat çekmektedir |
| Vague attribution | uzmanlara göre, araştırmalar gösteriyor ki, yaygın olarak kabul edilmektedir, sektör temsilcileri |
| Negative parallelism | sadece/yalnızca X değil, aynı zamanda Y; X değil, Y; X'ten ziyade Y; X'in ötesinde |
| Hedging | unutulmamalıdır ki, belirtmek gerekir ki, altını çizmek gerekir, olarak değerlendirilmelidir, mevcut bilgilere göre |
| Challenges and future | zorluklarla karşı karşıyadır, tüm bu zorluklara rağmen, geleceği şekillendirmek, … olmaya devam edecektir |
| Openings and connectors | günümüz dünyasında, hızla gelişen teknolojiyle birlikte, bu bağlamda, bu doğrultuda, bununla birlikte, öte yandan |
| Closings | sonuç olarak, özetle, kısacası |
| Pet words | kapsamlı, derinlemesine, bütüncül, yenilikçi, dinamik, titizlikle, sorunsuz, kesintisiz, benzersiz, ekosistem, yolculuk, harmanlamak, ışık tutmak, kapı aralamak, bir adım öteye taşımak, farkındalık oluşturmak |

Leave these words alone where they are meant literally: "Van Gölü ekosistemi", "kesintisiz güç kaynağı", "kapsamlı sigorta".

## 4. Email, LinkedIn, marketing copy

**Email.** "Umarım bu mesaj sizi iyi bulur" is a translated English formula. "Bu süreci sizinle şeffaf bir şekilde paylaşmak istiyoruz", "anlayışınız
için teşekkür ederiz" and "çekinmeden ulaşabilirsiniz" carry no information. Put the news in the first sentence: what happened, what the new
date is, what you need from the reader. One concrete apology is enough. "Merhaba" and "Saygılarımla" are natural and stay. If the author has
their own thanks, cut it to one short sentence ("Anlayışınız için teşekkürler"); if not, do not add any. The scanner still lists that sentence,
which is fine. Empathy without content ("etkilerin farkındayız") goes, unless the text says what will be done about it.

**LinkedIn.** A lesson-learned tone, one sentence per line, a closing question to drive engagement ("Peki ya siz?"), emoji, a row of hashtags. One
thing that really happened to the author beats all of it, but it has to come from the author.

**Marketing copy.** Opening with a problem ("Düşünceleriniz dağılıyor mu?"), "tam da bu sorun için tasarlandı", "gerisini biz halledelim", three
imperatives at the end. Say what the product does, who it is for and what it cannot do. If the text ends with a call to action, keep one.

## 5. Translationese

- Comma before "ve": "hızlı, güvenli, ve ucuz" → "hızlı, güvenli ve ucuz". See section 6.
- Percent and number format: "20%" → "%20", "3.5 milyon" → "3,5 milyon", "1,000" → "1.000". Leave code, version numbers and technical values.
- Plural after a quantity: "birçok kullanıcılar" → "birçok kullanıcı".
- Needless "bir": "başarılı bir şekilde" → "başarıyla", or nothing.
- Needless pronoun: "Biz bunu yaptık çünkü biz…" The verb ending already shows the person.
- Chains of passives: "tarafından gerçekleştirilmiştir" → make the doer the subject.
- "Bir geliştirici olarak, …" as an opening is a translation of *as a developer*.
- Capitalising Every Word in a heading is an established Turkish convention and not a sign by itself. Follow the source text.

## 6. Punctuation

The spelling rules here come from TDK: [Noktalama İşaretleri](https://tdk.gov.tr/icerik/yazim-kurallari/noktalama-isaretleri-aciklamalar/),
[Kesme İşareti](https://tdk.gov.tr/icerik/yazim-kurallari/kesme-isareti/),
[Sayıların Yazılışı](https://tdk.gov.tr/icerik/yazim-kurallari/sayilarin-yazilisi/) and
[Büyük Harflerin Kullanıldığı Yerler](https://tdk.gov.tr/icerik/yazim-kurallari/buyuk-harflerin-kullanildigi-yerler/). Of these marks we
measured only the semicolon (section 1). Commas and dashes are a matter of good Turkish here, not evidence about who wrote the
text.

**Semicolon.** The model texts had a median of 8 per 1000 words and the human ones 0, so do not add any. Keep it where TDK asks for it:
between groups or sentences that already contain commas ("Pazartesi Ankara, İzmir; salı Bursa, Konya") and after the subject of a long list.
Where it only joins two plain sentences, use a full stop, a comma or a conjunction: "Toplantı bitti; ekip dağıldı." → "Toplantı bitti, ekip
dağıldı."

**Comma.** Delete it where TDK does not want one:
- before or after "ve", "veya", "yahut", and in pairs such as "hem … hem", "ne … ne";
- after "da / de" used as a conjunction;
- after -ınca, -dıkça, -madan and similar endings, unless several follow one another: "Toplantı bitince, ekip dağıldı." → "Toplantı bitince ekip
  dağıldı.";
- after the conditional -sa / -se: "Vaktin olursa, ara." → "Vaktin olursa ara." Conditions in a row keep the comma between them: "Vaktin
  olursa, yolun düşerse uğra."

After a short opening ("Ayrıca,", "Bu süreçte,", "Bugün,") it is not required. Drop it if the sentence reads well without it, above all when
every sentence opens that way. Keep the comma that prevents a misreading: after "bu", "şu", "o" as the subject ("Bu, kolay olmaz."), after a
subject far from its verb, after "evet" and "hayır", around an aside, and between short sentences in a row.

**Em dash (—) and en dash (–).** Use neither, as SKILL.md says.
- Inside a sentence use commas, parentheses or a new sentence: "Sonuç — beklendiği gibi — iyiydi." → "Sonuç, beklendiği gibi, iyiydi." TDK
  also allows hyphens that touch the aside: "Sonuç -beklendiği gibi- iyiydi."
- In ranges and pairs use a hyphen without spaces: "2019-2021", "Ankara-İzmir yolu".
- Put dialogue in quotation marks: "— Kimsin?" → "“Kimsin?”". TDK wants no dash when the speech is in quotation marks.

When you review a text, a dash that opens a line of dialogue or stands in a range is normal Turkish and not a sign.

**In the sentences you write.** The rules above apply to the whole text, and plain spelling mistakes are corrected everywhere. The next four
rules are only for your own wording. In the author's sentences leave these as they are.
- Do not open a sentence with a numeral if you can avoid it. It happens easily when an empty opening is cut: "14 kişiyiz." → "Ekipte 14
  kişiyiz."
- No apostrophe before a suffix on the name of an institution: "Türk Dil Kurumuna", not "Türk Dil Kurumu'na". Abbreviations and people do take
  one: "TDK'ye", "Ayşe Hanım'a". TDK makes one exception: "Avrupa Birliği'ne".
- No apostrophe before a plural or derivational suffix on a proper name, nor before what follows it: "Türkçenin", "Ankaralılar".
- After a colon a full sentence starts with a capital and a plain list does not: "Sonuç belli: Satışlar arttı.", "Masada üç şey vardı: kalem,
  defter, silgi."

## 7. The circumflex (â, î, û)

The rule is still in force ([TDK, Düzeltme İşareti](https://tdk.gov.tr/icerik/yazim-kurallari/duzeltme-isareti/)). It covers three cases:

- Words that are otherwise spelled the same: "hala / hâlâ", "adet / âdet", "aşık / âşık", "hal / hâl".
- *a* and *u* after a soft *g* or *k* in Arabic and Persian loanwords: "kâğıt", "hikâye", "dükkân", "mahkûm". In names of people and places
  also after a soft *l*: "Lâle", "Selânik".
- The adjective ending *-î* where it could be read as a case or possessive ending: "askerî okul", "resmî kuruluş". It stays when a suffix
  follows: "resmîlik".

Many people leave it out where the meaning is clear, so follow the text:

- If the author uses it, keep it, and use it in the words you write. If the author does not, do not add it everywhere.
- Add it where the plain form is a different word and the reader could stumble: "şirketin karı arttı" → "şirketin kârı arttı", "hala
  bekliyoruz" → "hâlâ bekliyoruz".
- Leave names as the source has them. Do not turn "Elazığ" into "Elâzığ" or the other way round.
- When you compare the two versions, check these words yourself. The scanner reports a changed circumflex only in names.
- Having it or lacking it says nothing about who wrote the text. We have not measured it, and spell checkers change it too.

## 8. Things that look like signs and are not

- **"-maktadır / -mektedir".** Often taken for an AI habit, but it was more frequent in the human texts. It is the normal form of formal Turkish. Simplify it where the genre allows
  (blog, email) and leave it in an official report.
- **"niteliği taşır", "konumundadır", "ev sahipliği yapar".** Common in old Wikipedia articles too.
- **Flawless spelling, "ayrıca", "bununla birlikte".** They show nothing on their own.
- **"dönüm noktası", "kesintisiz", "kapsamlı".** One occurrence is chance.
- **Curly quotes and apostrophes (“ ” ’).** They are the standard form in Turkish, so the scanner does not list them. Keep the form the text uses.
