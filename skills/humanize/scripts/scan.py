#!/usr/bin/env python3
"""List signs of AI writing in a text with line numbers, and compare two versions of it.

  scan.py text.md                     list the signs
  scan.py - < text.txt                read standard input
  scan.py new.md --before old.md      also show numbers, names, quotes and links that were lost or added

There is no single "AI score", on purpose: one sign proves nothing, and human writing has them too.
Supports English and Turkish. Standard library only, Python 3.9+.
"""
import argparse
import re
import statistics
import sys
from collections import Counter

CERTAIN, STRONG, WEAK = "certain", "strong", "weak"
PLACEHOLDER = "Unfilled placeholder"

# (category, strength, [regex]), matched against lower-cased text.
# "strong" means rare in human text; "weak" means common enough there to need company.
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
        r"\bno [\w-]+, no [\w-]+, just\b", r"(^|[.!?] )rather than\b"]),
    ("'rather than' contrast", WEAK, [r"\brather than\b"]),
    ("Rule of three", WEAK, [r"\b[\w'-]+, [\w'-]+,? (and|or) [\w'-]+\b"]),
    ("Promotional language", STRONG, [
        r"\bnestled\b", r"\bin the heart of\b", r"\bbreathtaking\b", r"\brenowned\b", r"\bgroundbreaking\b", r"\bdiverse array\b",
        r"\brich (cultural |history|heritage|tapestry)", r"\bnatural beauty\b", r"\bcommitment to\b", r"\bgame[- ]chang(er|ing)\b", r"\bcutting-edge\b"]),
    ("Connector opening", WEAK, [r"(^|[.!?] )(additionally|moreover|furthermore|notably|consequently),"]),
    ("Summary closing", WEAK, [r"(^|[.!?] )(in summary|in conclusion|overall|ultimately),"]),
    ("Chatbot chatter", STRONG, [
        r"\bi hope this helps\b", r"(^|[.!?] )(certainly|of course|absolutely)!", r"\byou're absolutely right\b", r"\bwould you like me to\b",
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
        r"\bvazgeçilmez (bir )?(parça|unsur|öğe)", r"\bönemini (bir kez daha )?(vurgula|ortaya koy|koru|göster)", r"\bköklü (bir )?(geçmiş|tarih|gelenek)"]),
    ("Importance label (says it matters, not why)", STRONG, [
        r"\b(önemli|kritik|değerli|temeli|şart|vazgeçilmez|önemli bir \w+|en (etkili|önemli|kritik) \w+)(dir|dır|tir|tır|dur|dür)?\.",
        r"\ben (kritik|önemli) (nokta|konu|unsur|adım)\w*\b"]),
    ("'Shaped the discussion' claim", STRONG, [r"\btartışmalar\w* (yön ver|zemin hazırla|beraberinde getir|kapı arala)", r"\bkapı(sını|lar|ları)? arala"]),
    ("Tacked-on commentary", STRONG, [
        r"(^|[.!?] )bu (durum|yaklaşım|özellik|süreç|gelişme|sayede|başarı)\b[^.\n]{0,140}(vurgula|göster|ortaya koy|sağla|yansıt|katkı|pekiştir|güçlendir)\w*\.",
        r"\b(önemli|büyük|ciddi|değerli) (bir )?katkı(lar)?(da)? (sağla|sun|bulun)", r"\b(vurgulayarak|pekiştirerek|gözeterek|zenginleştirerek)\b", r"\bkatma değer"]),
    ("Vague attribution", STRONG, [
        r"\b(uzmanlara göre|birçok uzman|araştırmacılara göre|sektör temsilcileri|uzmanlar[^.\n]{0,60}(belirt|vurgul|ifade ed|öner|uyar))", r"\b(araştırmalar|çalışmalar) (\w+ )?(göster|ortaya koy|kanıtla)",
        r"\b(yaygın olarak|genel olarak) (kabul|bilin|değerlendiril)"]),
    ("Challenges-and-future formula", STRONG, [
        r"\bzorluklar\w* (karşı karşıya|yüzleş|mücadele)", r"\b(tüm )?bu zorluklara rağmen", r"\bzorlukları da beraberinde", r"\bgelecekte de\b[^.\n]{0,80}(devam|sürdür|koru)",
        r"\bgelece(ğe|ğin) (umutla|şekillendir|inşa)", r"\bolmaya devam (et|edecek)"]),
    ("Hedging disclaimer", STRONG, [
        r"\bunutulmamalıdır\b", r"\bunutmamak gerek", r"\b(belirtmek|vurgulamak|hatırlatmak|altını çizmek) (gerekir|gerekmektedir|önemlidir|isterim|isteriz)",
        r"\bdikkate alınmalıdır\b", r"\bolarak (ele alınmalı|değerlendirilmeli|yorumlanmamalı|görülmemeli)", r"\b(mevcut|eldeki) bilgilere göre\b",
        r"\bkamuya açık (kaynak|bilgi)"]),
    ("AI vocabulary", STRONG, [
        r"\bkapsamlı\b", r"\bderinlemesine\b", r"\bbütüncül\b", r"\byenilikçi\b", r"\btitizlikle\b", r"\bsorunsuz(ca)?\b", r"\bdinamik\b",
        r"\bçığır aç", r"\bışık tut", r"\bharmanla", r"\bekosistem", r"\boptimize\b", r"\bkesintisiz\b", r"\bkusursuz\b",
        r"\bsürdürülebilir (bir )?(başarı|büyüme|gelecek|kalkınma)", r"\bfarkındalı(k|ğ)\w* (artır|oluştur|yarat)", r"\bbir adım öteye", r"\bpotansiyelini\b",
        r"\bdeneyim(i|ini|ler)? (sun|yaşat|sağla)", r"\bzengin (bir )?(kültür|tarih|içerik|miras)", r"\bbenzersiz\b", r"\betkileyici\b"]),
    ("Ornate predicate instead of -dır/var", STRONG, [
        r"\bolarak (öne çık|dikkat çek|karşımıza çık|hizmet ver|işlev gör|konumlan|nitelendiril)", r"\bile (dikkat çek|öne çık|ön plana çık)"]),
    ("Formal predicate (common in human text too)", WEAK, [r"\b(niteliği|özelliği) taşı", r"\bev sahipliği yap", r"\bkonumundadır\b"]),
    ("Negative parallelism", STRONG, [
        r"\b(sadece|yalnızca|yalnız|salt)\b[^.;\n]{1,140}?\bdeğil(dir)?\b", r"\bdeğil(dir)?[,;:—–] ?(aynı zamanda|aksine|bilakis|tam tersine|bir)\b",
        r"\bne [\w'-]+,? ne (de )?[\w'-]+[,;—–] (sadece|yalnızca)\b", r"\bötesinde\b[^.\n]{0,60}\b(bir|olarak)\b"]),
    ("'-den ziyade' contrast", WEAK, [r"\bziyade\b", r"\bolmaktan (çok|öte)\b"]),
    ("Rule of three", WEAK, [r"\b[\w'-]+, [\w'-]+,? (ve|veya|ya da) [\w'-]+\b"]),
    ("List + 'gibi'", WEAK, [r", [^.;:,\n]{3,60} (ve|veya|ya da) [^.,;:\n]{2,40} gibi\b"]),
    ("Vague quantity", WEAK, [r"\b(birçok|pek çok|çok sayıda|çeşitli)\b"]),
    ("Filler or connector opening", WEAK, [
        r"(^|[.!?] )(ayrıca|bununla birlikte|bu bağlamda|bu doğrultuda|bu noktada|öte yandan|dolayısıyla|bunun yanı sıra)\b",
        r"\bgünümüz(de|ün|ün hızla)?\b", r"\bhızla (değişen|gelişen|dijitalleşen)\b", r"\bsöz konusu\b", r"\bgiderek (artan|daha)\b"]),
    ("Summary closing", STRONG, [r"(^|[.!?] )(sonuç olarak|özetle|özetlemek gerekirse|kısacası|genel olarak bakıldığında)\b"]),
    ("Chatbot chatter", STRONG, [
        r"\bumarım (bu |yardımcı|faydalı|işinize)", r"(^|[.!?] )(elbette|tabii ki|kesinlikle|harika bir soru)!", r"\bbaşka (bir )?sorunuz (olursa|varsa)",
        r"\bisterseniz\b[^.\n]{0,80}(yardımcı|hazırlay|ekley|düzenley)", r"(^|\n)işte [^.\n]{0,70}:", r"\bçekinmeyin\b", r"\bçekinmeden\b"]),
    ("Letter formula", STRONG, [
        r"\bumarım (bu (mesaj|e-?posta)|iyisinizdir|her şey yolunda)", r"\bmemnuniyet duyar", r"\bendişe(leri)?nizi anlıyor", r"\bdeğerli (zaman|vakt|iş ?birli|anlayış)",
        r"\banlayışınız (ve|için)", r"\bverdiğimiz rahatsızlık", r"\bbilgilendirmek (amacıyla|istiyor|isterim|isteriz)", r"\bbilgilerinize sunar"]),
    ("Announcement formula", STRONG, [r"\bheyecanla (paylaş|duyur)", r"\b(mutluluk|gurur) duyuyor", r"\bbu yolculu[kğ]"]),
    ("Translationese", WEAK, [r", ve\b", r"\b\d+([.,]\d+)?%", r"\b(birçok|pek çok|birkaç) \w+(lar|ler)\b"]),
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
    (PLACEHOLDER, r"\[(?:Your|Insert|Describe|Link to|Company|Department|Buraya|Birim|Şirket|Kurum|Departman|İletişim|Telefon|E-posta|Unvan|Pozisyon|İsminiz)[^\]\n]*\](?!\()|\[[^\]\n]{0,40}\b(?:Names?|Date|Title|Email|Address|URL|Adı|Adınız|Soyadınız|Ad Soyad|[Tt]arih|Tutar|neden)\b[^\]\n]*\](?!\()|\b(?:INSERT|PASTE)_[A-Z_]+\w*|\b20\d\d-(?:XX|xx|\d\d-XX)|https?://(?:www\.)?example\.com/\w+"),
]

