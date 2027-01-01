# Signs of AI writing in Turkish

The Wikipedia guide covers English only. This file is a Turkish counterpart and is not taken from Wikipedia. It rests on a measurement of
30,000 human texts from before 2022 against current and older models; figures and limits are in
[turkish-measurement.md](turkish-measurement.md). What is natural in each genre is in [turkish-genres.md](turkish-genres.md).

## Contents

1. Error categories and rules
2. Faults that rewriting itself makes
3. Formulas and vocabulary, by model generation
4. Email, LinkedIn, marketing copy
5. Translated phrasing (G)
6. Punctuation
7. The circumflex (â, î, û)
8. Things that look like signs and are not

## 1. Error categories and rules

This is the catalogue behind [voice.md](voice.md): what to look for when you **review** a text and have to name what you see. For writing and rewriting it is a
place to look things up (punctuation, circumflex, email formulas), not a procedure; working through it item by item produces patched sentences.
The scanner sees parts of A1, B1, C1, D and E. The rest, and all of F and G, needs reading.

### 1.1 Knowledge without an owner (A)

The text states things from nowhere. People show how they know: "dediler", "duyduğuma göre", "bildiğim kadarıyla", "-mış", a name, a number, a
quotation. In the GPT-4o set 29% of paragraphs had no name, number, quotation, first person or hedge at all; in human text 6%.

- **A1 A crowd speaks.** "Uzmanlar belirtiyor", "yetkililer vurguluyor", "birçok kişi düşünüyor". → Who? Name them. If you do not know,
  drop the crowd, keep the claim, and ask when the argument depends on it.
- **A2 Even certainty.** Everything is equally sure. → Keep every "sanırım", "galiba", "-mış" the author wrote. Never add one of your own: doubt
  is a fact about the author.
- **A3 Judgement in place of a finding.** "Belirleyici olduğu görülmüştür", "önemli ipuçları sunmaktadır". → Put the finding there, or ask.

### 1.2 Staged reality (B)

The newest habit, and the hardest to see, because it looks like the cure for vagueness.

- **B1 The invented witness.** A neighbour, driver or craftsman with a first name ("Cemal Usta", "Gülten Teyze", "Temel abi") says one short, wise
  sentence. In travel texts by current models every second one had such a quotation, in human ones one in a hundred. The scan
  points at them; whether the witness exists only the author knows.
- **B2 The object with a job.** A box, a tree, a plate, a loose wheel stands for the whole subject, and the last line returns to it.
- **B3 The complete file.** Founding year, team size, customer count, price, order of events: all present, all round, none given by the user.

→ When you **write**, do none of this. Without a real detail write the plain sentence and list what is missing. When you **rewrite**, you cannot
know whether the detail is true: keep it and ask once ("Cemal Usta ve 140 müşteri gerçek mi?"). When you **review**, do not count vivid detail as
evidence of a human.

### 1.3 Narrow shape (C)

- **C1 No long sentence.** → Nothing to repair. Use it only when you review.
- **C2 Elegant variation.** One thing gets three names. → Use one name and repeat it.
- **C3 Equal paragraphs.** Three or four paragraphs of the same size. → Let the content decide. A one-sentence paragraph is allowed.

### 1.4 Rhetoric (D)

- **D1 Opposition.** "X değil, Y", "yalnızca X değil, aynı zamanda Y", "mesele X değil". → Say Y if X is a straw man. If X is what readers
  do believe, or carries information, the contrast stays.
- **D2 Forced balance.** A strength, a weakness, then "yine de". → Keep it if the author weighed something. Otherwise drop the counterweight.
- **D3 Lesson.** The text ends on what we should learn from it, or on what "we all" should do. → Stop at the last concrete thing. An ending that adds a fact or
  a picture is not a lesson; leave it.
- **D4 Importance label.** "Erişim yönetimi de önemli bir başlıktır." → Delete it and start with the sentence that follows.
- **D5 Signpost.** "Bir diğer konu ise sınırlar." → Delete.
- **D6 Raining examples.** "Müşteri bilgileri, finansal veriler ve kaynak kodları gibi kritik varlıklar" in every sentence. → One example, unless the
  list is the content.

### 1.5 Word choice (E)

