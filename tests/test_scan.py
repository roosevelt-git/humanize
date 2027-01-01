import pathlib
import re
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = pathlib.Path(__file__).resolve().parent.parent / "skills" / "humanize" / "scripts"
sys.path.insert(0, str(SCRIPTS))
import scan  # noqa: E402

AI_EN = ("The bridge stands as a testament to local engineering, highlighting its importance. "
         "It isn't just a crossing, it's a symbol. Experts argue that it plays a pivotal role in the region.")
AI_TR = ("Bu köprü bölgenin gelişiminde önemli bir rol oynamaktadır. Köprü sadece bir geçit değil, aynı zamanda bir simgedir. "
         "Uzmanlara göre ulaşım da kritiktir.")


def names(text, lang):
    return {name for name, _, _ in scan.scan(text, lang)[0]}


class Patterns(unittest.TestCase):
    def test_english_signs(self):
        self.assertLessEqual({"Inflated significance", "Tacked-on commentary (-ing)", "Negative parallelism", "Vague attribution"},
                             names(AI_EN, "en"))

    def test_turkish_signs(self):
        self.assertLessEqual({"Inflated significance", "Importance label (says it matters, not why)", "Negative parallelism",
                              "Vague attribution"}, names(AI_TR, "tr"))

    def test_announcement_formulas(self):
        self.assertIn("Announcement formula", names("I am thrilled to share that I got the job. On to the next chapter!", "en"))
        self.assertIn("Announcement formula", names("Yeni görevimi heyecanla paylaşmak istiyorum. Bu yolculukta yanımda olanlara teşekkürler.", "tr"))
        self.assertEqual([], scan.scan("The journey to Leeds takes two hours. Read the next chapter by Monday.", "en")[0])
        self.assertEqual([], scan.scan("Leeds yolculuğu iki saat sürüyor.", "tr")[0])

    def test_plain_text_is_clean(self):
        for lang, text in (("en", "We moved the server on 4 May. It was down for two hours, and nobody noticed."),
                           ("tr", "Sunucuyu 4 Mayıs'ta taşıdık. İki saat kapalı kaldı, kimse fark etmedi.")):
            with self.subTest(lang=lang):
                self.assertEqual([], scan.scan(text, lang)[0])

    def test_formal_turkish_ending_is_not_a_sign(self):
        self.assertEqual([], scan.scan("Komisyon her ayın ilk salı günü toplanmaktadır.", "tr")[0])

    def test_turkish_capital_i(self):
        self.assertEqual("ışık istanbul", scan.fold("IŞIK İSTANBUL", "tr"))
        self.assertIn("Vague attribution", names("UZMANLARA GÖRE hava ısınıyor.", "tr"))

    def test_turkish_circumflex(self):
        for text in ("Kule şehrin simgesi haline geldi.", "Kule şehrin simgesi hâline geldi."):
            with self.subTest(text=text):
                self.assertIn("Inflated significance", names(text, "tr"))
        self.assertEqual("hala aşık", scan.fold("HÂLÂ ÂŞIK", "tr"))

    def test_every_dash_is_counted(self):
        for text, n in (("— Kimsin?\n– Ali.", 2), ("Sonuç — beklendiği gibi — iyiydi. 2019–2021 arası sürdü.", 3),
                        ("Sonuç -beklendiği gibi- iyiydi. 2019-2021 arası sürdü.", 0), ("See `a — b` and https://a.org/x–y now.", 0)):
            for lang in ("en", "tr"):
                with self.subTest(text=text, lang=lang):
                    self.assertEqual(n, dict(scan.scan(text, lang)[1]).get("Dash (— or –)", 0))

    def test_curly_quotes_are_standard_in_turkish(self):
        text = "Atatürk’ün “Ne mutlu Türk’üm diyene!” sözü."
        self.assertEqual([], scan.scan(text, "tr")[1])
        self.assertEqual([("Curly quote or apostrophe", 4)], scan.scan(text, "en")[1])

    def test_name_list_is_not_a_triad(self):
        self.assertNotIn("Rule of three", names("It was built by Kepler, Galileo and Newton.", "en"))
        self.assertIn("Rule of three", names("It is fast, secure and scalable.", "en"))

    def test_artifacts_and_placeholders(self):
        text = "See :contentReference[oaicite:3]{index=3} and https://a.org/x?utm_source=chatgpt.com. Ask [Contact Name] by [tarih]."
        self.assertLessEqual({"ChatGPT artifact", "Chatbot tracking parameter", "Unfilled placeholder"}, names(text, "en"))
        self.assertEqual([], scan.scan("See [the title page](https://a.org/x) and items[0].", "en")[0])
        for blank in ("[Birim]", "[İsim]", "[isim]", "[Ad]", "[Müşteri]", "[Müşteri Adı]", "[Adres]", "[Ürün adı]"):
            with self.subTest(blank=blank):
                self.assertIn("Unfilled placeholder", names(f"Sayın {blank}, başvurunuz alındı.", "tr"))
        for text in ("Bkz. [Adres](https://a.org/x).", "Bu söz [adalet] üzerinedir.", "Dizi [adet] ile başlar."):
            with self.subTest(text=text):
                self.assertNotIn("Unfilled placeholder", names(text, "tr"))

    def test_a_passage_in_several_categories_counts_once(self):
        signs, _, count = scan.scan("It grew, underscoring its importance.", "en")
        self.assertEqual(3, len(signs))
        self.assertEqual((1, 1), (count["strong"], count["certain+strong"]))
        text = "Bu durum köprünün önemini vurgulamaktadır. Uzmanlara göre köprü eskidir."
        self.assertEqual(3, sum(len(hits) for _, strength, hits in scan.scan(text, "tr")[0] if strength == "strong"))
        self.assertEqual(2, scan.scan(text, "tr")[2]["strong"])
        self.assertEqual((0, 1), tuple(scan.scan("Sayın [İsim], merhaba.", "tr")[2][k] for k in ("certain", scan.PLACEHOLDER)))

    def test_a_link_leaves_the_end_of_the_sentence(self):
        for text in ("Rapor [burada](https://a.org/x). Sonuç olarak karar çıktı.", "Rapor burada: https://a.org/x. Sonuç olarak karar çıktı."):
            with self.subTest(text=text):
                self.assertEqual(2, scan.measure(text)["sentences"])
                self.assertEqual(0, scan.measure(text)["punctuation"]["("])
                self.assertIn("Summary closing", names(text, "tr"))
        self.assertEqual(1, scan.measure("Köprü (eski olan) kapandı.")["punctuation"]["("])

    def test_code_and_links_are_ignored_and_lines_stay_right(self):
        text = "Fine.\n\n```\na testament to code\n```\n\nIt is a testament to nothing. See https://a.org/robust and `crucial`.\n"
        self.assertEqual([("Inflated significance", "strong", [(7, "testament to")])], scan.scan(text, "en")[0])