CURLY = "Curly quote or apostrophe"
# Whole citation markers, so that the digits inside them do not count as facts.
DEBRIS = r":?contentReference\[oaicite:\d+\](?:\{index=\d+\})?|\[cite: ?\d[\d, ]*\]|\bturn\d+(?:search|view|news|file)\d+|【\d+†[^】]*】|\[(?:attached_file|web):\d+\]"
EMOJI = r"[\U0001F300-\U0001FAFF\u2600-\u27BF]"
FORMAT = [
    ("Bold-header list item", r"(?m)^\s*(?:[-*•]|\d+[.)])\s+(?:%s\s*)?\*\*[^*\n]+\*\*\s*[:.—–-]?|^\s*(?:[-*•]|\d+[.)])\s+\*\*[^*\n]+:\*\*" % EMOJI),
    ("Emoji opening a heading or item", r"(?m)^\s*(?:#+\s*|[-*•]\s+|\d+[.)]\s+)?%s" % EMOJI),
    ("Rule between sections (---)", r"(?m)^(?:---+|\*\*\*+|___+)\s*$"),
    (CURLY, r"[“”‘’]"),
    ("Dash (— or –)", r"[—–]"),
]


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
    for pattern in (r"```.*?```", r"<!--.*?-->", r"`[^`\n]+`", r"https?://\S+"):
        text = re.sub(pattern, blank, text, flags=re.S)
    return text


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
    """Return (line, excerpt) for every match; overlapping matches count once."""
    taken, hits = [], []
    for pattern in patterns:
        for m in re.finditer(pattern, folded):
            a, b = m.span()
            if a == b or any(a < y and x < b for x, y in taken):
                continue
            taken.append((a, b))
            start = a + len(m.group()) - len(m.group().lstrip())
            hits.append((text.count("\n", 0, start) + 1, " ".join(text[a:b].split())))
    return sorted(hits)


