#!/usr/bin/env python3
"""List signs of AI writing in a text with line numbers, and compare two versions of it.

  scan.py text.md                     list the signs
  scan.py - < text.txt                read standard input
  scan.py new.md --before old.md      also show numbers, names, quotes and links that were lost or added
  scan.py text.md --genre kose        Turkish: compare the sentence shape with human texts of that genre

There is no single "AI score", on purpose: one sign proves nothing, and human writing has them too.
Supports English and Turkish. Standard library only, Python 3.9+.
"""
import argparse
import re
import statistics
import sys
import unicodedata
from collections import Counter

CERTAIN, STRONG, WEAK = "certain", "strong", "weak"
WITNESS = "Named witness or short quotation (ask whether it is real)"
PLACEHOLDER = "Unfilled placeholder"

# (category, strength, [regex]), matched against lower-cased text.
# "strong" means rare in human text; "weak" means common enough there to need company.
# The Turkish strengths were set by measurement: see references/turkish-measurement.md.
EN = [
    ("Inflated significance", STRONG, [
        r"\btestament to\b", r"\b(pivotal|crucial|vital|significant|key) (role|moment)\b", r"\bturning point\b",
        r"\b(underscor|highlight|emphasi[sz])(e|es|ed|ing) (its|the|their|his|her) (\w+ )?(importance|significance|role|need|relevance)\b",
        r"\breflect(s|ed|ing)? (a |the )?(broader|growing|wider)\b", r"\bset(s|ting)? the stage for\b",
        r"\b(evolving|changing|digital|competitive) landscape\b", r"\bindelible mark\b", r"\bdeeply rooted\b",
        r"\b(enduring|lasting) (legacy|influence|impact|relevance)\b", r"\bpart of (a|the) (broader|wider|larger)\b",
        r"\bmark(s|ed|ing) an? (\w+ )?(shift|milestone|turning)\b"]),
    ("'Shaped the discussion' claim", STRONG, [
        r"\b(shaped|sparked|prompted|generated|contributed to|raising|fueled) (\w+ ){0,3}(discussions?|debates?|conversations?|reflection|questions about)\b"]),
    ("Tacked-on commentary (-ing)", STRONG, [
        r", (further |thereby |thus )?(highlighting|underscoring|emphasi[sz]ing|ensuring|reflecting|symboli[sz]ing|contributing to|cultivating|fostering|encompassing|enhancing|showcasing|demonstrating|solidifying|reinforcing|cementing|illustrating|facilitating|paving)\b"]),
    ("Coverage instead of content", STRONG, [
        r"\bindependent coverage\b", r"\b(local|regional|national|international|major) media (outlets|coverage)\b", r"\bfeatured in\b",
        r"\bprofiled in\b", r"\bidentif(y|ies|ied) (him|her|it|them|\w+) as\b",
        r"\bmaintain(s|ed|ing)? an? (\w+ )?(online|digital|social media) presence\b"]),
    ("Vague attribution", STRONG, [
        r"\b(some |many |several )?(experts|observers|critics|analysts|industry reports|scholars) (\w+ )?(argue|note|say|suggest|noted|cited|argued|believe|agree)\b",
        r"\bwidely (regarded|considered|recogni[sz]ed|seen|associated)\b", r"\bstudies (show|suggest)\b"]),
    ("Vague connection", WEAK, [r"\bin connection with\b", r"\b(associated|connected) with\b", r"\bin association with\b"]),
    ("Challenges-and-future formula", STRONG, [
        r"\bdespite (its|these|the|their)\b[^.]{0,80}\bchallenges?\b", r"\bfaces? (several|numerous|many|significant|new) challenges\b",
        r"\bfuture (outlook|prospects|directions)\b", r"\bcontinues to (thrive|evolve|grow)\b"]),
    ("Hedging disclaimer", STRONG, [
        r"\bshould (not )?be (treated|presented|understood|interpreted|viewed) as\b",
        r"\b(does|do) not (by (itself|themselves) |on its own |necessarily )?establish\b", r"\bbased on (the )?available (information|sources|data)\b",
        r"\bnot (widely|publicly|extensively|readily) (available|documented|disclosed)\b",
        r"\bit('s| is) (important|crucial|worth|essential|vital) (to (note|remember|recogni[sz]e|understand)|noting|mentioning)\b",
        r"\bshould not be confused with\b"]),
    ("AI vocabulary", STRONG, [
        r"\baligns? with\b", r"\bboasts?\b", r"\bbolster(s|ed|ing)?\b", r"\bcrucial\b", r"\bdeep dive\b",
        r"\bdelv(e|es|ed|ing)\b", r"\bemphasi[sz]ing\b", r"\benduring\b", r"\benhanc(e|es|ed|ing)\b", r"\bfoster(s|ed|ing)?\b",
        r"\bgarner(s|ed|ing)?\b", r"\binterplay\b", r"\bintricac(y|ies)\b", r"\bintricate\b", r"\bmeticulous(ly)?\b", r"\bpivotal\b",
        r"\brobust\b", r"\bshowcas(e|es|ed|ing)\b", r"\btapestry\b", r"\bunderscor(e|es|ed|ing)\b",
        r"\bvaluable (insights?|resource)\b", r"\bvibrant\b", r"\bseamless(ly)?\b", r"\bleverag(e|es|ed|ing)\b"]),
    ("Ornate verb instead of is/has", STRONG, [
        r"\b(serve|stand|function|operate)(s|d|ed)? as (an?|the)\b", r"\bstood as (an?|the)\b", r"\bacts? as (an?|the) (\w+ )?(gateway|bridge|hub|catalyst)\b",
        r"\bholds the distinction\b"]),
    ("Negative parallelism", STRONG, [
        r"\bnot (only|just|merely|simply)\b[^.;\n]{1,120}?(\bbut\b|\bit's\b|\bthey're\b|\bit is\b)",
        r"\b(is|are|was|were)(n't| not) (just |only |merely |simply |about )?[^.;,—\n]{1,60}[,;—–-]+ ?(it|they|this|that)('s|'re| is| are| was)\b",
        r"\b(it|this|that)('s not|'s n't| isn't| is not) [^.\n]{1,60}\. (it|this|that)('s| is)\b",
        r"\bno [\w-]+, no [\w-]+, just\b", r"(?:^|(?<=[.!?] ))rather than\b"]),
    ("'rather than' contrast", WEAK, [r"\brather than\b"]),
    ("Rule of three", WEAK, [r"\b[\w'-]+, [\w'-]+,? (and|or) [\w'-]+\b"]),
    ("Promotional language", STRONG, [
        r"\bnestled\b", r"\bin the heart of\b", r"\bbreathtaking\b", r"\brenowned\b", r"\bgroundbreaking\b", r"\bdiverse array\b",
        r"\brich (cultural |history|heritage|tapestry)", r"\bnatural beauty\b", r"\bcommitment to\b", r"\bgame[- ]chang(er|ing)\b", r"\bcutting-edge\b"]),
    ("Connector opening", WEAK, [r"(?:^|(?<=[.!?] ))(additionally|moreover|furthermore|notably|consequently),"]),
    ("Summary closing", WEAK, [r"(?:^|(?<=[.!?] ))(in summary|in conclusion|overall|ultimately),"]),
    ("Chatbot chatter", STRONG, [
        r"\bi hope this helps\b", r"(?:^|(?<=[.!?] ))(certainly|of course|absolutely)!", r"\byou're absolutely right\b", r"\bwould you like me to\b",
        r"\blet me know if\b", r"\bfeel free to\b", r"(^|\n)here('s| is) (an?|your|the) [^.\n]{0,60}:", r"\bgreat question\b"]),
    ("Letter formula", STRONG, [
        r"\bi hope this (message|email|letter) finds you\b", r"\bi am writing to\b", r"\bthank you for your time and consideration\b",
        r"\bi understand (your concerns?|the importance)\b", r"\bany inconvenience\b", r"\bi(('m| am)|('d| would) be) happy to\b",
        r"\brespectfully (request|contest|submit)\b", r"\b(moving|going) forward, i\b"]),
    ("Announcement formula", STRONG, [
        r"\b(thrilled|excited|delighted|humbled|honou?red|pleased|proud) to (share|announce)\b", r"\b(on|here('s| is)) to (the|my|our) next chapter\b",
        r"\b(the|this|my|our) journey (began|started|taught|has (been|taught))\b", r"\bhad the privilege of\b"]),
    ("Change-summary formula", STRONG, [
        r"\bwhile (preserving|retaining|maintaining)\b", r"\bimproved? (clarity|readability|flow)\b", r"\bper reviewer feedback\b"]),
]

