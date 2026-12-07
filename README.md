# مكتبة dstack للغة APL

مكتبة dstack للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dstack`.

## التثبيت

```
عمار مكتبة تحميل dstack
```

أو من داخل مشروعك:

```apl
استورد dstack
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dstack`، فلازم تكون متسطبة:

```
pip install dstack
```

## الكلمات اللي بتضيفها

**7 عنصراً عربياً** (الدوال: 6، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دستاك_ابي_سيرفير_API_كلينت` | `dstack.api.server.APIClient` | دالة |
| `دستاك_ابي_سيرفير_API_كلينت_أغلق` | `dstack.api.server.APIClient.close` | دالة |
| `دستاك_ابي_سيرفير_API_كلينت_جلب_توكين_هاش` | `dstack.api.server.APIClient.get_token_hash` | دالة |
| `دستاك_ابي_سيرفير_وتيلس_بول_شغّل` | `dstack.api.server.utils.poll_run` | دالة |
| `دستاك_ابي_وتيلس_حمّل_بروفيل` | `dstack.api.utils.load_profile` | دالة |
| `دستاك_ابي_وتيلس_حمّل_كونفيجوراتيون` | `dstack.api.utils.load_configuration` | دالة |
| `دستاك_بلوجينس_بويلتين_ريست_بلوجين_بلوجين_سيرفيك_URI_ENV_VAR_NAME` | `dstack.plugins.builtin.rest_plugin.PLUGIN_SERVICE_URI_ENV_VAR_NAME` | ثابت |
