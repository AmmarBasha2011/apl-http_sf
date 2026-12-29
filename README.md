Last updated: 2026-12-05

# مكتبة http_sf للغة APL

مكتبة http_sf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `http_sf`.

## التثبيت

```
عمار مكتبة تحميل http_sf
```

أو من داخل مشروعك:

```apl
استورد http_sf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `http_sf`، فلازم تكون متسطبة:

```
pip install http-sf
```

## الكلمات اللي بتضيفها

**88 عنصراً عربياً** (الدوال: 63، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتب_سف_أنواع_توكين` | `http_sf.types.Token` | دالة |
| `هتب_سف_أنواع_ديسبلي_نص` | `http_sf.types.DisplayString` | دالة |
| `هتب_سف_بار_عنصر_بارس_بار_عنصر` | `http_sf.bare_item.parse_bare_item` | دالة |
| `هتب_سف_بار_عنصر_سير_بار_عنصر` | `http_sf.bare_item.ser_bare_item` | دالة |
| `هتب_سف_باراميتيرس_بارس_بارامس` | `http_sf.parameters.parse_params` | دالة |
| `هتب_سف_باراميتيرس_سير_بارامس` | `http_sf.parameters.ser_params` | دالة |
| `هتب_سف_بارس` | `http_sf.parse` | دالة |
| `هتب_سف_بولين_بارس_بولين` | `http_sf.boolean.parse_boolean` | دالة |
| `هتب_سف_بولين_سير_بولين` | `http_sf.boolean.ser_boolean` | دالة |
| `هتب_سف_بيتيسيق_بارس_بيتيسيق` | `http_sf.byteseq.parse_byteseq` | دالة |
| `هتب_سف_بيتيسيق_سير_بيتيسيق` | `http_sf.byteseq.ser_byteseq` | دالة |
| `هتب_سف_تاريخ_بارس_تاريخ` | `http_sf.date.parse_date` | دالة |
| `هتب_سف_تاريخ_سير_تاريخ` | `http_sf.date.ser_date` | دالة |
| `هتب_سف_توكين_بارس_توكين` | `http_sf.token.parse_token` | دالة |
| `هتب_سف_توكين_سير_توكين` | `http_sf.token.ser_token` | دالة |
| `هتب_سف_حالة_بارسير_حالة` | `http_sf.state.ParserState` | دالة |
| `هتب_سف_حالة_بارسير_حالة_فيل` | `http_sf.state.ParserState.fail` | دالة |
| `هتب_سف_ديسبلي_نص_بارس_ديسبلي_نص` | `http_sf.display_string.parse_display_string` | دالة |
| `هتب_سف_ديسبلي_نص_سير_ديسبلي_نص` | `http_sf.display_string.ser_display_string` | دالة |
| `هتب_سف_ديسيمال_سير_ديسيمال` | `http_sf.decimal.ser_decimal` | دالة |
| `هتب_سف_ديكتيوناري_بارس_ديكتيوناري` | `http_sf.dictionary.parse_dictionary` | دالة |
| `هتب_سف_ديكتيوناري_سير_ديكتيوناري` | `http_sf.dictionary.ser_dictionary` | دالة |
| `هتب_سف_سير` | `http_sf.ser` | دالة |
| `هتب_سف_عنصر_بارس_عنصر` | `http_sf.item.parse_item` | دالة |
| `هتب_سف_عنصر_سير_عنصر` | `http_sf.item.ser_item` | دالة |
| `هتب_سف_قائمة_بارس_قائمة` | `http_sf.list.parse_list` | دالة |
| `هتب_سف_قائمة_سير_قائمة` | `http_sf.list.ser_list` | دالة |
| `هتب_سف_كومبات_باراميتيرس` | `http_sf.compat.Parameters` | دالة |
| `هتب_سف_كومبات_ديكتيوناري` | `http_sf.compat.Dictionary` | دالة |
| `هتب_سف_كومبات_ديكتيوناري_بارس` | `http_sf.compat.Dictionary.parse` | دالة |
| `هتب_سف_كومبات_عنصر` | `http_sf.compat.Item` | دالة |
| `هتب_سف_كومبات_عنصر_بارس` | `http_sf.compat.Item.parse` | دالة |
| `هتب_سف_كومبات_قائمة` | `http_sf.compat.List` | دالة |
| `هتب_سف_كومبات_قائمة_أدرج` | `http_sf.compat.List.insert` | دالة |
| `هتب_سف_كومبات_قائمة_ألحق` | `http_sf.compat.List.append` | دالة |
| `هتب_سف_كومبات_قائمة_بارس` | `http_sf.compat.List.parse` | دالة |
| `هتب_سف_كومبات_قائمة_مدّد` | `http_sf.compat.List.extend` | دالة |
| `هتب_سف_كومبات_ينير_قائمة` | `http_sf.compat.InnerList` | دالة |
| `هتب_سف_كومبات_ينير_قائمة_أدرج` | `http_sf.compat.InnerList.insert` | دالة |
| `هتب_سف_كومبات_ينير_قائمة_ألحق` | `http_sf.compat.InnerList.append` | دالة |
| `هتب_سف_كومبات_ينير_قائمة_انسخ` | `http_sf.compat.InnerList.copy` | دالة |
| `هتب_سف_كومبات_ينير_قائمة_مدّد` | `http_sf.compat.InnerList.extend` | دالة |
| `هتب_سف_نص_بارس_نص` | `http_sf.string.parse_string` | دالة |
| `هتب_سف_نص_سير_نص` | `http_sf.string.ser_string` | دالة |
| `هتب_سف_وتيل_إلى_جسون` | `http_sf.util.to_json` | دالة |
| `هتب_سف_وتيل_ادجوست` | `http_sf.util.adjust` | دالة |
| `هتب_سف_وتيل_ادجوست_فيلد_جسون` | `http_sf.util.adjust_field_json` | دالة |
| `هتب_سف_وتيل_بارس_مفتاح` | `http_sf.util.parse_key` | دالة |
| `هتب_سف_وتيل_تاريخ_ووقت_فروم_تيميستامب` | `http_sf.util.datetime_from_timestamp` | دالة |
| `هتب_سف_وتيل_تجاهل_هتب_وس` | `http_sf.util.discard_http_ows` | دالة |
| `هتب_سف_وتيل_تجاهل_وس` | `http_sf.util.discard_ows` | دالة |
| `هتب_سف_وتيل_جسون_حمّل` | `http_sf.util.json_load` | دالة |
| `هتب_سف_وتيل_جسون_فرّغ` | `http_sf.util.json_dump` | دالة |
| `هتب_سف_وتيل_سير_مفتاح` | `http_sf.util.ser_key` | دالة |
| `هتب_سف_وتيل_فروم_جسون` | `http_sf.util.from_json` | دالة |
| `هتب_سف_يرورس_ستروكتوريد_فيلد_خطأ` | `http_sf.errors.StructuredFieldError` | دالة |
| `هتب_سف_ينتيجير_بارس_رقم` | `http_sf.integer.parse_number` | دالة |
| `هتب_سف_ينتيجير_بارس_ينتيجير` | `http_sf.integer.parse_integer` | دالة |
| `هتب_سف_ينتيجير_سير_ينتيجير` | `http_sf.integer.ser_integer` | دالة |
| `هتب_سف_ينيرليست_بارس_عنصر_ور_ينير_قائمة` | `http_sf.innerlist.parse_item_or_inner_list` | دالة |
| `هتب_سف_ينيرليست_بارس_ينيرليست` | `http_sf.innerlist.parse_innerlist` | دالة |
| `هتب_سف_ينيرليست_سير_عنصر_ور_ينير_قائمة` | `http_sf.innerlist.ser_item_or_inner_list` | دالة |
| `هتب_سف_ينيرليست_سير_ينيرليست` | `http_sf.innerlist.ser_innerlist` | دالة |
| `هتب_سف_بار_عنصر_BYTE_ديليميت` | `http_sf.bare_item.BYTE_DELIMIT` | ثابت |
| `هتب_سف_بار_عنصر_دكوت` | `http_sf.bare_item.DQUOTE` | ثابت |
| `هتب_سف_باراميتيرس_سيميكولون` | `http_sf.parameters.SEMICOLON` | ثابت |
| `هتب_سف_باراميتيرس_يكوالس` | `http_sf.parameters.EQUALS` | ثابت |
| `هتب_سف_بولين_ONE` | `http_sf.boolean.ONE` | ثابت |
| `هتب_سف_بولين_ZERO` | `http_sf.boolean.ZERO` | ثابت |
| `هتب_سف_بيتيسيق_BYTE_ديليميت` | `http_sf.byteseq.BYTE_DELIMIT` | ثابت |
| `هتب_سف_ديسبلي_نص_بيرسينت` | `http_sf.display_string.PERCENT` | ثابت |
| `هتب_سف_ديسبلي_نص_دكوت` | `http_sf.display_string.DQUOTE` | ثابت |
| `هتب_سف_ديسيمال_FRAC_ديجيتس` | `http_sf.decimal.FRAC_DIGITS` | ثابت |
| `هتب_سف_ديسيمال_INT_ديجيتس` | `http_sf.decimal.INT_DIGITS` | ثابت |
| `هتب_سف_ديسيمال_ROUND_HALF_EVEN` | `http_sf.decimal.ROUND_HALF_EVEN` | ثابت |
| `هتب_سف_ديكتيوناري_COMMA` | `http_sf.dictionary.COMMA` | ثابت |
| `هتب_سف_ديكتيوناري_يكوالس` | `http_sf.dictionary.EQUALS` | ثابت |
| `هتب_سف_قائمة_COMMA` | `http_sf.list.COMMA` | ثابت |
| `هتب_سف_نص_باكسلاش` | `http_sf.string.BACKSLASH` | ثابت |
| `هتب_سف_نص_دكوت` | `http_sf.string.DQUOTE` | ثابت |
| `هتب_سف_وتيل_SPACE` | `http_sf.util.SPACE` | ثابت |
| `هتب_سف_وتيل_كومبات` | `http_sf.util.COMPAT` | ثابت |
| `هتب_سف_ينتيجير_MAX_INT` | `http_sf.integer.MAX_INT` | ثابت |
| `هتب_سف_ينتيجير_MINUS` | `http_sf.integer.MINUS` | ثابت |
| `هتب_سف_ينتيجير_MIN_INT` | `http_sf.integer.MIN_INT` | ثابت |
| `هتب_سف_ينتيجير_بيريود` | `http_sf.integer.PERIOD` | ثابت |
| `هتب_سف_ينيرليست_PAREN_CLOSE` | `http_sf.innerlist.PAREN_CLOSE` | ثابت |
| `هتب_سف_ينيرليست_PAREN_OPEN` | `http_sf.innerlist.PAREN_OPEN` | ثابت |