TR = [
    ("Inflated significance", STRONG, [
        r"\b(önemli|kritik|hayati|merkezi|kilit|belirleyici|vazgeçilmez) (bir )?(rol|yere sahip|konum)", r"\b(büyük|hayati|kritik|ayrı bir) önem\w* (taşı|arz|sahip)",
        r"\bdönüm noktası", r"\bkilometre taşı", r"\b(kanıtı|göstergesi|yansıması) niteliğinde", r"\bgözler önüne ser", r"\bsimgesi haline gel",
        r"\bvazgeçilmez (bir )?(parça|unsur|öğe)", r"\b(önemli|kritik|belirleyici) bir (yer|adım|unsur|etki)\w*", r"\bönemini (bir kez daha )?(vurgula|ortaya koy|koru|göster)", r"\bköklü (bir )?(geçmiş|tarih|gelenek)"]),
    ("Importance label (says it matters, not why)", STRONG, [
        r"\b(önemli|kritik|değerli|temeli|şart|vazgeçilmez|önemli bir \w+|en (etkili|önemli|kritik) \w+)(dir|dır|tir|tır|dur|dür)\."]),
    ("Bare importance label", WEAK, [r"\b(önemli|kritik|vazgeçilmez|çok değerli)\.", r"\ben (kritik|önemli) (nokta|konu|unsur|adım)\w*\b"]),
    ("'Shaped the discussion' claim", STRONG, [r"\btartışmalar\w* (yön ver|zemin hazırla|beraberinde getir|kapı arala)", r"\bkapı(sını|lar|ları|larını)? arala(?!d)"]),
    ("Tacked-on commentary", STRONG, [
        r"(?:^|(?<=[.!?] ))bu (durum|yaklaşım|süreç|gelişme|sayede|başarı)\b[^.\n]{0,140}(vurgula|göster(ir|iyor|mekte)|ortaya koy|sağla|yansıt|katkı|pekiştir|güçlendir)\w*\.",
        r"\b(önemli|büyük|ciddi|değerli) (bir )?katkı(lar)?(da)? (sağla|sun|bulun)", r"\b(vurgulayarak|pekiştirerek|gözeterek|zenginleştirerek)\b", r"\bkatma değer"]),
    ("Vague attribution", STRONG, [
        r"\b(uzmanlara göre|birçok uzman|araştırmacılara göre|sektör temsilcileri)",
        r"\b(uzmanlar|yetkililer|araştırmacılar|bilim insanları|eleştirmenler)\b[^.\n]{0,120}\b"
        r"(belirt|vurgul|ifade e|söyl|dikkat çek|uyar|öner|hatırlat|savun|dile getir)(iyor|ıyor|uyor|üyor|di|dı|du|dü|ti|tı|tu|tü|ed|ad|miş|mış|ir|er|ar|mekte|makta)(?!\w*[ğk])", r"\b(araştırmalar|çalışmalar) (\w+ )?(göster(?!iş)|ortaya koy|kanıtla)",
        r"\b(yaygın olarak|genel olarak) (kabul|bilin|değerlendiril)"]),
    ("Challenges-and-future formula", STRONG, [
        r"\bzorluklar\w* (karşı karşıya|yüzleş|mücadele)", r"\b(tüm )?bu zorluklara rağmen", r"\bzorlukları da beraberinde", r"\bgelecekte de\b[^.\n]{0,80}(devam|sürdür|koru)",
        r"\bgelece(ğe|ğin) (umutla|şekillendir|inşa)", r"\b(önemli|kaynağı|ilham|parçası|simgesi) olmaya devam (et|edecek)"]),
    ("Hedging disclaimer", WEAK, [
        r"\bunutulmamalıdır\b", r"\bunutmamak gerek", r"\b(belirtmek|vurgulamak|hatırlatmak|altını çizmek) (gerekir|gerekmektedir|önemlidir|isterim|isteriz)",
        r"\bdikkate alınmalıdır\b", r"\bolarak (ele alınmalı|değerlendirilmeli|yorumlanmamalı|görülmemeli)", r"\b(mevcut|eldeki) bilgilere göre\b",
        r"\bkamuya açık (kaynak|bilgi)"]),
    ("AI vocabulary (mostly older models)", STRONG, [
        r"\bderinlemesine\b", r"\byenilikçi\b", r"\bdinamik\b", r"\bekosistem", r"\bharmanla", r"\bışık tut", r"\bsürdürülebilir\b",
        r"\bfarkındalı(k|ğ)\w* (artır|oluştur|yarat)", r"\bdeneyim\w* (\w+ )?(sun|yaşat|sağla|vaat)", r"\b(olanak|imkan) (tanı|sun|sağla)", r"\bfırsat\w* sun",
        r"\b(eşsiz|benzersiz|etkileyici|unutulmaz|büyüleyici)\b", r"\bilham (ver|al)", r"\b(zengin|derin|karmaşık) ve (çeşitli|anlamlı|çok katmanlı|etkileyici|karmaşık|köklü|renkli|detaylı|ilginç|özgün|güçlü|anlam|çok)\b",
        r"\b(zengin|derin|karmaşık) bir (\w+ )?(kültür|tarih|içerik|miras|deneyim|anlam|bağ|etki|iz\b|anlayış|yelpaze|çeşitlilik|atmosfer|duygu|hikaye|yapı|süreç|konu|ilişki|gelenek)",
        r"\b(gelece\w+|kültür\w*|kimli\w+|toplum\w*|anlayış\w*|hayat\w*|yaşam\w*|dünya\w*) (\w+ )?şekillen(dir|me)", r"\bpekiştir", r"\bzenginleştir(ir|iyor|erek|mekte|en)", r"\b(bütüncül|içgörü)", r"\bbir adım öteye"]),
    ("Promotional word (common in human copy too)", WEAK, [
        r"\bkapsamlı\b", r"\btitizlikle\b", r"\bsorunsuz(ca)?\b", r"\bkesintisiz\b", r"\bkusursuz\b", r"\bpotansiyelini\b", r"\bçığır aç", r"\boptimize\b"]),
    ("Habit of current models", WEAK, [
        r"\byalnızca\b", r"\byine de\b", r"\bdüzenli olarak\b", r"\bbu tür\b", r"(?:^|(?<=[.!?] ))oysa\b", r"\bhatırlatı(yor|r)\b",
        r"\b(soğuk|sıcak|küçük|sade|basit|sessiz|eski|yavaş|zor|kısa) ama \w+"]),
    ("Ornate predicate instead of -dır/var", STRONG, [
        r"\bolarak (öne çık|dikkat çek|karşımıza çık|işlev gör|konumlan|nitelendiril)", r"\bile (dikkat çek|öne çık|ön plana çık)"]),
    ("Formal predicate (common in human text too)", WEAK, [r"\b(niteliği|özelliği) taşı", r"\bev sahipliği yap", r"\bkonumundadır\b"]),
    ("Negative parallelism", STRONG, [
        r"\b(sadece|yalnızca|salt)\b(?:(?! (?:ama|fakat|ancak) )[^.;,\n]){1,140}?\bdeğil(dir)?\b", r"\b(sadece|yalnızca)\b[^.;\n]{1,140}?\bdeğil(dir)?,? (aynı zamanda|bir de|üstelik)\b", r"\bdeğil(dir)?[,;:—–] ?(aynı zamanda|aksine|bilakis|tam tersine)\b",
        r"\bne [\w'-]+,? ne (de )?[\w'-]+[,;—–] (sadece|yalnızca)\b", r"\b\w+m[ae]n[ıi]n (çok )?ötesinde\b",
        r"\bkalm(az|ıyor|adı|ayıp|amış)\w*,? (aynı zamanda|üstelik)\b"]),
    ("Plain opposition (X değil, Y)", WEAK, [r"\bdeğil[;,:] (?!mi\b)[^.\n]{3,90}[.!?]"]),
    ("'hem ... hem de'", WEAK, [r"\bhem\b[^.\n]{2,80}\bhem de\b"]),
    ("Rule of three", WEAK, [r"\b[\w'-]+, [\w'-]+,? (ve|veya|ya da) [\w'-]+\b"]),
    ("List + 'gibi'", WEAK, [r", [^.;:,\n]{3,60} (ve|veya|ya da) [^.,;:\n]{2,40} gibi\b"]),
    ("Possible calque (check every noun-verb pair, the list is far from complete)", WEAK, [
        r"\bzincir(i|ini|leri|lerini) (\w+ )?kes\w+", r"\bsaldırı(yı|ları|sını)? (yolu\w* )?(\w+ biçimde )?(yürüt|icra)\w+", r"\btest\w* koş(tur|uyor|ar)\w*",
        r"\b(sorun|risk|ihtiyaç|ihtiyac|konu|endişe|zorluk|zorluğ)\w* adresl(iyor|eyen|eyip|eyerek|emek|emekte|er|edi|enir|enmek|enen)\w*", r"\brisk\w* hafiflet\w+", r"\brisk\w* sahiplen\w+",
        r"\b(güven|ilişki|ortaklık)\w* inşa e\w+", r"\bdeğer\w* teslim e\w+", r"\bhizmet(i|ler|leri|lerimizi|imizi)? teslim e\w+",
        r"\biş etki(si|leri|sine|sini|sinin|lerini)\b", r"\b(tespit|kapsam) boşlu\w+", r"\brisk görünüm\w+", r"\bkanıtla (göster|sun)\w+",
        r"\b(aksiyon alınabilir|eyleme (geçirilebilir|dönüştürülebilir))\b", r"\b(müşteri|kullanıcı|ekip|ekib)\w* güçlendir(ir|iyor|mek)\w*",
        r"\b(varlı|senaryo|ihtiyaç|ihtiyac|risk|hedef)\w* (\w+ ){0,3}etrafında (tasarl|kurgul|planl|oluştur)\w*"]),
    ("Vague quantity", WEAK, [r"\b(birçok|pek çok|çok sayıda|çeşitli)\b"]),
    ("Filler or connector opening", WEAK, [
        r"(?:^|(?<=[.!?] ))(ayrıca|bununla birlikte|bu bağlamda|bu doğrultuda|bu noktada|öte yandan|dolayısıyla|bunun yanı sıra)\b",
        r"\bgünümüz(de|ün|ün hızla)?\b", r"\bhızla (değişen|gelişen|dijitalleşen)\b", r"\bsöz konusu\b", r"\bgiderek (artan|daha)\b"]),
    ("Summary closing", STRONG, [r"(?:^|(?<=[.!?] ))(sonuç olarak|özetle|özetlemek gerekirse|kısacası|genel olarak bakıldığında)\b"]),
    ("Chatbot chatter", STRONG, [
        r"\bumarım (bu |yardımcı|faydalı|işinize)", r"(?:^|(?<=[.!?] ))(elbette|tabii ki|kesinlikle|harika bir soru)!", r"\bbaşka (bir )?sorunuz (olursa|varsa)",
        r"\b(yardımcı|yardım) (olmaktan|etmekten) (mutluluk|memnuniyet)", r"\bkesinlikle (haklısın|doğru|katılıyorum)", r"\bdaha fazla bilgi (almak|edinmek) ister",
        r"\bisterseniz\b[^.\n]{0,80}(yardımcı|hazırlay|ekley|düzenley)", r"(^|\n)işte [^.\n]{0,70}:", r"\bçekinmeyin\b", r"\bçekinmeden\b"]),
    ("Letter formula", STRONG, [
        r"\bumarım (bu (mesaj|e-?posta)|iyisinizdir|her şey yolunda)", r"\bmemnuniyet duyar", r"\bendişe(leri)?nizi anlıyor", r"\bdeğerli (zaman|vakt|iş ?birli|anlayış)",
        r"\banlayışınız (ve|için)", r"\bverdiğimiz rahatsızlık", r"\bbilgilendirmek (amacıyla|istiyor|isterim|isteriz)"]),
    ("Announcement formula", STRONG, [r"\bheyecanla (paylaş|duyur)", r"\b(mutluluk|gurur) duyuyor", r"\bbu yolculu[kğ]\w* (yanımda|bana|bize|birlikte|boyunca bana|destek)"]),
    ("Language slip (correct it, but it is no sign of AI)", WEAK, [r", ve\b", r"\b\d+([.,]\d+)?%", r"\b(birçok|pek çok|birkaç) \w+(lar|ler)\b"]),
]