class TurkishMeasured(unittest.TestCase):
    """Patterns whose strength was set by the measurement in references/turkish-measurement.md."""

    def strengths(self, text):
        return {name: strength for name, strength, _ in scan.scan(text, "tr")[0]}

    def test_a_crowd_that_speaks_is_a_sign_and_a_named_person_is_not(self):
        self.assertEqual("strong", self.strengths("Yetkililer çalışmaların süreceğini belirtti.").get("Vague attribution"))
        self.assertEqual({}, self.strengths("Baraj Müdürü Selin Kaya çalışmaların süreceğini söyledi."))

    def test_habit_words_are_weak(self):
        for text in ("Bunu yalnızca Ali biliyordu.", "Yine de geldi.", "Kapı açıktı. Oysa kimse yoktu.", "Soğuk ama sıcak bir şehir."):
            with self.subTest(text=text):
                self.assertEqual({"Habit of current models": "weak"}, self.strengths(text))
        self.assertEqual({}, self.strengths("Bunu sadece Ali biliyordu."))

    def test_opposition(self):
        for text in ("Köprü sadece bir geçit değil.", "Köprü ulaşımı kolaylaştırmakla kalmıyor, aynı zamanda kenti süslüyor.",
                     "Sadece hızlı, ucuz ve güvenli değil, aynı zamanda sessiz."):
            with self.subTest(text=text):
                self.assertIn("Negative parallelism", self.strengths(text))
        self.assertEqual({"Plain opposition (X değil, Y)": "weak"}, self.strengths("Sorun ekran değil, alışkanlık."))
        self.assertNotIn("Negative parallelism", self.strengths("Bugün hava güzel değil. Yarın düzelir."))

    def test_words_of_human_sales_copy_are_not_strong(self):
        self.assertEqual({"Promotional word (common in human copy too)": "weak"}, self.strengths("Ekibimiz kapsamlı bir rapor hazırlar."))
        self.assertIn("AI vocabulary (mostly older models)", self.strengths("Otel size eşsiz bir tatil deneyimi sunuyor."))

    def test_a_named_witness_is_pointed_out(self):
        for text in ("Köşedeki berber Cemal Usta dükkânı kapatıyor.", "Şoför güldü. \"Duman bu, sıkılınca gider\" dedi."):
            with self.subTest(text=text):
                self.assertEqual({scan.WITNESS: "weak"}, self.strengths(text))
        for text in ("Bu usta işini bilir.", "Yaşlı teyze kapıyı açtı.", "Bakan, \"" + "sulama projesi kapsamında yer alan " * 4 + "barajı açtık\" dedi."):
            with self.subTest(text=text):
                self.assertNotIn(scan.WITNESS, self.strengths(text))

    def test_literal_sentences_have_no_strong_sign(self):
        for text in ("Kullanıcılar uyarı ekranını görünce durdu.", "Vatandaşlar öneri kutusuna not bıraktı.", "Çalışmalar gösteriş için yapılmadı.",
                     "Bu yolculuk üç saat sürdü.", "Derin bir kuyu kazdılar.", "Zengin bir tüccarın kızıydı.", "Bahçede büyük bir yer ayırdık.",
                     "Köyün ötesinde küçük bir dere akıyor.", "Doktor sadece hafta içi çalışıyor, cumartesi açık değil.", "Kapısını araladı ve dışarı baktı.",
                     "Bu özellik ayarlar menüsünde gösterilir.", "Kapıyı değil, pencereyi açtım.", "Yarın dede oluyorum.", "Evdeki usta öğleden sonra gitti.",
                     "Bebek için süt şart.", "Yemekte tuz önemli.", "Bu yüzük çok değerli.", "Sınavda en önemli konu trigonometriydi.",
                     "Yalnız yaşamak kolay değil.", "Otobüs değil, bir minibüs geldi.", "Kahveyi sadece sabahları içerim ama bugün öyle değil.",
                     "Vatandaşlar sabahtan beri beklediklerini söyledi.", "Araştırmacılar ayıların yavrularını uyardığını filme aldı.",
                     "Bu durum babamı üzdü ve bize de öfkesini gösterdi.", "Kil elde şekillendirilir.", "Annem dolmaları derin ve geniş bir tencerede pişirdi.",
                     "Kardan dolayı okullar tatil olmaya devam edecek.", "Babam otuz yıl aynı fabrikada usta olarak hizmet verdi.",
                     "Fiyatlar arasında önemli bir fark yok."):
            with self.subTest(text=text):
                self.assertNotIn("strong", self.strengths(text).values())
                self.assertNotIn(scan.WITNESS, self.strengths(text))

    def test_calques(self):
        name = "Possible calque (check every noun-verb pair, the list is far from complete)"
        for text in ("Zinciri kesen önlemler sunulur.", "Saldırı yolunu dikkatli biçimde yürütüyoruz.", "Sorunları adresliyoruz.",
                     "Riskler iş etkisine göre sıralanır.", "Tespit boşluğu tablosu hazırlanır.", "Testi önemli varlık ve risk senaryosu etrafında tasarlıyoruz."):
            with self.subTest(text=text):
                self.assertEqual("weak", self.strengths(text).get(name))
        for text in ("Saldırı zincirini kıracak önlemler var.", "İp zincire takıldı, ipi kestik.", "İhtiyaç sahiplerinin adresleri alındı.", "Masanın etrafında oturduk.",
                     "Sızma testi yaptık.", "Olay müdahalesi için kök neden arandı."):
            with self.subTest(text=text):
                self.assertNotIn(name, self.strengths(text))

    def test_human_habits_are_not_signs(self):
        self.assertEqual({}, self.strengths("Kitaptan ziyade filmi sevdim, fakat ikisi de iyi bir şekilde hazırlanmış."))


