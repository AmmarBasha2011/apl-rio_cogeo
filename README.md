Last updated: 2026-12-05

# مكتبة rio_cogeo للغة APL

مكتبة rio_cogeo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rio_cogeo`.

## التثبيت

```
عمار مكتبة تحميل rio_cogeo
```

أو من داخل مشروعك:

```apl
استورد rio_cogeo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rio_cogeo`، فلازم تكون متسطبة:

```
pip install rio-cogeo
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 40، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريو_كوجيو_بروفيليس_COG_بروفيليس` | `rio_cogeo.profiles.COGProfiles` | دالة |
| `ريو_كوجيو_بروفيليس_COG_بروفيليس_جلب` | `rio_cogeo.profiles.COGProfiles.get` | دالة |
| `ريو_كوجيو_بروفيليس_JPEG_بروفيل` | `rio_cogeo.profiles.JPEGProfile` | دالة |
| `ريو_كوجيو_بروفيليس_LERC_بروفيل` | `rio_cogeo.profiles.LERCProfile` | دالة |
| `ريو_كوجيو_بروفيليس_LZMA_بروفيل` | `rio_cogeo.profiles.LZMAProfile` | دالة |
| `ريو_كوجيو_بروفيليس_LZW_بروفيل` | `rio_cogeo.profiles.LZWProfile` | دالة |
| `ريو_كوجيو_بروفيليس_RAW_بروفيل` | `rio_cogeo.profiles.RAWProfile` | دالة |
| `ريو_كوجيو_بروفيليس_WEBP_بروفيل` | `rio_cogeo.profiles.WEBPProfile` | دالة |
| `ريو_كوجيو_بروفيليس_ZSTD_بروفيل` | `rio_cogeo.profiles.ZSTDProfile` | دالة |
| `ريو_كوجيو_بروفيليس_باكبيتس_بروفيل` | `rio_cogeo.profiles.PACKBITSProfile` | دالة |
| `ريو_كوجيو_بروفيليس_ديفلات_بروفيل` | `rio_cogeo.profiles.DEFLATEProfile` | دالة |
| `ريو_كوجيو_بروفيليس_ليركديفلات_بروفيل` | `rio_cogeo.profiles.LERCDEFLATEProfile` | دالة |
| `ريو_كوجيو_بروفيليس_ليركزستد_بروفيل` | `rio_cogeo.profiles.LERCZSTDProfile` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_بدكس_بارام_نوع` | `rio_cogeo.scripts.cli.BdxParamType` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_بدكس_بارام_نوع_كونفيرت` | `rio_cogeo.scripts.cli.BdxParamType.convert` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_ثريدس_بارام_نوع` | `rio_cogeo.scripts.cli.ThreadsParamType` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_ثريدس_بارام_نوع_كونفيرت` | `rio_cogeo.scripts.cli.ThreadsParamType.convert` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_نوداتا_بارام_نوع` | `rio_cogeo.scripts.cli.NodataParamType` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_نوداتا_بارام_نوع_كونفيرت` | `rio_cogeo.scripts.cli.NodataParamType.convert` | دالة |
| `ريو_كوجيو_كوجيو_تيمبوراري_راستير_ملف` | `rio_cogeo.cogeo.TemporaryRasterFile` | دالة |
| `ريو_كوجيو_كوجيو_جلب_بيانات_وفسيت` | `rio_cogeo.cogeo.get_data_offset` | دالة |
| `ريو_كوجيو_كوجيو_كوج_ترانسلات` | `rio_cogeo.cogeo.cog_translate` | دالة |
| `ريو_كوجيو_كوجيو_كوج_فاليدات` | `rio_cogeo.cogeo.cog_validate` | دالة |
| `ريو_كوجيو_كوجيو_كوج_معلومات` | `rio_cogeo.cogeo.cog_info` | دالة |
| `ريو_كوجيو_موديلس_IFD` | `rio_cogeo.models.IFD` | دالة |
| `ريو_كوجيو_موديلس_باند_ميتاداتا` | `rio_cogeo.models.BandMetadata` | دالة |
| `ريو_كوجيو_موديلس_بروفيل` | `rio_cogeo.models.Profile` | دالة |
| `ريو_كوجيو_موديلس_جيو` | `rio_cogeo.models.Geo` | دالة |
| `ريو_كوجيو_موديلس_قاموس_ليك` | `rio_cogeo.models.DictLike` | دالة |
| `ريو_كوجيو_موديلس_معلومات` | `rio_cogeo.models.Info` | دالة |
| `ريو_كوجيو_وتيلس_جلب_زومس` | `rio_cogeo.utils.get_zooms` | دالة |
| `ريو_كوجيو_وتيلس_جلب_ويب_وبتيميزيد_بارامس` | `rio_cogeo.utils.get_web_optimized_params` | دالة |
| `ريو_كوجيو_وتيلس_نون_الفا_ينديكسيس` | `rio_cogeo.utils.non_alpha_indexes` | دالة |
| `ريو_كوجيو_وتيلس_يملك_الفا_باند` | `rio_cogeo.utils.has_alpha_band` | دالة |
| `ريو_كوجيو_وتيلس_يملك_ماسك_باند` | `rio_cogeo.utils.has_mask_band` | دالة |
| `ريو_كوجيو_يرورس_ريو_كوجيو_خطأ` | `rio_cogeo.errors.RioCogeoError` | دالة |
| `ريو_كوجيو_يرورس_لوسي_كومبريسيون` | `rio_cogeo.errors.LossyCompression` | دالة |
| `ريو_كوجيو_يرورس_نوداتا_الفا_ماسك_وارنينج` | `rio_cogeo.errors.NodataAlphaMaskWarning` | دالة |
| `ريو_كوجيو_يرورس_ينكومباتيبل_بلوك_راستير_حجم` | `rio_cogeo.errors.IncompatibleBlockRasterSize` | دالة |
| `ريو_كوجيو_يرورس_ينكومباتيبل_خيارات` | `rio_cogeo.errors.IncompatibleOptions` | دالة |
| `ريو_كوجيو_سكريبتس_كلي_IN_ميموري_ثريشولد` | `rio_cogeo.scripts.cli.IN_MEMORY_THRESHOLD` | ثابت |
| `ريو_كوجيو_كوجيو_IN_ميموري_ثريشولد` | `rio_cogeo.cogeo.IN_MEMORY_THRESHOLD` | ثابت |