ARTIFACTS = [
    ("ChatGPT artifact", r"contentReference|oaicite|oai_citation|\bturn\d+(?:search|view|news|file)\d+|attributableIndex"),
    ("Gemini artifact", r"\[cite: ?\d[\d, ]*\]|\[span_\d+\]\((?:start|end)_span\)"),
    ("Grok artifact", r"grok[-_]card|grok_render_\w+"),
    ("DeepSeek artifact", r"【\d+†[^】]*】"),
    ("Perplexity artifact", r"\[(?:attached_file|web):\d+\]|ppl-ai-file-upload"),
    ("Writing-block artifact", r":::\s*\w+\{[^}\n]*\}"),
    ("Chatbot tracking parameter", r"utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com"),
    ("Model refers to itself", r"(?i)\bas an? (?:ai|large) language model\b|\bas of my last (?:knowledge|training) update\b|bir yapay zek[aâ] (?:dil )?modeli olarak|son bilgi güncelleme"),
    (PLACEHOLDER, r"\[(?:Your|Insert|Describe|Link to|Company|Department|Buraya|Birim|Şirket|Kurum|Departman|İletişim|Telefon|E-posta|Unvan|Pozisyon|İsminiz)[^\]\n]*\](?!\()|\[[^\]\n]{0,40}\b(?:Names?|Date|Title|Email|Address|URL|Adı|Adınız|Soyadınız|Ad Soyad|[Tt]arih|Tutar|neden)\b[^\]\n]*\](?!\()|\[(?:[İi]sim|[Aa]d|[Mm]üşteri|[Aa]lıcı|[Aa]dres|[Ss]aat|[Ii]mza|İmza|[Gg]örev|[Üü]rün|[Pp]roje|[Şş]ehir)(?: [^\]\n]{1,30})?\](?!\()|\b(?:INSERT|PASTE)_[A-Z_]+\w*|\b20\d\d-(?:XX|xx|\d\d-XX)|https?://(?:www\.)?example\.com/\w+"),
]