class Shape(unittest.TestCase):
    NARROW = " ".join(f"Kelime{i}a kelime{i}b kelime{i}c kelime{i}d kelime{i}e kelime{i}f kelime{i}g kelime{i}h." for i in range(24))
    WIDE = " ".join(["Kurul toplandı."] * 3 + ["Kurul " + "bu konuyu ele alan kararı " * 6 + "açıkladı."]) + " "

    def test_short_text_has_no_shape(self):
        self.assertIsNone(scan.shape("Kurul toplandı. Karar çıktı."))
        self.assertIsNone(scan.shape("Kurul toplandı. " * 12))

    def test_figures(self):
        longest, long, short, vocabulary = scan.shape(self.NARROW)
        self.assertEqual((8, 0, 0, 100), (longest, long, short, vocabulary))
        longest, long, short, _ = scan.shape(self.WIDE * 6)
        self.assertEqual((32, 25, 75), (longest, long, short))

    def test_headings_and_lists_do_not_count(self):
        self.assertEqual(scan.shape(self.NARROW), scan.shape("# Uzun bir başlık\n\n" + self.NARROW + "\n\n- madde bir\n- madde iki"))

    def test_hard_wrapped_text_keeps_its_shape(self):
        import textwrap
        text = "\n\n".join(self.WIDE * 2 for _ in range(3))
        wrapped = "\n\n".join(textwrap.fill(p, 80) for p in text.split("\n\n"))
        self.assertEqual(scan.shape(text), scan.shape(wrapped))
        self.assertEqual(scan.structure(text), scan.structure(wrapped))
        hit = ("Bu satır yeterince uzun bir satırdır ve burada kırılıyor çünkü köprü önemli bir\n"
               "rol oynuyor, üstelik satırların hepsi aynı yerde ve cümlenin tam ortasında\nkesiliyor. Uzmanlara göre köprü eski.")
        self.assertEqual([1, 3], sorted(line for _, strength, hits in scan.scan(hit, "tr")[0] if strength == "strong" for line, _ in hits))

    def test_openings_are_found_in_every_paragraph(self):
        for lang, text, name in (("tr", "Kurul dün toplandı.\n\nSonuç olarak karar çıktı.", "Summary closing"), ("tr", "Kapı açık.\n\nOysa kimse yok.", "Habit of current models"),
                                 ("en", "We met.\n\nIn conclusion, it went well.", "Summary closing"), ("en", "We met.\nMoreover, it rained.", "Connector opening")):
            with self.subTest(text=text):
                self.assertEqual([text.count("\n") + 1], [line for n, _, hits in scan.scan(text, lang)[0] if n == name for line, _ in hits])

    def test_wrapped_markdown(self):
        for text in ("> Bu satır yeterince uzun bir satırdır ve köprü önemli bir\n> rol oynuyor.",
                     "- Bu madde yeterince uzun bir maddedir ve köprü önemli bir\n  rol oynuyor.",
                     "| Ad | Tür |\n|---|---|\n| Köprü | taş |\n\nBu satır yeterince uzun bir satırdır ve köprü önemli bir\nrol oynuyor."):
            with self.subTest(text=text):
                self.assertIn("Inflated significance", names(text, "tr"))
                self.assertEqual(len(text), len(scan.unwrap(text)))

    def test_a_paragraph_per_line_is_not_wrapped_text(self):
        for text in ("İlk paragraf burada biter.\nİkinci paragraf da burada biter.\nÜçüncü de öyle.", "Başlık\nMetin burada.", "- bir\n- iki\n- üç"):
            with self.subTest(text=text):
                self.assertEqual(text, scan.unwrap(text))

    def test_narrow_depends_on_the_genre(self):
        text_shape = (20, 5, 10, 86)
        self.assertTrue(scan.is_narrow(text_shape, "duyuru"))
        self.assertFalse(scan.is_narrow(text_shape, "hikaye"))
        self.assertFalse(scan.is_narrow((40, 40, 10, 76), "duyuru"))

    def test_genre_table_in_the_guide_matches_the_scanner(self):
        references = SCRIPTS.parent / "references"
        table = (references / "turkish-measurement.md").read_text(encoding="utf-8")
        guide = (references / "turkish-genres.md").read_text(encoding="utf-8")
        for genre, (longest, long, _, vocabulary) in scan.GENRES.items():
            with self.subTest(genre=genre):
                self.assertIn("| %s | %d (%d-%d) | %d%% | %d%% |" % (genre, *longest, long[0], vocabulary[0]), table)
                self.assertIn("(`%s`)" % genre, guide)


