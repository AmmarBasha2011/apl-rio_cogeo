"""مولّد تلقائياً — مكتبة rio_cogeo لـ APL.

مكتبة rio_cogeo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rio_cogeo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RIO_COGEO_FUNCS = {
    "ريو_كوجيو_بروفيليس_COG_بروفيليس": "rio_cogeo.profiles.COGProfiles",
    "ريو_كوجيو_بروفيليس_COG_بروفيليس_جلب": "rio_cogeo.profiles.COGProfiles.get",
    "ريو_كوجيو_بروفيليس_JPEG_بروفيل": "rio_cogeo.profiles.JPEGProfile",
    "ريو_كوجيو_بروفيليس_LERC_بروفيل": "rio_cogeo.profiles.LERCProfile",
    "ريو_كوجيو_بروفيليس_LZMA_بروفيل": "rio_cogeo.profiles.LZMAProfile",
    "ريو_كوجيو_بروفيليس_LZW_بروفيل": "rio_cogeo.profiles.LZWProfile",
    "ريو_كوجيو_بروفيليس_RAW_بروفيل": "rio_cogeo.profiles.RAWProfile",
    "ريو_كوجيو_بروفيليس_WEBP_بروفيل": "rio_cogeo.profiles.WEBPProfile",
    "ريو_كوجيو_بروفيليس_ZSTD_بروفيل": "rio_cogeo.profiles.ZSTDProfile",
    "ريو_كوجيو_بروفيليس_باكبيتس_بروفيل": "rio_cogeo.profiles.PACKBITSProfile",
    "ريو_كوجيو_بروفيليس_ديفلات_بروفيل": "rio_cogeo.profiles.DEFLATEProfile",
    "ريو_كوجيو_بروفيليس_ليركديفلات_بروفيل": "rio_cogeo.profiles.LERCDEFLATEProfile",
    "ريو_كوجيو_بروفيليس_ليركزستد_بروفيل": "rio_cogeo.profiles.LERCZSTDProfile",
    "ريو_كوجيو_سكريبتس_كلي_بدكس_بارام_نوع": "rio_cogeo.scripts.cli.BdxParamType",
    "ريو_كوجيو_سكريبتس_كلي_بدكس_بارام_نوع_كونفيرت": "rio_cogeo.scripts.cli.BdxParamType.convert",
    "ريو_كوجيو_سكريبتس_كلي_ثريدس_بارام_نوع": "rio_cogeo.scripts.cli.ThreadsParamType",
    "ريو_كوجيو_سكريبتس_كلي_ثريدس_بارام_نوع_كونفيرت": "rio_cogeo.scripts.cli.ThreadsParamType.convert",
    "ريو_كوجيو_سكريبتس_كلي_نوداتا_بارام_نوع": "rio_cogeo.scripts.cli.NodataParamType",
    "ريو_كوجيو_سكريبتس_كلي_نوداتا_بارام_نوع_كونفيرت": "rio_cogeo.scripts.cli.NodataParamType.convert",
    "ريو_كوجيو_كوجيو_تيمبوراري_راستير_ملف": "rio_cogeo.cogeo.TemporaryRasterFile",
    "ريو_كوجيو_كوجيو_جلب_بيانات_وفسيت": "rio_cogeo.cogeo.get_data_offset",
    "ريو_كوجيو_كوجيو_كوج_ترانسلات": "rio_cogeo.cogeo.cog_translate",
    "ريو_كوجيو_كوجيو_كوج_فاليدات": "rio_cogeo.cogeo.cog_validate",
    "ريو_كوجيو_كوجيو_كوج_معلومات": "rio_cogeo.cogeo.cog_info",
    "ريو_كوجيو_موديلس_IFD": "rio_cogeo.models.IFD",
    "ريو_كوجيو_موديلس_باند_ميتاداتا": "rio_cogeo.models.BandMetadata",
    "ريو_كوجيو_موديلس_بروفيل": "rio_cogeo.models.Profile",
    "ريو_كوجيو_موديلس_جيو": "rio_cogeo.models.Geo",
    "ريو_كوجيو_موديلس_قاموس_ليك": "rio_cogeo.models.DictLike",
    "ريو_كوجيو_موديلس_معلومات": "rio_cogeo.models.Info",
    "ريو_كوجيو_وتيلس_جلب_زومس": "rio_cogeo.utils.get_zooms",
    "ريو_كوجيو_وتيلس_جلب_ويب_وبتيميزيد_بارامس": "rio_cogeo.utils.get_web_optimized_params",
    "ريو_كوجيو_وتيلس_نون_الفا_ينديكسيس": "rio_cogeo.utils.non_alpha_indexes",
    "ريو_كوجيو_وتيلس_يملك_الفا_باند": "rio_cogeo.utils.has_alpha_band",
    "ريو_كوجيو_وتيلس_يملك_ماسك_باند": "rio_cogeo.utils.has_mask_band",
    "ريو_كوجيو_يرورس_ريو_كوجيو_خطأ": "rio_cogeo.errors.RioCogeoError",
    "ريو_كوجيو_يرورس_لوسي_كومبريسيون": "rio_cogeo.errors.LossyCompression",
    "ريو_كوجيو_يرورس_نوداتا_الفا_ماسك_وارنينج": "rio_cogeo.errors.NodataAlphaMaskWarning",
    "ريو_كوجيو_يرورس_ينكومباتيبل_بلوك_راستير_حجم": "rio_cogeo.errors.IncompatibleBlockRasterSize",
    "ريو_كوجيو_يرورس_ينكومباتيبل_خيارات": "rio_cogeo.errors.IncompatibleOptions",
}

RIO_COGEO_CONSTS = {
    "ريو_كوجيو_سكريبتس_كلي_IN_ميموري_ثريشولد": "rio_cogeo.scripts.cli.IN_MEMORY_THRESHOLD",
    "ريو_كوجيو_كوجيو_IN_ميموري_ثريشولد": "rio_cogeo.cogeo.IN_MEMORY_THRESHOLD",
}

IMPORT_MODULES = ['rio_cogeo', 'rio_cogeo.cogeo', 'rio_cogeo.errors', 'rio_cogeo.models', 'rio_cogeo.profiles', 'rio_cogeo.scripts.cli', 'rio_cogeo.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rio_cogeo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RIO_COGEO_HELP = [
    "# rio_cogeo - مكتبة rio_cogeo للغة APL",
]

_RIO_COGEO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rio_cogeo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RIO_COGEO_CONSTS:
        return RIO_COGEO_CONSTS[word]
    if word in RIO_COGEO_FUNCS:
        return RIO_COGEO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RIO_COGEO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RIO_COGEO_TOKEN.sub(_rio_cogeo_replace, text)