CURLY = "Curly quote or apostrophe"
# Whole citation markers, so that the digits inside them do not count as facts.
DEBRIS = r":?contentReference\[oaicite:\d+\](?:\{index=\d+\})?|\[cite: ?\d[\d, ]*\]|\bturn\d+(?:search|view|news|file)\d+|【\d+†[^】]*】|\[(?:attached_file|web):\d+\]" \
    r"|\[?:?oai_citation:\d+‡[^\]\s(]*\]?|\[span_\d+\]\((?:start|end)_span\)|:::\s*\w+\{[^}\n]*\}"
# A link without the punctuation that follows it, so that a link at the end of a sentence leaves the full stop.
LINK = r"https?://[^\s<>)\]\"”]*(?<![.,;:!?'’*`…])"
EMOJI = r"[\U0001F300-\U0001FAFF\u2600-\u27BF]"
FORMAT = [
    ("Bold-header list item", r"(?m)^\s*(?:[-*•]|\d+[.)])\s+(?:%s\s*)?\*\*[^*\n]+\*\*\s*[:.—–-]?|^\s*(?:[-*•]|\d+[.)])\s+\*\*[^*\n]+:\*\*" % EMOJI),
    ("Emoji opening a heading or item", r"(?m)^\s*(?:#+\s*|[-*•]\s+|\d+[.)]\s+)?%s" % EMOJI),
    ("Rule between sections (---)", r"(?m)^(?:---+|\*\*\*+|___+)\s*$"),
    (CURLY, r"[“”‘’]"),
    ("Dash (— or –)", r"[—–]"),
]