class Structure(unittest.TestCase):
    def test_abbreviations_and_ordinals_do_not_split_sentences(self):
        self.assertEqual(1, scan.measure("Bu ad M.Ö. 6. yüzyılda Dr. Kaya tarafından okundu.")["sentences"])

    def test_short_text_has_no_structure(self):
        self.assertIsNone(scan.structure("One sentence here. And another one."))

    def test_semicolon_density(self):
        text = "Ekip hazırdı; ürün de hazırdı. Toplantı sabah başladı. " * 12
        self.assertAlmostEqual(1000 / 8, scan.structure(text)["semicolons"])
        self.assertEqual(0, scan.structure(text.replace(";", ","))["semicolons"])

    def test_language(self):
        self.assertEqual("en", scan.detect_language(AI_EN))
        self.assertEqual("tr", scan.detect_language(AI_TR))
        for lang, text in (("tr", "Dükkanın karı geçen yıl %8 arttı, borç hala kapanmadı."), ("tr", "Bugün çok gururluyum! 8 ayda 41 mağaza açtık."),
                           ("en", "Selin Kaya moved to Eskişehir and İzmir."), ("en", "Release notes: exports take 4 seconds.")):
            with self.subTest(text=text):
                self.assertEqual(lang, scan.detect_language(text))