def is_name_list(excerpt):
    """'Kepler, Galileo and Newton' is a list of names, not a rhetorical triad."""
    items = re.split(r",? (?:ve|veya|ya da|and|or) |, ", excerpt)
    return sum(item[0].isupper() for item in items if item) >= 2


def scan(text, lang):
    prose = mask(text)
    folded = fold(prose, lang)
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
    formatting = [(name, len(re.findall(pattern, prose))) for name, pattern in FORMAT
                  if not (name == CURLY and lang == "tr")]  # curly is the standard form in Turkish
    formatting.append(("Bold in text", len(re.findall(r"\*\*[^*\n]+\*\*", prose))))
    return signs, [(name, n) for name, n in formatting if n]


def measure(text):
    prose = drop_inner_dots(re.sub(r"(?m)^\s*#.*$", "", mask(text)))
    sentences = [s for s in re.split(r"(?<=[.!?…])\s+|\n{2,}|\n(?=\s*[-*•\d])", prose) if len(re.findall(r"\w+", s)) > 1]
    lengths = [len(re.findall(r"[\w'’-]+", s)) for s in sentences]
    return {"words": len(re.findall(r"[\w'’-]+", prose)), "sentences": len(lengths),
            "mean": statistics.mean(lengths) if lengths else 0, "sd": statistics.pstdev(lengths) if lengths else 0,
            "punctuation": Counter(re.findall(r"[,;:()?!…—–]", prose))}


def structure(text):
    """Rhythm and density of specifics, over paragraphs of two or more sentences. None if the text is too short."""
    paragraphs = []
    for p in re.split(r"\n+", drop_inner_dots(mask(text))):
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


NUMBER_WORDS = r"\b(iki|üç|dört|beş|altı|yedi|sekiz|dokuz|yirmi|otuz|kırk|elli|altmış|yetmiş|seksen|doksan|yüzde|bin|binlerce|milyon|milyar|yarısı|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|hundreds?|thousands?|millions?|billions?|half)\b"