- **E1 Habit words.** "Yalnızca" is eight to nine times as frequent as in human text, where "sadece" is usual, and "yine de" three to eight times. Less
  marked: "oysa", "düzenli olarak", "bu tür", a thing that "hatırlatıyor", "soğuk ama sıcak". → One is nothing. If they pile up, drop those whose absence changes
  nothing. "Oysa" and "yine de" usually turn the argument, and then they stay.
- **E2 Avoided plain words.** People use "fakat", "çok", "hatta", "tabii", "olan", "bir şekilde", "ile ilgili" about twice as often or more. → Do not remove
  them from an author's text as filler, and do not sprinkle them in either.
- **E3 Formula** of the older generation: section 3.
- **E4 Stance against the genre**: turkish-genres.md, section 2.

### 1.6 Sentences that only look fine (F)

They contain no word from any list, so the scan is clean. They come from texts that a first reading passed as natural. Rewrite them.

| | Reads | Better |
|---|---|---|
| F1 Noun where a verb or adjective is enough | "makul bir seviyede", "yumuşak ve sulu bir etti", "çalışmalar yaptı" | "makul", "yumuşak ve suluydu", "çalıştı" |
| F2 The thing does what people do | "Kısa bir menü, her gün değişen yemeklerle hazırlanmış" | "Menü kısa, yemekler her gün değişiyor" |
| F3 Announcing steps instead of giving them | "Adresi incelemek ve bağlantıyı kontrol etmek önemli adımlar" | "Adresi inceleyin, bağlantıyı kontrol edin" |
| F4 Office jargon | "insan faktörünü de güçlendirmeyi amaçlıyor" | "çalışanları da hazırlamayı amaçlıyor" |
| F5 Stock image | "özgeçmişi canlı bir dosya olarak düşünün" | "özgeçmişi her iş değişikliğinde güncelleyin", if the text says so |
| F6 "Bu durum … göstermektedir" | "Bu durum, desteklere ihtiyaç duyulduğunu göstermektedir" | "Bulgulara göre desteklere ihtiyaç var" (still a finding) |
| F7 Nested nouns | "Çalışmanın sınırlılıkları arasında örneklemin sınırlı olması yer almaktadır" | "Çalışmanın bir sınırlılığı, örneklemin küçük olmasıdır" |
| F8 Saying of the wall-calendar kind | "Mutfak ne kadar küçük olursa olsun, her köşesi bir yemeğin hafızasını taşıyor" | keep only if it is the author's own thought and the text needs it |
| F9 Hidden doer | "duyuru yapılacak, bilgi verilecektir" | "Şirket duyuracak" when the text names the doer |

**Frames** (the claim stays, the frame goes). Of these, opposition and the paradox for show are habits of current models; the others are a matter of style.
"Peki neden …?" is even more common in human text (2% of texts against 1%).

| Frame | Reads | Better |
|---|---|---|
| Question asked to be answered | "Peki neden gerekli? Çünkü pek çok düzenleme kayıt tutulmasını ister." | "Pek çok düzenleme kayıt tutulmasını ister." |
| "Asıl soru / mesele şu" | "Asıl soru şu: Bu zam kimi etkiliyor?" | "Bu zam kimi etkiliyor?", or the answer |
| Reveal after a colon | "Bir kapanış ritüelim var: Açık sekmeleri kapatıp…" | "Günü bitirirken açık sekmeleri kapatıp…" |
| Paradox for show | "soğuk ama sıcak bir şehir" | "Kışı sert, insanı cana yakın", if the text says so. Otherwise delete |
| "Yalnızca X değil, aynı zamanda Y" | "yalnızca bir ulaşım ağı değil, sağlığa yatırım" | "Ulaşım için yapıldı. Sağlığa da yararı var." |
| Uplifting end | "Şehre bir kez gelen, bir daha dönmenin hayalini kurar" | the last fact, or a plain recommendation |

## 2. Faults that rewriting itself makes

In blind reviews of our own rewrites editors complained less about leftovers of AI style than about damage done while removing it. Check your
version against this list before you deliver. Most examples come from those reviews.

- **R1 Comma splice.** Two sentences with a comma between them: "38.500 TL ödedim, aynı gün onay e-postası geldi", "…değerlendiriyoruz, bu da maliyeti
  düşürüyor". By far the most frequent fault. → Full stop, or a word that says how they are linked. Do not turn a semicolon into a comma.