class Compare(unittest.TestCase):
    OLD = 'The team started in Ankara in 2019. Its head, Selin Kaya, said "we are 14 people now". Sales rose 60%. https://x.org/r'

    def test_lost_and_added(self):
        out = "\n".join(scan.compare(self.OLD, "In 2019 the team started in Ankara under Selin Kaya. Sales rose 65%, said Murat."))
        for line in ("LOST  link: https://x.org/r", "LOST  number: 14 | 60", "ADDED number: 65", "ADDED name: Murat",
                     "LOST  quote: we are 14 people now"):
            self.assertIn(line, out)

    def test_reordering_is_not_a_difference(self):
        self.assertEqual([], scan.compare("Sales rose 60% in Ankara.", "Ankara saw sales rise 60%."))

    def test_number_words(self):
        self.assertEqual(["  LOST  number word: ten"], scan.compare("It took ten days.", "It often took days."))
        self.assertEqual([], scan.compare("İki kişi geldi.", "Oraya iki kişi geldi."))
        self.assertEqual([], scan.compare("Masanın altı kirli.", "Masa kirli."))
        self.assertEqual(["  LOST  number word: altı"], scan.compare("Orada altı kişi var.", "Orada kişiler var."))
        self.assertEqual([], scan.compare("Dün altı kişi geldi.", "ALTI kişi geldi dün."))
        self.assertEqual(["  LOST  number word: altı"], scan.compare("Bugün altı kişi geldi.", "Bugün birkaç kişi geldi."))
        self.assertEqual([], scan.compare("It took six days.", "SIX days it took."))

    def test_names_in_parentheses_and_with_foreign_capitals(self):
        for old, new, name in (("Şirket (Siemens) büyüdü.", "Şirket büyüdü.", "Siemens"), ("Müdür (Selin Kaya) geldi.", "Müdür (Selin) geldi.", "Kaya"),
                               ("Orada Élodie ile tanıştık.", "Orada tanıştık.", "Élodie")):
            with self.subTest(old=old):
                self.assertEqual([f"  LOST  name: {name}"], scan.compare(old, new))
        self.assertEqual([], scan.compare("Toplantı bitti. (Karar yarın açıklanacak.)", "Toplantı bitti, karar yarın açıklanacak."))
        self.assertEqual([], scan.compare("Toplantı bitti. (Herkes dağıldı.)", "Toplantı bitti."))

    def test_wrapping_is_not_a_difference(self):
        import textwrap
        text = ("The bridge was inspected last week by the lead engineer Whitmore, who said \"we will reopen the northern lane before the end of March\" "
                "after a long meeting with the council of Bristol and the owners of the harbour.")
        for width in (50, 65, 80):
            with self.subTest(width=width):
                self.assertEqual([], scan.compare(text, textwrap.fill(text, width)))
                self.assertEqual(["  LOST  name: Whitmore"], scan.compare(textwrap.fill(text, width), text.replace(" Whitmore", "")))

    def test_part_of_a_longer_value_does_not_hide_a_difference(self):
        for old, new, line in (
                ("We are 14 people. We started in 2014.", "We started in 2014.", "  LOST  number: 14"),
                ("We started in 2019.", "We started in 2019 with 20 people.", "  ADDED number: 20"),
                ("The rate was 3.5 and then 5.", "The rate was 3.5.", "  LOST  number: 5"),
                ("The report by Can covers Canada.", "The report covers Canada.", "  LOST  name: Can"),
                ("See https://a.org/x and https://a.org/xy.", "See https://a.org/xy.", "  LOST  link: https://a.org/x")):
            with self.subTest(old=old, new=new):
                self.assertEqual([line], scan.compare(old, new))

    def test_removed_debris_is_not_a_lost_number(self):
        self.assertEqual([], scan.compare("Usage fell to 187 :contentReference[oaicite:2]{index=2}. It rose later [cite: 4, 5].",
                                          "Usage fell to 187. It rose later."))
        for debris in (" [oai_citation:0‡a.org](https://a.org/x)", " :oai_citation:3‡a.org (https://a.org/x)"):
            with self.subTest(debris=debris):
                self.assertEqual([], scan.compare(f"Kullanım 187'ye düştü{debris}.", "Kullanım 187'ye düştü (https://a.org/x)."))
        self.assertEqual([], scan.compare("Kullanım 187'ye düştü [span_1](start_span).", "Kullanım 187'ye düştü."))
        self.assertEqual([], scan.compare(':::writing{variant="document" id="12345"}\nKullanım düştü.\n:::', "Kullanım düştü."))
        self.assertEqual(["  LOST  number: 2"], scan.compare("It took 2 days :contentReference[oaicite:2]{index=2}.", "It took days."))

    def test_changing_a_dash_in_a_range_is_not_a_difference(self):
        self.assertEqual([], scan.compare("The London–Bristol line closed in 1998–2004.", "The London-Bristol line closed in 1998-2004."))

    def test_name_with_a_circumflex(self):
        self.assertEqual(["  LOST  name: Âşık"], scan.compare("Kitapta Âşık Veysel var.", "Kitapta Veysel var."))
        self.assertEqual(["  LOST  name: Hakkâri", "  ADDED name: Hakkari"],
                         scan.compare("Orada Hakkâri de var.", "Orada Hakkari de var."))

    def test_punctuation_and_suffixes_are_not_a_difference(self):
        for old, new in (("It began in 2019: a small team.", "It began in 2019 as a small team."),
                         ("Read https://a.org/x.", "Read https://a.org/x first."),
                         ("Ekip Ankara'da kuruldu.", "Kurulduğu yer Ankara."),
                         ("The head is Selin.", "Selin is the head.")):
            with self.subTest(old=old, new=new):
                self.assertEqual([], scan.compare(old, new))

    def test_dropping_a_tracking_parameter_is_not_a_loss(self):
        self.assertEqual([], scan.compare("See https://a.org/x?utm_source=chatgpt.com now.", "See https://a.org/x now."))