# Human Turkish by genre: whole texts from before 2022, median (10th-90th percentile) of
# longest sentence in every 12, % of sentences of 20+ words, % of 6 or fewer, different words among 150 (%).
GENRES = {
    "ansiklopedi": ((29, 21, 42), (22, 8, 45), (12, 0, 35), (80, 72, 85)),
    "haber": ((30, 20, 44), (27, 6, 56), (10, 0, 34), (80, 69, 86)),
    "kose": ((27, 18, 41), (18, 4, 47), (17, 0, 38), (83, 77, 88)),
    "akademik": ((27, 19, 42), (22, 5, 48), (21, 0, 47), (77, 70, 83)),
    "popbilim": ((30, 22, 42), (26, 10, 52), (7, 0, 21), (81, 75, 86)),
    "nasil": ((23, 16, 34), (11, 0, 33), (12, 0, 33), (76, 67, 83)),
    "kurumsal": ((31, 22, 45), (31, 9, 62), (5, 0, 19), (78, 70, 84)),
    "siber": ((32, 24, 48), (32, 12, 63), (6, 0, 21), (79, 72, 85)),
    "sikayet": ((27, 19, 35), (14, 5, 30), (28, 12, 44), (82, 75, 87)),
    "yorum": ((28, 18, 42), (19, 4, 45), (17, 0, 41), (83, 78, 88)),
    "resmi": ((44, 29, 62), (50, 23, 76), (6, 0, 22), (74, 65, 81)),
    "duyuru": ((38, 26, 55), (40, 16, 68), (7, 0, 27), (79, 69, 84)),
    "gezi": ((26, 19, 41), (18, 4, 48), (10, 0, 28), (81, 73, 87)),
    "blog": ((26, 17, 41), (15, 3, 42), (19, 2, 42), (83, 75, 87)),
    "hikaye": ((20, 13, 32), (5, 0, 19), (37, 11, 59), (83, 75, 89)),
    "konusma": ((33, 21, 50), (27, 6, 52), (10, 0, 35), (82, 76, 85)),
}
NARROW = "81% of unseen model texts were, and 16% of human ones."
MODEL_SHAPE = "19 / 5% / 14% / 87%"


KIN = "usta|teyze|abi|ağabey|abla|amca|dayı|dede|nine"
CAPITAL = "[A-ZÇĞİÖŞÜ]"
# A name counts inside a sentence ("berber Cemal usta"), or at its start if the title is capitalised too ("Cemal Usta").
WITNESSES = [r"(?<=[\w,;] )%s\w+ (?i:%s)\b" % (CAPITAL, KIN), r"\b%s\w+ (?:%s)\b" % (CAPITAL, "|".join(k.capitalize() for k in KIN.split("|"))),
             r"[\"“](?:[^\s\"”]+\s+){1,11}[^\s\"”]+[\"”],? (?:dedi|diyor|derdi)\b"]


def fold(text, lang):
    """Lower-case without changing the length (Turkish I/İ included) and straighten curly apostrophes.

    In Turkish the circumflex goes too, because "haline" and "hâline" are both in use.
    """
    text = text.replace("’", "'").replace("İ", "i").replace("I", "ı" if lang == "tr" else "i")
    text = "".join(low if len(low := c.lower()) == 1 else c for c in text)
    return text.translate(str.maketrans("âîû", "aiu")) if lang == "tr" else text


def mask(text):
    """Blank out front matter, code, HTML comments and links, keeping length so line numbers stay right."""
    def blank(m):
        return re.sub(r"[^\n]", " ", m.group())
    text = re.sub(r"\A---\n.*?\n---\n", blank, text, flags=re.S)
    for pattern in (r"```.*?```", r"<!--.*?-->", r"`[^`\n]+`", r"(?<=\])\([^\s()]+(?: \"[^\"\n]*\")?\)", LINK):
        text = re.sub(pattern, blank, text, flags=re.S)
    return text


