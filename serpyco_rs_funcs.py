"""مولّد تلقائياً — مكتبة serpyco_rs لـ APL.

مكتبة serpyco_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serpyco_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERPYCO_RS_FUNCS = {
    "سيربيكو_رس_خطأ_عنصر": "serpyco_rs.ErrorItem",
    "سيربيكو_رس_ديكود_خطأ": "serpyco_rs.DecodeError",
    "سيربيكو_رس_ستشيما_فاليداتيون_خطأ": "serpyco_rs.SchemaValidationError",
    "سيربيكو_رس_فاليداتيون_خطأ": "serpyco_rs.ValidationError",
    "سيربيكو_رس_ميتاداتا_أدنى": "serpyco_rs.metadata.Min",
    "سيربيكو_رس_ميتاداتا_أدنى_طول": "serpyco_rs.metadata.MinLength",
    "سيربيكو_رس_ميتاداتا_أقصى": "serpyco_rs.metadata.Max",
    "سيربيكو_رس_ميتاداتا_أقصى_طول": "serpyco_rs.metadata.MaxLength",
    "سيربيكو_رس_ميتاداتا_الياس": "serpyco_rs.metadata.Alias",
    "سيربيكو_رس_ميتاداتا_جسون_ستشيما_يكستينسيون": "serpyco_rs.metadata.JsonSchemaExtension",
    "سيربيكو_رس_ميتاداتا_ديسكريميناتور": "serpyco_rs.metadata.Discriminator",
    "سيربيكو_رس_ميتاداتا_ديسيرياليز_ويث": "serpyco_rs.metadata.deserialize_with",
    "سيربيكو_رس_ميتاداتا_سيرياليز_ويث": "serpyco_rs.metadata.serialize_with",
    "سيربيكو_رس_ميتاداتا_فورمات": "serpyco_rs.metadata.Format",
    "سيربيكو_رس_ميتاداتا_فيلد_فورمات": "serpyco_rs.metadata.FieldFormat",
    "سيربيكو_رس_ميتاداتا_لاشيء_اس_افتراضي_فور_وبتيونال": "serpyco_rs.metadata.NoneAsDefaultForOptional",
    "سيربيكو_رس_ميتاداتا_لاشيء_فورمات": "serpyco_rs.metadata.NoneFormat",
}

SERPYCO_RS_CONSTS = {
}

IMPORT_MODULES = ['serpyco_rs', 'serpyco_rs.metadata']
IMPORT_CHECK = r"(?<![\w.])(?:serpyco_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERPYCO_RS_HELP = [
    "# serpyco_rs - مكتبة serpyco_rs للغة APL",
]

_SERPYCO_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _serpyco_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERPYCO_RS_CONSTS:
        return SERPYCO_RS_CONSTS[word]
    if word in SERPYCO_RS_FUNCS:
        return SERPYCO_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERPYCO_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERPYCO_RS_TOKEN.sub(_serpyco_rs_replace, text)