class Documents(unittest.TestCase):
    SKILL = SCRIPTS.parent / "SKILL.md"

    def test_steps_are_complete_and_in_order(self):
        steps = self.SKILL.read_text(encoding="utf-8").split("## How to work")[1].split("\n## ")[0]
        self.assertEqual(["1", "2", "3", "4"], re.findall(r"(?m)^\*\*(\d)\. ", steps))

    def test_links_resolve(self):
        for document in (self.SKILL, SCRIPTS.parent.parent.parent / "README.md", *(SCRIPTS.parent / "references").glob("*.md")):
            for target in re.findall(r"\]\((?!https?:)([^)#]+)\)", re.sub(r"`[^`]*`", "", document.read_text(encoding="utf-8"))):
                with self.subTest(document=document.name, target=target):
                    self.assertTrue((document.parent / target).exists())


class CommandLine(unittest.TestCase):
    def run_scan(self, *args, stdin=""):
        return subprocess.run([sys.executable, str(SCRIPTS / "scan.py"), *args], input=stdin, capture_output=True, text=True,
                              encoding="utf-8", env={"PYTHONIOENCODING": "utf-8", "PYTHONDONTWRITEBYTECODE": "1"})

    def test_compare_two_files(self):
        with tempfile.TemporaryDirectory() as d:
            old, new = pathlib.Path(d, "old.md"), pathlib.Path(d, "new.md")
            old.write_text(AI_EN, encoding="utf-8")
            new.write_text("The bridge is a local symbol.", encoding="utf-8")
            r = self.run_scan(str(new), "--before", str(old))
        self.assertEqual(0, r.returncode, r.stderr)
        self.assertRegex(r.stdout, r"certain\+strong signs [4-9] → 0")

    def test_placeholders_are_counted_apart(self):
        with tempfile.TemporaryDirectory() as d:
            old, new = pathlib.Path(d, "old.md"), pathlib.Path(d, "new.md")
            old.write_text("Dear [Client Name], " + AI_EN, encoding="utf-8")
            new.write_text("Dear [Client Name], the bridge is a local symbol.", encoding="utf-8")
            r = self.run_scan(str(new), "--before", str(old))
        self.assertRegex(r.stdout, r"signs [4-9] → 0, placeholders 1 → 1")

    def test_both_versions_are_scanned_in_one_language(self):
        with tempfile.TemporaryDirectory() as d:
            old, new = pathlib.Path(d, "old.md"), pathlib.Path(d, "new.md")
            old.write_text(AI_TR, encoding="utf-8")
            new.write_text("Selin 41 kitap okudu.", encoding="utf-8")
            r = self.run_scan(str(new), "--before", str(old))
        self.assertIn("Language: tr", r.stdout)
        self.assertRegex(r.stdout, r"certain\+strong signs [3-9] → 0")

    def test_short_text_warns_about_rhythm(self):
        self.assertIn("ignore the rhythm figures", self.run_scan("-", stdin="We moved the server. It went well. " * 5).stdout)

    def test_turkish_medians_include_semicolons(self):
        out = self.run_scan("-", "--lang", "tr", stdin="Ekip hazırdı; ürün de hazırdı. Toplantı sabah başladı. " * 12).stdout
        self.assertIn("semicolons 125", out)
        self.assertIn("human 0.50 / 10% / 1.3 / 19 / 2 / 0, model 0.38 / 0% / 0.8 / 6 / 0 / 0", out)

    def test_decomposed_letters_and_byte_order_mark(self):
        import unicodedata
        text = "---\nbaslik: eşsiz\n---\nUzmanlara göre köprü eskidir."
        with tempfile.TemporaryDirectory() as d:
            f = pathlib.Path(d, "a.md")
            f.write_bytes("\ufeff".encode() + unicodedata.normalize("NFD", text).encode())
            out = self.run_scan(str(f), "--lang", "tr").stdout
        self.assertIn("Vague attribution: 1", out)
        self.assertNotIn("eşsiz", out)

    def test_genre_norms(self):
        out = self.run_scan("-", "--lang", "tr", "--genre", "duyuru", stdin=Shape.NARROW).stdout
        self.assertIn("Human duyuru", out)
        self.assertIn("Narrow for the genre", out)
        self.assertIn("Add --genre", self.run_scan("-", "--lang", "tr", stdin=Shape.NARROW).stdout)
        self.assertNotIn("Shape:", self.run_scan("-", "--lang", "en", stdin=Shape.NARROW).stdout)
        self.assertIn("Shape: not measured", self.run_scan("-", "--lang", "tr", "--genre", "kose", stdin="Kurul toplandı.").stdout)
        self.assertEqual(2, self.run_scan("-", "--genre", "roman", stdin="Kurul toplandı.").returncode)

    def test_errors(self):
        self.assertIn("The text is empty.", self.run_scan("-").stderr)
        missing = self.run_scan("does-not-exist.md")
        self.assertEqual(1, missing.returncode)
        self.assertIn("Cannot read does-not-exist.md", missing.stderr)


if __name__ == "__main__":
    unittest.main()
