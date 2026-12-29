Last updated: 2026-12-05

# مكتبة wn للغة APL

مكتبة wn للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `wn`.

## التثبيت

```
عمار مكتبة تحميل wn
```

أو من داخل مشروعك:

```apl
استورد wn
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `wn`، فلازم تكون متسطبة:

```
pip install wn
```

## الكلمات اللي بتضيفها

**206 عنصراً عربياً** (الدوال: 175، الثوابت: 31).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ون_بروجيكت_باكاج` | `wn.project.Package` | دالة |
| `ون_بروجيكت_باكاج_ريساورك_ملف` | `wn.project.Package.resource_file` | دالة |
| `ون_بروجيكت_بروجيكت` | `wn.project.Project` | دالة |
| `ون_بروجيكت_بروجيكت_ريدم` | `wn.project.Project.readme` | دالة |
| `ون_بروجيكت_بروجيكت_سيتاتيون` | `wn.project.Project.citation` | دالة |
| `ون_بروجيكت_بروجيكت_ليسينس` | `wn.project.Project.license` | دالة |
| `ون_بروجيكت_جلب_بروجيكت` | `wn.project.get_project` | دالة |
| `ون_بروجيكت_خطأ` | `wn.ProjectError` | دالة |
| `ون_بروجيكت_ريساورك_فقط_باكاج` | `wn.project.ResourceOnlyPackage` | دالة |
| `ون_بروجيكت_ريساورك_فقط_باكاج_ريدم` | `wn.project.ResourceOnlyPackage.readme` | دالة |
| `ون_بروجيكت_ريساورك_فقط_باكاج_ريساورك_ملف` | `wn.project.ResourceOnlyPackage.resource_file` | دالة |
| `ون_بروجيكت_ريساورك_فقط_باكاج_سيتاتيون` | `wn.project.ResourceOnlyPackage.citation` | دالة |
| `ون_بروجيكت_ريساورك_فقط_باكاج_ليسينس` | `wn.project.ResourceOnlyPackage.license` | دالة |
| `ون_بروجيكت_كوليكتيون` | `wn.project.Collection` | دالة |
| `ون_بروجيكت_كوليكتيون_باكاجيس` | `wn.project.Collection.packages` | دالة |
| `ون_بروجيكت_هل_باكاج_ديريكتوري` | `wn.project.is_package_directory` | دالة |
| `ون_بروجيكت_هل_كوليكتيون_ديريكتوري` | `wn.project.is_collection_directory` | دالة |
| `ون_بروجيكت_يتيرباكاجيس` | `wn.project.iterpackages` | دالة |
| `ون_برونونسياتيون` | `wn.Pronunciation` | دالة |
| `ون_تاج` | `wn.Tag` | دالة |
| `ون_تاكسونومي_أدنى_ديبث` | `wn.taxonomy.min_depth` | دالة |
| `ون_تاكسونومي_أقصى_ديبث` | `wn.taxonomy.max_depth` | دالة |
| `ون_تاكسونومي_الأقصر_مسار` | `wn.taxonomy.shortest_path` | دالة |
| `ون_تاكسونومي_تاكسونومي_ديبث` | `wn.taxonomy.taxonomy_depth` | دالة |
| `ون_تاكسونومي_روتس` | `wn.taxonomy.roots` | دالة |
| `ون_تاكسونومي_كومون_هيبيرنيمس` | `wn.taxonomy.common_hypernyms` | دالة |
| `ون_تاكسونومي_لويست_كومون_هيبيرنيمس` | `wn.taxonomy.lowest_common_hypernyms` | دالة |
| `ون_تاكسونومي_ليفيس` | `wn.taxonomy.leaves` | دالة |
| `ون_تاكسونومي_هيبيرنيم_باثس` | `wn.taxonomy.hypernym_paths` | دالة |
| `ون_خطأ` | `wn.Error` | دالة |
| `ون_داتاباس_خطأ` | `wn.DatabaseError` | دالة |
| `ون_ديفينيتيون` | `wn.Definition` | دالة |
| `ون_ديفينيتيون_ميتاداتا` | `wn.Definition.metadata` | دالة |
| `ون_ريلاتيون` | `wn.Relation` | دالة |
| `ون_سيميلاريتي_جكن` | `wn.similarity.jcn` | دالة |
| `ون_سيميلاريتي_ريس` | `wn.similarity.res` | دالة |
| `ون_سيميلاريتي_لتش` | `wn.similarity.lch` | دالة |
| `ون_سيميلاريتي_لين` | `wn.similarity.lin` | دالة |
| `ون_سيميلاريتي_مسار` | `wn.similarity.path` | دالة |
| `ون_سيميلاريتي_وب` | `wn.similarity.wup` | دالة |
| `ون_سينس` | `wn.Sense` | دالة |
| `ون_سينس_ادجبوسيتيون` | `wn.Sense.adjposition` | دالة |
| `ون_سينس_ترانسلات` | `wn.Sense.translate` | دالة |
| `ون_سينس_جلب_ريلاتيد` | `wn.Sense.get_related` | دالة |
| `ون_سينس_جلب_ريلاتيد_سينسيتس` | `wn.Sense.get_related_synsets` | دالة |
| `ون_سينس_ريلاتيونس` | `wn.Sense.relations` | دالة |
| `ون_سينس_سينسيت` | `wn.Sense.synset` | دالة |
| `ون_سينس_سينسيت_ريلاتيونس` | `wn.Sense.synset_relations` | دالة |
| `ون_سينس_فراميس` | `wn.Sense.frames` | دالة |
| `ون_سينس_كاونتس` | `wn.Sense.counts` | دالة |
| `ون_سينس_كلمة` | `wn.Sense.word` | دالة |
| `ون_سينس_ليكسيكاليزيد` | `wn.Sense.lexicalized` | دالة |
| `ون_سينس_ميتاداتا` | `wn.Sense.metadata` | دالة |
| `ون_سينس_يكسامبليس` | `wn.Sense.examples` | دالة |
| `ون_سينسيت` | `wn.Synset` | دالة |
| `ون_سينسيت_أدنى_ديبث` | `wn.Synset.min_depth` | دالة |
| `ون_سينسيت_أقصى_ديبث` | `wn.Synset.max_depth` | دالة |
| `ون_سينسيت_الأقصر_مسار` | `wn.Synset.shortest_path` | دالة |
| `ون_سينسيت_ترانسلات` | `wn.Synset.translate` | دالة |
| `ون_سينسيت_جلب_ريلاتيد` | `wn.Synset.get_related` | دالة |
| `ون_سينسيت_ديفينيتيون` | `wn.Synset.definition` | دالة |
| `ون_سينسيت_ديفينيتيونس` | `wn.Synset.definitions` | دالة |
| `ون_سينسيت_ريلاتيونس` | `wn.Synset.relations` | دالة |
| `ون_سينسيت_سينسيس` | `wn.Synset.senses` | دالة |
| `ون_سينسيت_كلمات` | `wn.Synset.words` | دالة |
| `ون_سينسيت_كومون_هيبيرنيمس` | `wn.Synset.common_hypernyms` | دالة |
| `ون_سينسيت_لويست_كومون_هيبيرنيمس` | `wn.Synset.lowest_common_hypernyms` | دالة |
| `ون_سينسيت_ليكسفيل` | `wn.Synset.lexfile` | دالة |
| `ون_سينسيت_ليكسيكاليزيد` | `wn.Synset.lexicalized` | دالة |
| `ون_سينسيت_ليماس` | `wn.Synset.lemmas` | دالة |
| `ون_سينسيت_ميتاداتا` | `wn.Synset.metadata` | دالة |
| `ون_سينسيت_ميرونيمس` | `wn.Synset.meronyms` | دالة |
| `ون_سينسيت_هولونيمس` | `wn.Synset.holonyms` | دالة |
| `ون_سينسيت_هيبونيمس` | `wn.Synset.hyponyms` | دالة |
| `ون_سينسيت_هيبيرنيم_باثس` | `wn.Synset.hypernym_paths` | دالة |
| `ون_سينسيت_هيبيرنيمس` | `wn.Synset.hypernyms` | دالة |
| `ون_سينسيت_يكسامبليس` | `wn.Synset.examples` | دالة |
| `ون_سينسيت_يمبتي` | `wn.Synset.empty` | دالة |
| `ون_عدد` | `wn.Count` | دالة |
| `ون_فاليدات_فاليدات` | `wn.validate.validate` | دالة |
| `ون_فورم` | `wn.Form` | دالة |
| `ون_فورم_برونونسياتيونس` | `wn.Form.pronunciations` | دالة |
| `ون_فورم_تاجس` | `wn.Form.tags` | دالة |
| `ون_كلمة` | `wn.Word` | دالة |
| `ون_كلمة_ترانسلات` | `wn.Word.translate` | دالة |
| `ون_كلمة_ديريفيد_كلمات` | `wn.Word.derived_words` | دالة |
| `ون_كلمة_سينسيتس` | `wn.Word.synsets` | دالة |
| `ون_كلمة_سينسيس` | `wn.Word.senses` | دالة |
| `ون_كلمة_فورمس` | `wn.Word.forms` | دالة |
| `ون_كلمة_ليما` | `wn.Word.lemma` | دالة |
| `ون_كلمة_ميتاداتا` | `wn.Word.metadata` | دالة |
| `ون_كومبات_سينسيكي_سينس_جيتير` | `wn.compat.sensekey.sense_getter` | دالة |
| `ون_كومبات_سينسيكي_سينس_مفتاح_جيتير` | `wn.compat.sensekey.sense_key_getter` | دالة |
| `ون_كومبات_سينسيكي_ونيسكاب` | `wn.compat.sensekey.unescape` | دالة |
| `ون_كومبات_سينسيكي_يسكاب` | `wn.compat.sensekey.escape` | دالة |
| `ون_كونفيجوراتيون_خطأ` | `wn.ConfigurationError` | دالة |
| `ون_لمف_ILI_ديفينيتيون` | `wn.lmf.ILIDefinition` | دالة |
| `ون_لمف_LMF_خطأ` | `wn.lmf.LMFError` | دالة |
| `ون_لمف_LMF_وارنينج` | `wn.lmf.LMFWarning` | دالة |
| `ون_لمف_برونونسياتيون` | `wn.lmf.Pronunciation` | دالة |
| `ون_لمف_تاج` | `wn.lmf.Tag` | دالة |
| `ون_لمف_حمّل` | `wn.lmf.load` | دالة |
| `ون_لمف_ديبيندينسي` | `wn.lmf.Dependency` | دالة |
| `ون_لمف_ديفينيتيون` | `wn.lmf.Definition` | دالة |
| `ون_لمف_ريلاتيون` | `wn.lmf.Relation` | دالة |
| `ون_لمف_سكان_ليكسيكونس` | `wn.lmf.scan_lexicons` | دالة |
| `ون_لمف_سكان_معلومات` | `wn.lmf.ScanInfo` | دالة |
| `ون_لمف_سينتاكتيك_بيهافياور` | `wn.lmf.SyntacticBehaviour` | دالة |
| `ون_لمف_سينس` | `wn.lmf.Sense` | دالة |
| `ون_لمف_سينسيت` | `wn.lmf.Synset` | دالة |
| `ون_لمف_عدد` | `wn.lmf.Count` | دالة |
| `ون_لمف_فرّغ` | `wn.lmf.dump` | دالة |
| `ون_لمف_فورم` | `wn.lmf.Form` | دالة |
| `ون_لمف_ليكسيكال_ريساورك` | `wn.lmf.LexicalResource` | دالة |
| `ون_لمف_ليكسيكال_ينتري` | `wn.lmf.LexicalEntry` | دالة |
| `ون_لمف_ليكسيكون` | `wn.lmf.Lexicon` | دالة |
| `ون_لمف_ليكسيكون_سبيسيفير` | `wn.lmf.LexiconSpecifier` | دالة |
| `ون_لمف_ليكسيكون_يكستينسيون` | `wn.lmf.LexiconExtension` | دالة |
| `ون_لمف_ليما` | `wn.lmf.Lemma` | دالة |
| `ون_لمف_هل_لمف` | `wn.lmf.is_lmf` | دالة |
| `ون_لمف_يكسامبل` | `wn.lmf.Example` | دالة |
| `ون_لمف_يكستيرنال_سينس` | `wn.lmf.ExternalSense` | دالة |
| `ون_لمف_يكستيرنال_سينسيت` | `wn.lmf.ExternalSynset` | دالة |
| `ون_لمف_يكستيرنال_فورم` | `wn.lmf.ExternalForm` | دالة |
| `ون_لمف_يكستيرنال_ليكسيكال_ينتري` | `wn.lmf.ExternalLexicalEntry` | دالة |
| `ون_لمف_يكستيرنال_ليما` | `wn.lmf.ExternalLemma` | دالة |
| `ون_ليكسيكون` | `wn.Lexicon` | دالة |
| `ون_ليكسيكون_ديسكريب` | `wn.Lexicon.describe` | دالة |
| `ون_ليكسيكون_ريكويريس` | `wn.Lexicon.requires` | دالة |
| `ون_ليكسيكون_سبيسيفير` | `wn.Lexicon.specifier` | دالة |
| `ون_ليكسيكون_فروم_سبيسيفير` | `wn.Lexicon.from_specifier` | دالة |
| `ون_ليكسيكون_كونفيدينك` | `wn.Lexicon.confidence` | دالة |
| `ون_ليكسيكون_موديفيد` | `wn.Lexicon.modified` | دالة |
| `ون_ليكسيكون_يكستيندس` | `wn.Lexicon.extends` | دالة |
| `ون_ليكسيكون_يكستينسيونس` | `wn.Lexicon.extensions` | دالة |
| `ون_مورفي_مورفي` | `wn.morphy.Morphy` | دالة |
| `ون_ميتريكس_امبيجويتي` | `wn.metrics.ambiguity` | دالة |
| `ون_ميتريكس_متوسط_امبيجويتي` | `wn.metrics.average_ambiguity` | دالة |
| `ون_وتيل_بروجريس_بار` | `wn.util.ProgressBar` | دالة |
| `ون_وتيل_بروجريس_بار_أغلق` | `wn.util.ProgressBar.close` | دالة |
| `ون_وتيل_بروجريس_بار_حدّث` | `wn.util.ProgressBar.update` | دالة |
| `ون_وتيل_بروجريس_بار_فلاش` | `wn.util.ProgressBar.flash` | دالة |
| `ون_وتيل_بروجريس_بار_فورمات` | `wn.util.ProgressBar.format` | دالة |
| `ون_وتيل_بروجريس_هاندلير` | `wn.util.ProgressHandler` | دالة |
| `ون_وتيل_بروجريس_هاندلير_أغلق` | `wn.util.ProgressHandler.close` | دالة |
| `ون_وتيل_بروجريس_هاندلير_حدّث` | `wn.util.ProgressHandler.update` | دالة |
| `ون_وتيل_بروجريس_هاندلير_ضبط` | `wn.util.ProgressHandler.set` | دالة |
| `ون_وتيل_بروجريس_هاندلير_فلاش` | `wn.util.ProgressHandler.flash` | دالة |
| `ون_وتيل_سينسيت_يد_فورماتير` | `wn.util.synset_id_formatter` | دالة |
| `ون_وردنيت` | `wn.Wordnet` | دالة |
| `ون_وردنيت_ديسكريب` | `wn.Wordnet.describe` | دالة |
| `ون_وردنيت_سينس` | `wn.Wordnet.sense` | دالة |
| `ون_وردنيت_سينسيت` | `wn.Wordnet.synset` | دالة |
| `ون_وردنيت_سينسيتس` | `wn.Wordnet.synsets` | دالة |
| `ون_وردنيت_سينسيس` | `wn.Wordnet.senses` | دالة |
| `ون_وردنيت_كلمات` | `wn.Wordnet.words` | دالة |
| `ون_وردنيت_كلمة` | `wn.Wordnet.word` | دالة |
| `ون_وردنيت_ليكسيكونس` | `wn.Wordnet.lexicons` | دالة |
| `ون_وردنيت_ليماس` | `wn.Wordnet.lemmas` | دالة |
| `ون_وردنيت_يكسبانديد_ليكسيكونس` | `wn.Wordnet.expanded_lexicons` | دالة |
| `ون_ون_وارنينج` | `wn.WnWarning` | دالة |
| `ون_يك_حمّل` | `wn.ic.load` | دالة |
| `ون_يك_سينسيت_بروبابيليتي` | `wn.ic.synset_probability` | دالة |
| `ون_يك_كومبوت` | `wn.ic.compute` | دالة |
| `ون_يك_ينفورماتيون_كونتينت` | `wn.ic.information_content` | دالة |
| `ون_يكسامبل` | `wn.Example` | دالة |
| `ون_يكسامبل_ميتاداتا` | `wn.Example.metadata` | دالة |
| `ون_يلي_ILI_بروتوكول` | `wn.ili.ILIProtocol` | دالة |
| `ون_يلي_ILI_بروتوكول_ديفينيتيون` | `wn.ili.ILIProtocol.definition` | دالة |
| `ون_يلي_جلب` | `wn.ili.get` | دالة |
| `ون_يلي_جلب_بروبوسيد` | `wn.ili.get_proposed` | دالة |
| `ون_يلي_جلب_كل` | `wn.ili.get_all` | دالة |
| `ون_يلي_جلب_كل_بروبوسيد` | `wn.ili.get_all_proposed` | دالة |
| `ون_يلي_حمّل_تسف` | `wn.ili.load_tsv` | دالة |
| `ون_يلي_هل_يلي_تسف` | `wn.ili.is_ili_tsv` | دالة |
| `ون_تاكسونومي_ADJ` | `wn.taxonomy.ADJ` | ثابت |
| `ون_تاكسونومي_ADJ_SAT` | `wn.taxonomy.ADJ_SAT` | ثابت |
| `ون_سيميلاريتي_ADJ` | `wn.similarity.ADJ` | ثابت |
| `ون_سيميلاريتي_ADJ_SAT` | `wn.similarity.ADJ_SAT` | ثابت |
| `ون_كونستانتس_ADJ` | `wn.constants.ADJ` | ثابت |
| `ون_كونستانتس_ADJ_SAT` | `wn.constants.ADJ_SAT` | ثابت |
| `ون_كونستانتس_ADP` | `wn.constants.ADP` | ثابت |
| `ون_كونستانتس_ADV` | `wn.constants.ADV` | ثابت |
| `ون_كونستانتس_CONJ` | `wn.constants.CONJ` | ثابت |
| `ون_كونستانتس_NOUN` | `wn.constants.NOUN` | ثابت |
| `ون_كونستانتس_OTHER` | `wn.constants.OTHER` | ثابت |
| `ون_كونستانتس_VERB` | `wn.constants.VERB` | ثابت |
| `ون_كونستانتس_ادبوسيتيون` | `wn.constants.ADPOSITION` | ثابت |
| `ون_كونستانتس_ادجيكتيف` | `wn.constants.ADJECTIVE` | ثابت |
| `ون_كونستانتس_ادجيكتيف_ساتيليت` | `wn.constants.ADJECTIVE_SATELLITE` | ثابت |
| `ون_كونستانتس_ادفيرب` | `wn.constants.ADVERB` | ثابت |
| `ون_كونستانتس_فراس` | `wn.constants.PHRASE` | ثابت |
| `ون_كونستانتس_كونجونكتيون` | `wn.constants.CONJUNCTION` | ثابت |
| `ون_كونستانتس_ونكنون` | `wn.constants.UNKNOWN` | ثابت |
| `ون_مورفي_ADJ` | `wn.morphy.ADJ` | ثابت |
| `ون_مورفي_ADJ_SAT` | `wn.morphy.ADJ_SAT` | ثابت |
| `ون_مورفي_ADV` | `wn.morphy.ADV` | ثابت |
| `ون_مورفي_NOUN` | `wn.morphy.NOUN` | ثابت |
| `ون_مورفي_VERB` | `wn.morphy.VERB` | ثابت |
| `ون_وتيل_بروجريس_بار_FMT` | `wn.util.ProgressBar.FMT` | ثابت |
| `ون_يك_ADJ` | `wn.ic.ADJ` | ثابت |
| `ون_يك_ADJ_SAT` | `wn.ic.ADJ_SAT` | ثابت |
| `ون_يك_ADV` | `wn.ic.ADV` | ثابت |
| `ون_يك_NOUN` | `wn.ic.NOUN` | ثابت |
| `ون_يك_VERB` | `wn.ic.VERB` | ثابت |
| `ون_يلي_TYPE_تشيكينج` | `wn.ili.TYPE_CHECKING` | ثابت |