def facts(text):
    """The parts a rewrite must not lose or invent."""
    text = re.sub(r"[?&](?:utm_\w+|referrer)=[^&\s)>\]\"]*", "", text)  # dropping a tracking parameter is not a loss
    text = re.sub(dict(ARTIFACTS)[PLACEHOLDER], " ", text)
    text = re.sub(DEBRIS, " ", text)  # the number inside a citation marker is not a fact
    found = {"link": {link.rstrip(".,;:!?'`*’”") for link in re.findall(r"https?://[^\s)>\]\"]+", text)}}
    text = re.sub(r"https?://\S+", " ", text)
    found["number"] = {n.rstrip(".,:/") for n in re.findall(r"\d[\d.,:/]*", text)}
    found["number word"] = set(re.findall(NUMBER_WORDS, text.lower()))
    found["quote"] = {" ".join(q.split()) for q in re.findall(r"[\"“«]([^\"”»\n]{3,}?)[\"”»]", text)}
    text = re.sub(r"(?m)^(\s*(?:[-*•]|\d+[.)])\s+)\*\*[^*\n]+\*\*:?", r"\1", text)  # bold item headers are not names
    text = re.sub(r"(?m)^\s*(#.*|\s*(?:[-*•]|\d+[.)])\s+)", "\n", text.replace("**", ""))
    # A capital that opens a sentence is not a name; an apostrophe and what follows it is dropped.
    found["name"] = {n for n in re.findall(r"(?<=[\w,;)] )([A-ZÂÇĞİÎÖŞÜÛ][\w-]+)", text) if n != "I"}
    return found


def occurs(value, text):
    """True if value stands in text as whole words, so that "Can" is not found inside "Canada"."""
    return re.search(r"(?<!\w)" + re.escape(value) + r"(?!\w)", text) is not None


def compare(old, new):
    old, new = old.replace("–", "-"), new.replace("–", "-")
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
            return sys.stdin.read()
        with open(path, encoding="utf-8") as f:
            return f.read()
    except (OSError, UnicodeDecodeError) as e:
        sys.exit(f"Cannot read {path} ({e.__class__.__name__})")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", help="text file, or - for standard input")
    p.add_argument("--lang", choices=["auto", "en", "tr"], default="auto")
    p.add_argument("--before", metavar="OLD", help="the version before the rewrite")
    p.add_argument("--examples", type=int, default=6, help="examples to show per category (default 6)")
    a = p.parse_args()

    text = read(a.file)
    if not text.strip():
        sys.exit("The text is empty.")
    old = read(a.before) if a.before else ""
    lang = detect_language(old + "\n" + text) if a.lang == "auto" else a.lang
    signs, formatting = scan(text, lang)
    m = measure(text)
    count = {s: sum(len(hits) for _, strength, hits in signs if strength == s) for s in (CERTAIN, STRONG, WEAK)}
    enough = m["words"] >= 150

    def rate(n):
        return f" ({n * 1000 / m['words']:.1f} per 1000 words)" if enough else ""

    print(f"Language: {lang} | {m['words']} words, {m['sentences']} sentences | sentence length mean {m['mean']:.1f}, sd {m['sd']:.1f}")
    print(f"Signs: certain {count[CERTAIN]}, strong {count[STRONG]}{rate(count[STRONG])}, weak {count[WEAK]}{rate(count[WEAK])}"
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
            print("  (Turkish medians: human 0.45 / 14% / 1.6 / 37 / 4 / 0, model 0.35 / 0% / 0.5 / 0 / 0 / 8; ranges overlap, genre matters)")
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
        def tally(found):
            """Certain and strong signs; placeholders apart, because a template is supposed to have them."""
            blanks = sum(len(hits) for name, _, hits in found if name == PLACEHOLDER)
            return sum(len(hits) for _, strength, hits in found if strength != WEAK) - blanks, blanks

        (old_signs, old_blanks), (new_signs, new_blanks) = tally(scan(old, lang)[0]), tally(signs)
        print(f"\nComparison: {measure(old)['words']} → {m['words']} words, certain+strong signs {old_signs} → {new_signs}"
              + (f", placeholders {old_blanks} → {new_blanks}" if old_blanks or new_blanks else ""))
        s_old, s_new = structure(old), structure(text)
        if s_old and s_new:
            print(f"  Sentence length sd/mean {s_old['variation']:.2f} → {s_new['variation']:.2f} (a drop means a flatter rhythm)")
        print("\n".join(compare(old, text)) or "  No difference in numbers, names, quotes or links.")


if __name__ == "__main__":
    main()
