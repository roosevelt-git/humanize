import pathlib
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
        self.assertIn("Unfilled placeholder", names("Başvurunuzu [Birim] inceleyecek.", "tr"))

    def test_code_and_links_are_ignored_and_lines_stay_right(self):
        text = "Fine.\n\n```\na testament to code\n```\n\nIt is a testament to nothing. See https://a.org/robust and `crucial`.\n"
        self.assertEqual([("Inflated significance", "strong", [(7, "testament to")])], scan.scan(text, "en")[0])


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
        self.assertIn("human 0.45 / 14% / 1.6 / 37 / 4 / 0, model 0.35 / 0% / 0.5 / 0 / 0 / 8", out)

    def test_errors(self):
        self.assertIn("The text is empty.", self.run_scan("-").stderr)
        missing = self.run_scan("does-not-exist.md")
        self.assertEqual(1, missing.returncode)
        self.assertIn("Cannot read does-not-exist.md", missing.stderr)


if __name__ == "__main__":
    unittest.main()