def unwrap(text):
    """If the text is hard-wrapped, turn the line ends inside paragraphs into spaces. The length stays, and with it the line numbers.

    Wrapped means: most lines that have a line right below them are of moderate length and stop in mid-sentence.
    """
    lines = text.split("\n")
    quote = re.compile(r"[ \t]*(?:>[ \t]?)+")
    body = [quote.sub(lambda m: " " * len(m.group()), line) for line in lines]
    quoted = [bool(quote.match(line)) for line in lines]
    block = re.compile(r"[ \t]*(?:#|\||[-*•]\s|\d+[.)]\s|$)")  # headings, tables, list items and blank lines start afresh
    inner = [i for i in range(len(lines) - 1) if body[i].strip() and not re.match(r"[ \t]*[#|]", body[i]) and not block.match(body[i + 1])
             and quoted[i] == quoted[i + 1]]
    moderate = [i for i in inner if len(lines[i].rstrip()) <= 160]
    middle = [i for i in moderate if not re.search(r"[.!?…:][\"”’)]*\s*$", lines[i])]
    if not moderate or len(moderate) < 0.8 * len(inner) or len(middle) < 0.6 * len(moderate):
        return text
    if not 28 <= statistics.median(len(lines[i].rstrip()) for i in moderate) <= 130:
        return text
    if len(moderate) == 1 and not body[moderate[0] + 1].lstrip()[:1].islower():
        return text
    joined = set(moderate)
    return "".join((body[i] if i in joined or i - 1 in joined else line) + ("" if i == len(lines) - 1 else " " if i in joined else "\n")
                   for i, line in enumerate(lines))


ABBREVIATION = r"\b(?:[A-ZÂÇĞİÎÖŞÜÛ]|Dr|Prof|Doç|Av|Sn|vb|vs|bkz|örn|yy|No|Mr|Mrs|Ms|St|Jr|e\.g|i\.e|etc)\."


def drop_inner_dots(text):
    """Remove dots that do not end a sentence (Dr., e.g., M.Ö., and Turkish ordinals such as 6. yüzyıl)."""
    text = re.sub(r"(\d)\.(?=\s+[a-zâçğıîöşüû])", r"\1", text)
    return re.sub(ABBREVIATION, lambda m: m.group().replace(".", ""), text)


def detect_language(text):
    """Common words decide; in short texts, which may have none, words with Turkish letters count as well."""
    words = Counter(re.findall(r"\w+", mask(text).replace("İ", "i").lower()))
    tr = sum(words[w] for w in ("ve", "bir", "bu", "için", "ile", "olarak", "da", "de", "daha", "ama", "var"))
    tr += sum(n for w, n in words.items() if re.search("[çğıöşü]", w)) / 2
    en = sum(words[w] for w in ("the", "and", "of", "to", "is", "in", "for", "that", "a", "an", "was", "are", "it", "with", "you", "we", "i"))
    return "tr" if tr > en else "en"


def find(text, patterns, folded):
    """Return (line, excerpt, span) for every match; overlapping matches count once.

    Runs of spaces count as one, so that a phrase is found across an indented line break too.
    """
    kept = [i for i, c in enumerate(folded) if not (c == " " and i and folded[i - 1] == " ")]
    squeezed = "".join(folded[i] for i in kept)
    taken, hits = [], []
    for pattern in patterns:
        for m in re.finditer(pattern, squeezed, re.M):
            if m.start() == m.end():
                continue
            a, b = kept[m.start()], kept[m.end() - 1] + 1
            if any(a < y and x < b for x, y in taken):
                continue
            taken.append((a, b))
            start = a + len(text[a:b]) - len(text[a:b].lstrip())
            hits.append((text.count("\n", 0, start) + 1, " ".join(text[a:b].split()), (a, b)))
    return sorted(hits)


def passages(signs, *strengths):
    """Count the places with a sign. A phrase that stands in several categories is one place; placeholders are counted apart."""
    count, end = 0, 0
    for a, b in sorted(span for name, strength, hits in signs if strength in strengths and name != PLACEHOLDER for *_, span in hits):
        count += a >= end
        end = max(end, b)
    return count


def is_name_list(excerpt):
    """'Kepler, Galileo and Newton' is a list of names, not a rhetorical triad."""
    items = re.split(r",? (?:ve|veya|ya da|and|or) |, ", excerpt)
    return sum(item[0].isupper() for item in items if item) >= 2


def scan(text, lang):
    """Return the signs as (category, strength, [(line, excerpt)]), the formatting, and the number of places with a sign."""
    prose = mask(text)
    folded = fold(unwrap(prose), lang)
    signs = []
    for name, pattern in ARTIFACTS:
        if hits := find(text, [pattern], text):
            signs.append((name, CERTAIN, hits))
    for name, strength, patterns in (TR if lang == "tr" else EN):
        hits = find(prose, patterns, folded)
        if name == "Rule of three":
            hits = [h for h in hits if not is_name_list(h[1])]
        if hits:
            signs.append((name, strength, hits))
    if lang == "tr" and (hits := find(prose, WITNESSES, unwrap(prose))):
        signs.append((WITNESS, WEAK, hits))
    formatting = [(name, len(re.findall(pattern, prose))) for name, pattern in FORMAT
                  if not (name == CURLY and lang == "tr")]  # curly is the standard form in Turkish
    formatting.append(("Bold in text", len(re.findall(r"\*\*[^*\n]+\*\*", prose))))
    count = {s: passages(signs, s) for s in (CERTAIN, STRONG, WEAK)}
    count["certain+strong"] = passages(signs, CERTAIN, STRONG)
    count[PLACEHOLDER] = sum(len(hits) for name, _, hits in signs if name == PLACEHOLDER)
    return [(name, strength, [hit[:2] for hit in hits]) for name, strength, hits in signs], [(name, n) for name, n in formatting if n], count