- **R2 Shrinking an abstraction.** "Gıda güvenliğini ve sürdürülebilirliğini sağladılar" became "gıda güvenliğini sağladılar ve sürdürdüler": shorter
  and still nothing. → Ask what happened and write that ("Yıl boyunca yiyecek buldular", if the text supports it). If nothing happened, delete.
- **R3 Tangled remainder.** Several abstract nouns end up in one sentence: "Çalışmalarının uzay programının başarısında, özellikle de hesaplamalarının
  Apollo 11'in Ay'a inişinde büyük payı oldu." → One claim, one doer, one verb: "Apollo 11'in Ay'a inişi için gereken hesapları o yaptı", if the text
  says so.
- **R4 Lost turn.** "Oysa", "yine de", "üstelik", "çünkü" or an aside was cut as a sign, and the argument no longer turns. → Put it back.
- **R5 Hardening.** "Sonuçlar … gerektiğini göstermektedir" became "… gerekmektedir", "dikkat etmeleri hatırlatıldı" became "dikkat etmeleri gerekiyor".
  → A finding stays a finding, a reminder a reminder.
- **R6 Belief as fact.** "Heykelciklerin ölünün yerine çalıştığına inanılırdı" became "Heykelcikler ölünün yerine çalışırdı". The same happens to "olabilir" and "iddia ediliyor".
  → Keep who believes or claims it.
- **R7 Tense drift.** A paragraph about customs in "-rdı" slips into "-yordu" and "-dı". → One tense for one kind of statement.
- **R8 Broken pair.** "Teknolojik olduğu kadar lojistik, ekonomik nedenlerle de": the two sides differ in form. → Same form on both sides, or two
  sentences. Watch "hem … hem", "ne … ne", "kadar".
- **R9 Pointing at nothing.** "Bunun arkasında", "bu süreçte", "biri", "tekrarını" without a clear noun before it. → Repeat the noun.
- **R10 Pile before the noun.** "On ikinci satış noktası olacak iki katlı ve 320 metrekarelik ilk Ankara mağazasını". → Two sentences.
- **R11 Double doubt.** "Belki … olabilir. Belki de bir gün …" → One marker per claim.
- **R12 Flat ending.** The last line went because it sounded neat, and the text now stops in mid-air. → If it carried a fact or a picture, keep it.
- **R13 Added link.** "Bu yüzden", "bunun nedeni", "böylece" between two facts that the source only listed. → Take it out.
- **R14 Chain of "-dır".** Five even sentences in a row end in "-dır / -ır", and each paragraph closes on a tidy generalisation. → In explanatory prose
  "-yor" or a plain nominal ending ("en erişilebilir biçimlerinden biri") is often more natural. Drop the closing line if any other subject would fit
  into it.
- **R15 Chopped list.** "Kadayıf tel tel dokuludur, şerbeti hafiftir. O da çok sevilir." → Facts about one thing may share a sentence with a verb of
  its own: "Kadayıf, tel tel dokusu ve hafif şerbetiyle sevilir."
- **R16 Dressed-up calque.** "Zinciri kesen" became "saldırı zincirini kesen": the reference was repaired, the wrong verb stayed. → Section 5.2.

Join two sentences only when the full stop hides a link the reader needs ("Parça gelmediği için onarım ertelendi") and the link is true. Read the
result aloud: if you run out of breath before the verb, go back.

## 3. Formulas and vocabulary, by model generation

Dense in GPT-4 and GPT-4o output and in so-called corporate writing. Current models use few of them.

