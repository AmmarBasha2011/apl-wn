"""مولّد تلقائياً — مكتبة wn لـ APL.

مكتبة wn للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wn، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WN_FUNCS = {
    "ون_بروجيكت_باكاج": "wn.project.Package",
    "ون_بروجيكت_باكاج_ريساورك_ملف": "wn.project.Package.resource_file",
    "ون_بروجيكت_بروجيكت": "wn.project.Project",
    "ون_بروجيكت_بروجيكت_ريدم": "wn.project.Project.readme",
    "ون_بروجيكت_بروجيكت_سيتاتيون": "wn.project.Project.citation",
    "ون_بروجيكت_بروجيكت_ليسينس": "wn.project.Project.license",
    "ون_بروجيكت_جلب_بروجيكت": "wn.project.get_project",
    "ون_بروجيكت_خطأ": "wn.ProjectError",
    "ون_بروجيكت_ريساورك_فقط_باكاج": "wn.project.ResourceOnlyPackage",
    "ون_بروجيكت_ريساورك_فقط_باكاج_ريدم": "wn.project.ResourceOnlyPackage.readme",
    "ون_بروجيكت_ريساورك_فقط_باكاج_ريساورك_ملف": "wn.project.ResourceOnlyPackage.resource_file",
    "ون_بروجيكت_ريساورك_فقط_باكاج_سيتاتيون": "wn.project.ResourceOnlyPackage.citation",
    "ون_بروجيكت_ريساورك_فقط_باكاج_ليسينس": "wn.project.ResourceOnlyPackage.license",
    "ون_بروجيكت_كوليكتيون": "wn.project.Collection",
    "ون_بروجيكت_كوليكتيون_باكاجيس": "wn.project.Collection.packages",
    "ون_بروجيكت_هل_باكاج_ديريكتوري": "wn.project.is_package_directory",
    "ون_بروجيكت_هل_كوليكتيون_ديريكتوري": "wn.project.is_collection_directory",
    "ون_بروجيكت_يتيرباكاجيس": "wn.project.iterpackages",
    "ون_برونونسياتيون": "wn.Pronunciation",
    "ون_تاج": "wn.Tag",
    "ون_تاكسونومي_أدنى_ديبث": "wn.taxonomy.min_depth",
    "ون_تاكسونومي_أقصى_ديبث": "wn.taxonomy.max_depth",
    "ون_تاكسونومي_الأقصر_مسار": "wn.taxonomy.shortest_path",
    "ون_تاكسونومي_تاكسونومي_ديبث": "wn.taxonomy.taxonomy_depth",
    "ون_تاكسونومي_روتس": "wn.taxonomy.roots",
    "ون_تاكسونومي_كومون_هيبيرنيمس": "wn.taxonomy.common_hypernyms",
    "ون_تاكسونومي_لويست_كومون_هيبيرنيمس": "wn.taxonomy.lowest_common_hypernyms",
    "ون_تاكسونومي_ليفيس": "wn.taxonomy.leaves",
    "ون_تاكسونومي_هيبيرنيم_باثس": "wn.taxonomy.hypernym_paths",
    "ون_خطأ": "wn.Error",
    "ون_داتاباس_خطأ": "wn.DatabaseError",
    "ون_ديفينيتيون": "wn.Definition",
    "ون_ديفينيتيون_ميتاداتا": "wn.Definition.metadata",
    "ون_ريلاتيون": "wn.Relation",
    "ون_سيميلاريتي_جكن": "wn.similarity.jcn",
    "ون_سيميلاريتي_ريس": "wn.similarity.res",
    "ون_سيميلاريتي_لتش": "wn.similarity.lch",
    "ون_سيميلاريتي_لين": "wn.similarity.lin",
    "ون_سيميلاريتي_مسار": "wn.similarity.path",
    "ون_سيميلاريتي_وب": "wn.similarity.wup",
    "ون_سينس": "wn.Sense",
    "ون_سينس_ادجبوسيتيون": "wn.Sense.adjposition",
    "ون_سينس_ترانسلات": "wn.Sense.translate",
    "ون_سينس_جلب_ريلاتيد": "wn.Sense.get_related",
    "ون_سينس_جلب_ريلاتيد_سينسيتس": "wn.Sense.get_related_synsets",
    "ون_سينس_ريلاتيونس": "wn.Sense.relations",
    "ون_سينس_سينسيت": "wn.Sense.synset",
    "ون_سينس_سينسيت_ريلاتيونس": "wn.Sense.synset_relations",
    "ون_سينس_فراميس": "wn.Sense.frames",
    "ون_سينس_كاونتس": "wn.Sense.counts",
    "ون_سينس_كلمة": "wn.Sense.word",
    "ون_سينس_ليكسيكاليزيد": "wn.Sense.lexicalized",
    "ون_سينس_ميتاداتا": "wn.Sense.metadata",
    "ون_سينس_يكسامبليس": "wn.Sense.examples",
    "ون_سينسيت": "wn.Synset",
    "ون_سينسيت_أدنى_ديبث": "wn.Synset.min_depth",
    "ون_سينسيت_أقصى_ديبث": "wn.Synset.max_depth",
    "ون_سينسيت_الأقصر_مسار": "wn.Synset.shortest_path",
    "ون_سينسيت_ترانسلات": "wn.Synset.translate",
    "ون_سينسيت_جلب_ريلاتيد": "wn.Synset.get_related",
    "ون_سينسيت_ديفينيتيون": "wn.Synset.definition",
    "ون_سينسيت_ديفينيتيونس": "wn.Synset.definitions",
    "ون_سينسيت_ريلاتيونس": "wn.Synset.relations",
    "ون_سينسيت_سينسيس": "wn.Synset.senses",
    "ون_سينسيت_كلمات": "wn.Synset.words",
    "ون_سينسيت_كومون_هيبيرنيمس": "wn.Synset.common_hypernyms",
    "ون_سينسيت_لويست_كومون_هيبيرنيمس": "wn.Synset.lowest_common_hypernyms",
    "ون_سينسيت_ليكسفيل": "wn.Synset.lexfile",
    "ون_سينسيت_ليكسيكاليزيد": "wn.Synset.lexicalized",
    "ون_سينسيت_ليماس": "wn.Synset.lemmas",
    "ون_سينسيت_ميتاداتا": "wn.Synset.metadata",
    "ون_سينسيت_ميرونيمس": "wn.Synset.meronyms",
    "ون_سينسيت_هولونيمس": "wn.Synset.holonyms",
    "ون_سينسيت_هيبونيمس": "wn.Synset.hyponyms",
    "ون_سينسيت_هيبيرنيم_باثس": "wn.Synset.hypernym_paths",
    "ون_سينسيت_هيبيرنيمس": "wn.Synset.hypernyms",
    "ون_سينسيت_يكسامبليس": "wn.Synset.examples",
    "ون_سينسيت_يمبتي": "wn.Synset.empty",
    "ون_عدد": "wn.Count",
    "ون_فاليدات_فاليدات": "wn.validate.validate",
    "ون_فورم": "wn.Form",
    "ون_فورم_برونونسياتيونس": "wn.Form.pronunciations",
    "ون_فورم_تاجس": "wn.Form.tags",
    "ون_كلمة": "wn.Word",
    "ون_كلمة_ترانسلات": "wn.Word.translate",
    "ون_كلمة_ديريفيد_كلمات": "wn.Word.derived_words",
    "ون_كلمة_سينسيتس": "wn.Word.synsets",
    "ون_كلمة_سينسيس": "wn.Word.senses",
    "ون_كلمة_فورمس": "wn.Word.forms",
    "ون_كلمة_ليما": "wn.Word.lemma",
    "ون_كلمة_ميتاداتا": "wn.Word.metadata",
    "ون_كومبات_سينسيكي_سينس_جيتير": "wn.compat.sensekey.sense_getter",
    "ون_كومبات_سينسيكي_سينس_مفتاح_جيتير": "wn.compat.sensekey.sense_key_getter",
    "ون_كومبات_سينسيكي_ونيسكاب": "wn.compat.sensekey.unescape",
    "ون_كومبات_سينسيكي_يسكاب": "wn.compat.sensekey.escape",
    "ون_كونفيجوراتيون_خطأ": "wn.ConfigurationError",
    "ون_لمف_ILI_ديفينيتيون": "wn.lmf.ILIDefinition",
    "ون_لمف_LMF_خطأ": "wn.lmf.LMFError",
    "ون_لمف_LMF_وارنينج": "wn.lmf.LMFWarning",
    "ون_لمف_برونونسياتيون": "wn.lmf.Pronunciation",
    "ون_لمف_تاج": "wn.lmf.Tag",
    "ون_لمف_حمّل": "wn.lmf.load",
    "ون_لمف_ديبيندينسي": "wn.lmf.Dependency",
    "ون_لمف_ديفينيتيون": "wn.lmf.Definition",
    "ون_لمف_ريلاتيون": "wn.lmf.Relation",
    "ون_لمف_سكان_ليكسيكونس": "wn.lmf.scan_lexicons",
    "ون_لمف_سكان_معلومات": "wn.lmf.ScanInfo",
    "ون_لمف_سينتاكتيك_بيهافياور": "wn.lmf.SyntacticBehaviour",
    "ون_لمف_سينس": "wn.lmf.Sense",
    "ون_لمف_سينسيت": "wn.lmf.Synset",
    "ون_لمف_عدد": "wn.lmf.Count",
    "ون_لمف_فرّغ": "wn.lmf.dump",
    "ون_لمف_فورم": "wn.lmf.Form",
    "ون_لمف_ليكسيكال_ريساورك": "wn.lmf.LexicalResource",
    "ون_لمف_ليكسيكال_ينتري": "wn.lmf.LexicalEntry",
    "ون_لمف_ليكسيكون": "wn.lmf.Lexicon",
    "ون_لمف_ليكسيكون_سبيسيفير": "wn.lmf.LexiconSpecifier",
    "ون_لمف_ليكسيكون_يكستينسيون": "wn.lmf.LexiconExtension",
    "ون_لمف_ليما": "wn.lmf.Lemma",
    "ون_لمف_هل_لمف": "wn.lmf.is_lmf",
    "ون_لمف_يكسامبل": "wn.lmf.Example",
    "ون_لمف_يكستيرنال_سينس": "wn.lmf.ExternalSense",
    "ون_لمف_يكستيرنال_سينسيت": "wn.lmf.ExternalSynset",
    "ون_لمف_يكستيرنال_فورم": "wn.lmf.ExternalForm",
    "ون_لمف_يكستيرنال_ليكسيكال_ينتري": "wn.lmf.ExternalLexicalEntry",
    "ون_لمف_يكستيرنال_ليما": "wn.lmf.ExternalLemma",
    "ون_ليكسيكون": "wn.Lexicon",
    "ون_ليكسيكون_ديسكريب": "wn.Lexicon.describe",
    "ون_ليكسيكون_ريكويريس": "wn.Lexicon.requires",
    "ون_ليكسيكون_سبيسيفير": "wn.Lexicon.specifier",
    "ون_ليكسيكون_فروم_سبيسيفير": "wn.Lexicon.from_specifier",
    "ون_ليكسيكون_كونفيدينك": "wn.Lexicon.confidence",
    "ون_ليكسيكون_موديفيد": "wn.Lexicon.modified",
    "ون_ليكسيكون_يكستيندس": "wn.Lexicon.extends",
    "ون_ليكسيكون_يكستينسيونس": "wn.Lexicon.extensions",
    "ون_مورفي_مورفي": "wn.morphy.Morphy",
    "ون_ميتريكس_امبيجويتي": "wn.metrics.ambiguity",
    "ون_ميتريكس_متوسط_امبيجويتي": "wn.metrics.average_ambiguity",
    "ون_وتيل_بروجريس_بار": "wn.util.ProgressBar",
    "ون_وتيل_بروجريس_بار_أغلق": "wn.util.ProgressBar.close",
    "ون_وتيل_بروجريس_بار_حدّث": "wn.util.ProgressBar.update",
    "ون_وتيل_بروجريس_بار_فلاش": "wn.util.ProgressBar.flash",
    "ون_وتيل_بروجريس_بار_فورمات": "wn.util.ProgressBar.format",
    "ون_وتيل_بروجريس_هاندلير": "wn.util.ProgressHandler",
    "ون_وتيل_بروجريس_هاندلير_أغلق": "wn.util.ProgressHandler.close",
    "ون_وتيل_بروجريس_هاندلير_حدّث": "wn.util.ProgressHandler.update",
    "ون_وتيل_بروجريس_هاندلير_ضبط": "wn.util.ProgressHandler.set",
    "ون_وتيل_بروجريس_هاندلير_فلاش": "wn.util.ProgressHandler.flash",
    "ون_وتيل_سينسيت_يد_فورماتير": "wn.util.synset_id_formatter",
    "ون_وردنيت": "wn.Wordnet",
    "ون_وردنيت_ديسكريب": "wn.Wordnet.describe",
    "ون_وردنيت_سينس": "wn.Wordnet.sense",
    "ون_وردنيت_سينسيت": "wn.Wordnet.synset",
    "ون_وردنيت_سينسيتس": "wn.Wordnet.synsets",
    "ون_وردنيت_سينسيس": "wn.Wordnet.senses",
    "ون_وردنيت_كلمات": "wn.Wordnet.words",
    "ون_وردنيت_كلمة": "wn.Wordnet.word",
    "ون_وردنيت_ليكسيكونس": "wn.Wordnet.lexicons",
    "ون_وردنيت_ليماس": "wn.Wordnet.lemmas",
    "ون_وردنيت_يكسبانديد_ليكسيكونس": "wn.Wordnet.expanded_lexicons",
    "ون_ون_وارنينج": "wn.WnWarning",
    "ون_يك_حمّل": "wn.ic.load",
    "ون_يك_سينسيت_بروبابيليتي": "wn.ic.synset_probability",
    "ون_يك_كومبوت": "wn.ic.compute",
    "ون_يك_ينفورماتيون_كونتينت": "wn.ic.information_content",
    "ون_يكسامبل": "wn.Example",
    "ون_يكسامبل_ميتاداتا": "wn.Example.metadata",
    "ون_يلي_ILI_بروتوكول": "wn.ili.ILIProtocol",
    "ون_يلي_ILI_بروتوكول_ديفينيتيون": "wn.ili.ILIProtocol.definition",
    "ون_يلي_جلب": "wn.ili.get",
    "ون_يلي_جلب_بروبوسيد": "wn.ili.get_proposed",
    "ون_يلي_جلب_كل": "wn.ili.get_all",
    "ون_يلي_جلب_كل_بروبوسيد": "wn.ili.get_all_proposed",
    "ون_يلي_حمّل_تسف": "wn.ili.load_tsv",
    "ون_يلي_هل_يلي_تسف": "wn.ili.is_ili_tsv",
}

WN_CONSTS = {
    "ون_تاكسونومي_ADJ": "wn.taxonomy.ADJ",
    "ون_تاكسونومي_ADJ_SAT": "wn.taxonomy.ADJ_SAT",
    "ون_سيميلاريتي_ADJ": "wn.similarity.ADJ",
    "ون_سيميلاريتي_ADJ_SAT": "wn.similarity.ADJ_SAT",
    "ون_كونستانتس_ADJ": "wn.constants.ADJ",
    "ون_كونستانتس_ADJ_SAT": "wn.constants.ADJ_SAT",
    "ون_كونستانتس_ADP": "wn.constants.ADP",
    "ون_كونستانتس_ADV": "wn.constants.ADV",
    "ون_كونستانتس_CONJ": "wn.constants.CONJ",
    "ون_كونستانتس_NOUN": "wn.constants.NOUN",
    "ون_كونستانتس_OTHER": "wn.constants.OTHER",
    "ون_كونستانتس_VERB": "wn.constants.VERB",
    "ون_كونستانتس_ادبوسيتيون": "wn.constants.ADPOSITION",
    "ون_كونستانتس_ادجيكتيف": "wn.constants.ADJECTIVE",
    "ون_كونستانتس_ادجيكتيف_ساتيليت": "wn.constants.ADJECTIVE_SATELLITE",
    "ون_كونستانتس_ادفيرب": "wn.constants.ADVERB",
    "ون_كونستانتس_فراس": "wn.constants.PHRASE",
    "ون_كونستانتس_كونجونكتيون": "wn.constants.CONJUNCTION",
    "ون_كونستانتس_ونكنون": "wn.constants.UNKNOWN",
    "ون_مورفي_ADJ": "wn.morphy.ADJ",
    "ون_مورفي_ADJ_SAT": "wn.morphy.ADJ_SAT",
    "ون_مورفي_ADV": "wn.morphy.ADV",
    "ون_مورفي_NOUN": "wn.morphy.NOUN",
    "ون_مورفي_VERB": "wn.morphy.VERB",
    "ون_وتيل_بروجريس_بار_FMT": "wn.util.ProgressBar.FMT",
    "ون_يك_ADJ": "wn.ic.ADJ",
    "ون_يك_ADJ_SAT": "wn.ic.ADJ_SAT",
    "ون_يك_ADV": "wn.ic.ADV",
    "ون_يك_NOUN": "wn.ic.NOUN",
    "ون_يك_VERB": "wn.ic.VERB",
    "ون_يلي_TYPE_تشيكينج": "wn.ili.TYPE_CHECKING",
}

IMPORT_MODULES = ['wn', 'wn.compat.sensekey', 'wn.constants', 'wn.ic', 'wn.ili', 'wn.lmf', 'wn.metrics', 'wn.morphy', 'wn.project', 'wn.similarity', 'wn.taxonomy', 'wn.util', 'wn.validate']
IMPORT_CHECK = r"(?<![\w.])(?:wn)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WN_HELP = [
    "# wn - مكتبة wn للغة APL",
]

_WN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wn_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WN_CONSTS:
        return WN_CONSTS[word]
    if word in WN_FUNCS:
        return WN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WN_TOKEN.sub(_wn_replace, text)