def measure(text):
    prose = drop_inner_dots(re.sub(r"(?m)^\s*#.*$", "", unwrap(mask(text))))
    sentences = [s for s in re.split(r"(?<=[.!?…])\s+|\n{2,}|\n(?=\s*[-*•\d])", prose) if len(re.findall(r"\w+", s)) > 1]
    lengths = [len(re.findall(r"[\w'’-]+", s)) for s in sentences]
    return {"words": len(re.findall(r"[\w'’-]+", prose)), "sentences": len(lengths),
            "mean": statistics.mean(lengths) if lengths else 0, "sd": statistics.pstdev(lengths) if lengths else 0,
            "punctuation": Counter(re.findall(r"[,;:()?!…—–]", prose))}


def structure(text):
    """Rhythm and density of specifics, over paragraphs of two or more sentences. None if the text is too short."""
    paragraphs = []
    for p in re.split(r"\n+", drop_inner_dots(unwrap(mask(text)))):
        if re.match(r"\s*(#|[-*•|>]|\d+[.)]\s)", p):
            continue
        lengths = [len(re.findall(r"\w+", s)) for s in re.split(r"(?<=[.!?…])\s+", p) if re.search(r"\w", s)]
        if len(lengths) > 1:
            paragraphs.append((lengths, p))
    lengths = [n for ls, _ in paragraphs for n in ls]
    if len(lengths) < 8:
        return None
    words, prose = sum(lengths), " ".join(p for _, p in paragraphs)
    return {"variation": statistics.pstdev(lengths) / statistics.mean(lengths),
            "long": 100 * sum(n >= 25 for n in lengths) / len(lengths),
            "paragraph_sd": statistics.pstdev([len(ls) for ls, _ in paragraphs]) if len(paragraphs) > 2 else None,
            "numbers": 1000 * len(re.findall(r"\d[\d.,]*", prose)) / words,
            "parentheses": 1000 * prose.count("(") / words,
            "semicolons": 1000 * prose.count(";") / words, "sentences": len(lengths)}


def shape(text):
    """Range of sentence length and repetition of words. None below 10 sentences or 150 words."""
    prose = drop_inner_dots(re.sub(r"(?m)^\s*(#|[-*•|>]|\d+[.)]\s).*$", "", unwrap(mask(text))))
    lengths = [n for p in re.split(r"\n+", prose) for s in re.split(r"(?<=[.!?…])[\"”’)]*\s+", p)
               if (n := len(re.findall(r"[\w'’-]+", s))) > 1]
    words = re.findall(r"[\w'-]+", fold(prose, "tr"))
    if len(lengths) < 10 or len(words) < 150:
        return None
    windows = [lengths[i:i + 12] for i in range(0, len(lengths) - 9, 12)]
    return (statistics.mean(max(w) for w in windows), 100 * sum(n >= 20 for n in lengths) / len(lengths),
            100 * sum(n <= 6 for n in lengths) / len(lengths),
            100 * statistics.mean(len(set(words[i:i + 150])) / 150 for i in range(0, len(words) - 149, 150)))


def is_narrow(measured, genre):
    longest, _, _, vocabulary = measured
    return longest < 0.85 * GENRES[genre][0][0] and vocabulary > GENRES[genre][3][0]


# "Masanın altı" is no number, but "dün altı kişi" and "bugün altı kişi" are.
NUMBER_WORDS = r"\b(iki|üç|dört|beş|(?:(?<=\bdün )|(?<=gün )|(?<![ıiuü]n ))altı|yedi|sekiz|dokuz|yirmi|otuz|kırk|elli|altmış|yetmiş|seksen|doksan|yüzde|bin|binlerce|milyon|milyar|yarısı|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|hundreds?|thousands?|millions?|billions?|half)\b"


def facts(text):
    """The parts a rewrite must not lose or invent."""
    text = re.sub(r"[?&](?:utm_\w+|referrer)=[^&\s)>\]\"]*", "", text)  # dropping a tracking parameter is not a loss
    text = re.sub(dict(ARTIFACTS)[PLACEHOLDER], " ", text)
    text = re.sub(DEBRIS, " ", text)  # the number inside a citation marker is not a fact
    found = {"link": {link.rstrip(".,;:!?'`*’”") for link in re.findall(r"https?://[^\s)>\]\"]+", text)}}
    text = re.sub(LINK, " ", text)
    found["number"] = {n.rstrip(".,:/") for n in re.findall(r"\d[\d.,:/]*", text)}
    found["number word"] = set(re.findall(NUMBER_WORDS, fold(text, "tr"))) | set(re.findall(NUMBER_WORDS, fold(text, "en")))
    found["quote"] = {" ".join(q.split()) for q in re.findall(r"[\"“«]([^\"”»\n]{3,}?)[\"”»]", text)}
    text = re.sub(r"(?m)^(\s*(?:[-*•]|\d+[.)])\s+)\*\*[^*\n]+\*\*:?", r"\1", text)  # bold item headers are not names
    text = re.sub(r"(?m)^\s*(#.*|\s*(?:[-*•]|\d+[.)])\s+)", "\n", text.replace("**", ""))
    # A capital that opens a sentence is not a name; an apostrophe and what follows it is dropped.
    found["name"] = {n for n in re.findall(r"(?<=[\w,;)] )\(?([^\W\d_][\w-]+)", text) if n[0].isupper()}
    return found


def occurs(value, text):
    """True if value stands in text as whole words, so that "Can" is not found inside "Canada"."""
    return re.search(r"(?<!\w)" + re.escape(value) + r"(?!\w)", text) is not None