| Job | Formulas |
|---|---|
| Inflating importance | önemli/kritik/hayati bir rol oynamaktadır, büyük önem taşımaktadır, önemli bir parçası, dönüm noktası, gözler önüne sermektedir, köklü geçmiş, bir kanıtı niteliğindedir |
| Tacked-on commentary | "Bu durum … önemini vurgulamaktadır", "… değerini ortaya koymaktadır", "… pekiştirerek / zenginleştirerek", önemli katkı sağlamaktadır |
| Offering | deneyim sunar, olanak tanır, fırsat sunar, ilham verir |
| Ornate predicate | olarak öne çıkmaktadır, olarak karşımıza çıkmaktadır, olarak hizmet vermektedir, ile dikkat çekmektedir |
| Vague attribution | uzmanlara göre, araştırmalar gösteriyor ki, yaygın olarak kabul edilmektedir, sektör temsilcileri |
| Pairing | hem … hem de (GPT-4 and GPT-4o 19% of paragraphs, human 3%), değil aynı zamanda, zengin ve …, derin ve …, karmaşık ve … |
| Hedging | unutulmamalıdır ki, belirtmek gerekir ki, olarak değerlendirilmelidir, mevcut bilgilere göre |
| Challenges and future | zorluklarla karşı karşıyadır, tüm bu zorluklara rağmen, geleceği şekillendirmek, … olmaya devam edecektir |
| Openings and connectors | günümüz dünyasında, hızla gelişen teknolojiyle birlikte, bu bağlamda, bu doğrultuda |
| Closings | sonuç olarak, özetle |
| Pet words | derinlemesine, bütüncül, yenilikçi, dinamik, eşsiz, benzersiz, etkileyici, büyüleyici, ekosistem, yolculuk, harmanlamak, ışık tutmak, bir adım öteye taşımak, farkındalık oluşturmak |

"Kapsamlı", "titizlikle", "sorunsuz", "kesintisiz" and "kusursuz" are as common in human sales copy as in model text. They are still empty praise there,
but they show nothing about who wrote it. Leave all these words alone where they are meant literally: "Van Gölü ekosistemi", "kesintisiz güç kaynağı",
"kapsamlı sigorta".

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

## 5. Translated phrasing (G)

Much Turkish business and technology copy was thought or written in English. Its grammar is right, its words are right, the scan finds nothing, and still
nobody would say it. Take "zinciri kesen önlemler": in Turkish a chain is broken (kırmak), not cut. In 7 million words
of human text "zincir" was broken 19 times and never cut. How to write instead is in
[turkish-voice.md](turkish-voice.md).

### 5.1 How to find it

1. Take the sentence apart into its pairs: noun + verb, adjective + noun, noun + noun. Look at **every pair**, also the ones that read smoothly.
2. Ask of each: does Turkish put these two words together, or do I only understand it because I know the English? If the English comes back word for word
   ("cut the chain", "business impact", "detection gap table", "designed around"), suspect it.
3. Ask how a Turkish expert would tell a colleague about it who speaks no English. That is the sentence to write.

| | Type | Reads | Turkish |
|---|---|---|---|
| G1 | Verb that belongs to the English noun | zinciri kesmek, saldırı (yolu) yürütmek, sorunu adreslemek, riski hafifletmek, güven / ilişki inşa etmek, değer teslim etmek | zinciri kırmak, saldırı düzenlemek / gerçekleştirmek, sorunu çözmek / ele almak, riski azaltmak, güven kazanmak, ilişki kurmak; say what the customer gets |
| G2 | Noun stack that names a thing Turkish describes | tespit boşluğu tablosu, iş etkisi, risk görünümü | hangi adımların gözden kaçtığını gösteren tablo, işinize etkisi, risk değerlendirmesi |
| G3 | English preposition as a metaphor | varlık etrafında tasarlamak, kurallar içinde doğrulamak, senaryo üzerinden | varlığa göre kurgulamak, kuralların dışına çıkmadan sınamak |
| G4 | English sense of a Turkish word | savunmanın *gördüğü* adımlar (see), yolu *doğrulamak* (validate), *kontrol* (control, a measure), riski *sahiplenmek* (own) | fark ettiği, sınamak, önlem, sorumluluğunu üstlenmek |
| G5 | English way of building the sentence | "Kanıtla gösteriyoruz", "Bir ortak olarak, …", a thing that "enables you to" (… yapmanızı sağlar) in every sentence | "Kanıtlarını sunuyoruz", the person as subject, the plain verb |

### 5.2 How to repair it

- **Recast the sentence, do not patch the phrase.** Adding the missing noun ("saldırı zincirini kesen") or changing the case makes the calque clearer and
  leaves it a calque. Say who does what to what, in the verb Turkish uses for it.
- **A noun stack becomes a clause.** Turkish says with "hangi … -dığını", "-ıp -madığını", "-an" what English packs into nouns.
- **The claim stays exactly as wide.** "Doğrulanır" to "sınanır" leaves the result open: say so under "Changes".
- **One find means more.** The text comes from one translator. When you or the user find one calque, go through all the other pairs again. Correcting only
  the phrase the user named is half the work.
