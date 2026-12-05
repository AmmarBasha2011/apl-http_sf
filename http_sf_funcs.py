"""مولّد تلقائياً — مكتبة http_sf لـ APL.

مكتبة http_sf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية http_sf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTP_SF_FUNCS = {
    "هتب_سف_أنواع_توكين": "http_sf.types.Token",
    "هتب_سف_أنواع_ديسبلي_نص": "http_sf.types.DisplayString",
    "هتب_سف_بار_عنصر_بارس_بار_عنصر": "http_sf.bare_item.parse_bare_item",
    "هتب_سف_بار_عنصر_سير_بار_عنصر": "http_sf.bare_item.ser_bare_item",
    "هتب_سف_باراميتيرس_بارس_بارامس": "http_sf.parameters.parse_params",
    "هتب_سف_باراميتيرس_سير_بارامس": "http_sf.parameters.ser_params",
    "هتب_سف_بارس": "http_sf.parse",
    "هتب_سف_بولين_بارس_بولين": "http_sf.boolean.parse_boolean",
    "هتب_سف_بولين_سير_بولين": "http_sf.boolean.ser_boolean",
    "هتب_سف_بيتيسيق_بارس_بيتيسيق": "http_sf.byteseq.parse_byteseq",
    "هتب_سف_بيتيسيق_سير_بيتيسيق": "http_sf.byteseq.ser_byteseq",
    "هتب_سف_تاريخ_بارس_تاريخ": "http_sf.date.parse_date",
    "هتب_سف_تاريخ_سير_تاريخ": "http_sf.date.ser_date",
    "هتب_سف_توكين_بارس_توكين": "http_sf.token.parse_token",
    "هتب_سف_توكين_سير_توكين": "http_sf.token.ser_token",
    "هتب_سف_حالة_بارسير_حالة": "http_sf.state.ParserState",
    "هتب_سف_حالة_بارسير_حالة_فيل": "http_sf.state.ParserState.fail",
    "هتب_سف_ديسبلي_نص_بارس_ديسبلي_نص": "http_sf.display_string.parse_display_string",
    "هتب_سف_ديسبلي_نص_سير_ديسبلي_نص": "http_sf.display_string.ser_display_string",
    "هتب_سف_ديسيمال_سير_ديسيمال": "http_sf.decimal.ser_decimal",
    "هتب_سف_ديكتيوناري_بارس_ديكتيوناري": "http_sf.dictionary.parse_dictionary",
    "هتب_سف_ديكتيوناري_سير_ديكتيوناري": "http_sf.dictionary.ser_dictionary",
    "هتب_سف_سير": "http_sf.ser",
    "هتب_سف_عنصر_بارس_عنصر": "http_sf.item.parse_item",
    "هتب_سف_عنصر_سير_عنصر": "http_sf.item.ser_item",
    "هتب_سف_قائمة_بارس_قائمة": "http_sf.list.parse_list",
    "هتب_سف_قائمة_سير_قائمة": "http_sf.list.ser_list",
    "هتب_سف_كومبات_باراميتيرس": "http_sf.compat.Parameters",
    "هتب_سف_كومبات_ديكتيوناري": "http_sf.compat.Dictionary",
    "هتب_سف_كومبات_ديكتيوناري_بارس": "http_sf.compat.Dictionary.parse",
    "هتب_سف_كومبات_عنصر": "http_sf.compat.Item",
    "هتب_سف_كومبات_عنصر_بارس": "http_sf.compat.Item.parse",
    "هتب_سف_كومبات_قائمة": "http_sf.compat.List",
    "هتب_سف_كومبات_قائمة_أدرج": "http_sf.compat.List.insert",
    "هتب_سف_كومبات_قائمة_ألحق": "http_sf.compat.List.append",
    "هتب_سف_كومبات_قائمة_بارس": "http_sf.compat.List.parse",
    "هتب_سف_كومبات_قائمة_مدّد": "http_sf.compat.List.extend",
    "هتب_سف_كومبات_ينير_قائمة": "http_sf.compat.InnerList",
    "هتب_سف_كومبات_ينير_قائمة_أدرج": "http_sf.compat.InnerList.insert",
    "هتب_سف_كومبات_ينير_قائمة_ألحق": "http_sf.compat.InnerList.append",
    "هتب_سف_كومبات_ينير_قائمة_انسخ": "http_sf.compat.InnerList.copy",
    "هتب_سف_كومبات_ينير_قائمة_مدّد": "http_sf.compat.InnerList.extend",
    "هتب_سف_نص_بارس_نص": "http_sf.string.parse_string",
    "هتب_سف_نص_سير_نص": "http_sf.string.ser_string",
    "هتب_سف_وتيل_إلى_جسون": "http_sf.util.to_json",
    "هتب_سف_وتيل_ادجوست": "http_sf.util.adjust",
    "هتب_سف_وتيل_ادجوست_فيلد_جسون": "http_sf.util.adjust_field_json",
    "هتب_سف_وتيل_بارس_مفتاح": "http_sf.util.parse_key",
    "هتب_سف_وتيل_تاريخ_ووقت_فروم_تيميستامب": "http_sf.util.datetime_from_timestamp",
    "هتب_سف_وتيل_تجاهل_هتب_وس": "http_sf.util.discard_http_ows",
    "هتب_سف_وتيل_تجاهل_وس": "http_sf.util.discard_ows",
    "هتب_سف_وتيل_جسون_حمّل": "http_sf.util.json_load",
    "هتب_سف_وتيل_جسون_فرّغ": "http_sf.util.json_dump",
    "هتب_سف_وتيل_سير_مفتاح": "http_sf.util.ser_key",
    "هتب_سف_وتيل_فروم_جسون": "http_sf.util.from_json",
    "هتب_سف_يرورس_ستروكتوريد_فيلد_خطأ": "http_sf.errors.StructuredFieldError",
    "هتب_سف_ينتيجير_بارس_رقم": "http_sf.integer.parse_number",
    "هتب_سف_ينتيجير_بارس_ينتيجير": "http_sf.integer.parse_integer",
    "هتب_سف_ينتيجير_سير_ينتيجير": "http_sf.integer.ser_integer",
    "هتب_سف_ينيرليست_بارس_عنصر_ور_ينير_قائمة": "http_sf.innerlist.parse_item_or_inner_list",
    "هتب_سف_ينيرليست_بارس_ينيرليست": "http_sf.innerlist.parse_innerlist",
    "هتب_سف_ينيرليست_سير_عنصر_ور_ينير_قائمة": "http_sf.innerlist.ser_item_or_inner_list",
    "هتب_سف_ينيرليست_سير_ينيرليست": "http_sf.innerlist.ser_innerlist",
}

HTTP_SF_CONSTS = {
    "هتب_سف_بار_عنصر_BYTE_ديليميت": "http_sf.bare_item.BYTE_DELIMIT",
    "هتب_سف_بار_عنصر_دكوت": "http_sf.bare_item.DQUOTE",
    "هتب_سف_باراميتيرس_سيميكولون": "http_sf.parameters.SEMICOLON",
    "هتب_سف_باراميتيرس_يكوالس": "http_sf.parameters.EQUALS",
    "هتب_سف_بولين_ONE": "http_sf.boolean.ONE",
    "هتب_سف_بولين_ZERO": "http_sf.boolean.ZERO",
    "هتب_سف_بيتيسيق_BYTE_ديليميت": "http_sf.byteseq.BYTE_DELIMIT",
    "هتب_سف_ديسبلي_نص_بيرسينت": "http_sf.display_string.PERCENT",
    "هتب_سف_ديسبلي_نص_دكوت": "http_sf.display_string.DQUOTE",
    "هتب_سف_ديسيمال_FRAC_ديجيتس": "http_sf.decimal.FRAC_DIGITS",
    "هتب_سف_ديسيمال_INT_ديجيتس": "http_sf.decimal.INT_DIGITS",
    "هتب_سف_ديسيمال_ROUND_HALF_EVEN": "http_sf.decimal.ROUND_HALF_EVEN",
    "هتب_سف_ديكتيوناري_COMMA": "http_sf.dictionary.COMMA",
    "هتب_سف_ديكتيوناري_يكوالس": "http_sf.dictionary.EQUALS",
    "هتب_سف_قائمة_COMMA": "http_sf.list.COMMA",
    "هتب_سف_نص_باكسلاش": "http_sf.string.BACKSLASH",
    "هتب_سف_نص_دكوت": "http_sf.string.DQUOTE",
    "هتب_سف_وتيل_SPACE": "http_sf.util.SPACE",
    "هتب_سف_وتيل_كومبات": "http_sf.util.COMPAT",
    "هتب_سف_ينتيجير_MAX_INT": "http_sf.integer.MAX_INT",
    "هتب_سف_ينتيجير_MINUS": "http_sf.integer.MINUS",
    "هتب_سف_ينتيجير_MIN_INT": "http_sf.integer.MIN_INT",
    "هتب_سف_ينتيجير_بيريود": "http_sf.integer.PERIOD",
    "هتب_سف_ينيرليست_PAREN_CLOSE": "http_sf.innerlist.PAREN_CLOSE",
    "هتب_سف_ينيرليست_PAREN_OPEN": "http_sf.innerlist.PAREN_OPEN",
}

IMPORT_MODULES = ['http_sf', 'http_sf.bare_item', 'http_sf.boolean', 'http_sf.byteseq', 'http_sf.compat', 'http_sf.date', 'http_sf.decimal', 'http_sf.dictionary', 'http_sf.display_string', 'http_sf.errors', 'http_sf.innerlist', 'http_sf.integer', 'http_sf.item', 'http_sf.list', 'http_sf.parameters', 'http_sf.state', 'http_sf.string', 'http_sf.token', 'http_sf.types', 'http_sf.util']
IMPORT_CHECK = r"(?<![\w.])(?:http_sf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTP_SF_HELP = [
    "# http_sf - مكتبة http_sf للغة APL",
]

_HTTP_SF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _http_sf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTP_SF_CONSTS:
        return HTTP_SF_CONSTS[word]
    if word in HTTP_SF_FUNCS:
        return HTTP_SF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTP_SF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTP_SF_TOKEN.sub(_http_sf_replace, text)