def compare(old, new):
    old, new = unwrap(old.replace("–", "-")), unwrap(new.replace("–", "-"))
    before, after = facts(old), facts(new)
    lines = []
    for kind in before:
        # A name or quote that occurs elsewhere in the other text (say, opening a sentence) is not a difference.
        # Numbers and links are always found, so for them the sets are enough.
        anywhere = kind in ("name", "quote")
        lost = sorted(f for f in before[kind] - after[kind] if not (anywhere and occurs(f, new)))
        added = sorted(f for f in after[kind] - before[kind] if not (anywhere and occurs(f, old)))
        if lost:
            lines.append(f"  LOST  {kind}: " + " | ".join(lost))
        if added:
            lines.append(f"  ADDED {kind}: " + " | ".join(added))
    return lines


def read(path):
    try:
        if path == "-":
            text = sys.stdin.read()
        else:
            with open(path, encoding="utf-8-sig") as f:
                text = f.read()
        return unicodedata.normalize("NFC", text.lstrip("\ufeff"))
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Cannot read {path} ({e.__class__.__name__})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", help="text file, or - for standard input")
    p.add_argument("--lang", choices=["auto", "en", "tr"], default="auto")
    p.add_argument("--before", metavar="OLD", help="the version before the rewrite")
    p.add_argument("--genre", choices=sorted(GENRES), help="Turkish only: human norms to compare the sentence shape with")
    p.add_argument("--examples", type=int, default=6, help="examples to show per category (default 6)")
    a = p.parse_args()

    text = read(a.file)
    if not text.strip():
        sys.exit("The text is empty.")
    old = read(a.before) if a.before else ""
    lang = detect_language(old + "\n" + text) if a.lang == "auto" else a.lang
    signs, formatting, count = scan(text, lang)
    m = measure(text)
    enough = m["words"] >= 150

    def rate(n):
        return f" ({n * 1000 / m['words']:.1f} per 1000 words)" if enough else ""

    print(f"Language: {lang} | {m['words']} words, {m['sentences']} sentences | sentence length mean {m['mean']:.1f}, sd {m['sd']:.1f}")
    print(f"Signs: certain {count[CERTAIN]}, strong {count[STRONG]}{rate(count[STRONG])}, weak {count[WEAK]}{rate(count[WEAK])}"
          + (f", placeholders {count[PLACEHOLDER]}" if count[PLACEHOLDER] else "")
          + ("" if enough else " | short text: density and rhythm mislead"))
    print("Punctuation: " + (" ".join(f"{k}{n}" for k, n in m["punctuation"].most_common()) or "full stops only"))
    if s := structure(text):
        spread = "-" if s["paragraph_sd"] is None else f"{s['paragraph_sd']:.1f}"
        print(f"Structure: sentence length sd/mean {s['variation']:.2f}, sentences of 25+ words {s['long']:.0f}%, "
              f"sd of sentences per paragraph {spread}, per 1000 words: numbers {s['numbers']:.0f}, "
              f"parentheses {s['parentheses']:.0f}, semicolons {s['semicolons']:.0f}")
        if s["sentences"] < 20:
            print("  Fewer than 20 sentences: ignore the rhythm figures, human passages this short are often just as even.")
        elif lang == "tr":
            print("  (Turkish medians: human 0.50 / 10% / 1.3 / 19 / 2 / 0, model 0.38 / 0% / 0.8 / 6 / 0 / 0; ranges overlap, genre matters)")
    if lang == "tr" and (f := shape(text)):
        print("Shape: longest sentence in 12: {:.0f} words, 20+ words: {:.0f}%, 6 or fewer: {:.0f}%, different words in 150: {:.0f}%".format(*f))
        print(f"  Typical model text, any genre: {MODEL_SHAPE}")
        if a.genre:
            print(f"  Human {a.genre}, median (10th-90th percentile): "
                  + " / ".join(f"{m}{u} ({lo}-{hi})" for (m, lo, hi), u in zip(GENRES[a.genre], ("", "%", "%", "%"))))
            if is_narrow(f, a.genre):
                print("  Narrow for the genre: no long sentence and hardly a repeated word. " + NARROW)
        else:
            print("  Add --genre for the human range: " + ", ".join(GENRES))
    elif lang == "tr" and a.genre:
        print("Shape: not measured, the text has fewer than 10 sentences or 150 words. Do not judge it by sentence length.")
    for strength in (CERTAIN, STRONG, WEAK):
        for name, s, hits in signs:
            if s != strength:
                continue
            print(f"\n[{strength}] {name}: {len(hits)}")
            for line, excerpt in hits[:a.examples]:
                print(f"  line {line}: {excerpt if len(excerpt) <= 110 else excerpt[:107] + '...'}")
            if len(hits) > a.examples:
                print(f"  ... (+{len(hits) - a.examples})")
    if re.search(r"[“”‘’]", text) and re.search(r"[\"']", mask(text)):
        formatting.append(("curly and straight quotes mixed (may be pasted from several places)", "yes"))
    if formatting:
        print("\nFormatting: " + "; ".join(f"{name}: {n}" for name, n in formatting))
    if a.before:
        before = scan(old, lang)[2]
        print(f"\nComparison: {measure(old)['words']} → {m['words']} words, certain+strong signs {before['certain+strong']} → {count['certain+strong']}"
              + (f", placeholders {before[PLACEHOLDER]} → {count[PLACEHOLDER]}" if before[PLACEHOLDER] or count[PLACEHOLDER] else ""))
        s_old, s_new = structure(old), structure(text)
        if s_old and s_new:
            print(f"  Sentence length sd/mean {s_old['variation']:.2f} → {s_new['variation']:.2f} (a drop means a flatter rhythm)")
        print("\n".join(compare(old, text)) or "  No difference in numbers, names, quotes or links.")


if __name__ == "__main__":
    main()