- **Decide.** Do not hand a calque back under "To check" because it might be the name of something. Replace it and mention it. Leave it only
  if it is written as a name (capitals, quotation marks) or passes the test below.

### 5.3 What is a term and stays

Loan translations are not wrong in themselves; many are Turkish by now. Keep a phrase if professionals **say** it: sızma testi, kimlik avı, fidye yazılımı,
güvenlik duvarı, olay müdahalesi, saldırı yüzeyi, kök neden, yol haritası, uçtan uca, SOC, log, Red Team. Keep the names of laws, standards and products.
Do not turn a living term into a home-made one, and do not replace "log" with "günlük" for purity.

That a phrase stands on other companies' pages proves little: those pages are often translated too. Nor does its rarity condemn a narrow technical term.
What condemns a phrase is that it is built of everyday words which Turkish joins differently. If you are still unsure, choose the everyday wording that is
certainly Turkish.

### 5.4 Small marks of translation

- Comma before "ve": "hızlı, güvenli, ve ucuz" → "hızlı, güvenli ve ucuz". See section 6.
- Percent and number format: "20%" → "%20", "3.5 milyon" → "3,5 milyon", "1,000" → "1.000". Leave code, version numbers and technical values.
- Plural after a quantity: "birçok kullanıcılar" → "birçok kullanıcı".
- Needless "bir": "başarılı bir şekilde" → "başarıyla", or nothing. This is a matter of taste, not a sign: people write "bir şekilde" several times as
  often as current models, so leave it in an author's own text.
- Needless pronoun: "Biz bunu yaptık çünkü biz…" The verb ending already shows the person.
- Chains of passives: "tarafından gerçekleştirilmiştir" → make the doer the subject.
- "Bir geliştirici olarak, …" as an opening is a translation of *as a developer*.
- Capitalising Every Word in a heading is an established Turkish convention and not a sign by itself. Follow the source text.

## 6. Punctuation

The spelling rules here come from TDK: [Noktalama İşaretleri](https://tdk.gov.tr/icerik/yazim-kurallari/noktalama-isaretleri-aciklamalar/),
[Kesme İşareti](https://tdk.gov.tr/icerik/yazim-kurallari/kesme-isareti/),
[Sayıların Yazılışı](https://tdk.gov.tr/icerik/yazim-kurallari/sayilarin-yazilisi/) and
[Büyük Harflerin Kullanıldığı Yerler](https://tdk.gov.tr/icerik/yazim-kurallari/buyuk-harflerin-kullanildigi-yerler/). Of these marks we
measured only the semicolon. Commas and dashes are a matter of good Turkish here, not evidence about who wrote the
text.

**Semicolon.** In whole texts we found no difference between people and models, in paragraphs only a slight one. It is no sign. Do not add any. Keep it where TDK asks for it:
between groups or sentences that already contain commas ("Pazartesi Ankara, İzmir; salı Bursa, Konya") and after the subject of a long list.
Where it only joins two plain sentences, a full stop is usually best: "Toplantı bitti; bir sonraki tarih belli değil." → "Toplantı bitti. Bir sonraki
tarih belli değil." Do not put a comma in its place, unless the two are very short and parallel ("Toplantı bitti, ekip dağıldı"). If the author's
semicolon works, leave it.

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

- **"-maktadır / -mektedir".** Often taken for an AI habit. On corporate pages 18% of human sentences end so and almost none by current models. It is the normal form of formal Turkish. Simplify it where the genre allows
  (blog, email) and leave it in an official report.
- **"niteliği taşır", "konumundadır", "ev sahipliği yapar".** Common in old Wikipedia articles too.
- **Flawless spelling, "ayrıca", "bununla birlikte".** They show nothing on their own.
- **"dönüm noktası", "kesintisiz", "kapsamlı".** One occurrence is chance.
- **"X, Y ve Z" (rule of three).** A fifth of human paragraphs have one, and so do those of current models.
- **"-den ziyade".** Rare in models, more frequent in people.
- **A comma before "ve", "20%", "birçok kullanıcılar".** Slips people make. Correct them, but they point to a person if to anyone.
- **A vivid detail, a name, an exact price.** See 1.2.
- **Curly quotes and apostrophes (“ ” ’).** They are the standard form in Turkish, so the scanner does not list them. Keep the form the text uses.
