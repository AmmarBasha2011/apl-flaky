# مكتبة flaky للغة APL

مكتبة flaky للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flaky`.

## التثبيت

```
عمار مكتبة تحميل flaky
```

أو من داخل مشروعك:

```apl
استورد flaky
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flaky`، فلازم تكون متسطبة:

```
pip install flaky
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 21، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فلاكي_ديفاولتس_افتراضي_فلاكي_اتريبوتيس` | `flaky.defaults.default_flaky_attributes` | دالة |
| `فلاكي_ديفاولتس_صفّي_غلاف` | `flaky.defaults.FilterWrapper` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين` | `flaky.flaky_pytest_plugin.FlakyPlugin` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_أضف_سوكسيس` | `flaky.flaky_pytest_plugin.FlakyPlugin.add_success` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_أضف_فيلور` | `flaky.flaky_pytest_plugin.FlakyPlugin.add_failure` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_استدعاء_اند_ريبورت` | `flaky.flaky_pytest_plugin.FlakyPlugin.call_and_report` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_ادوبتيون` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_addoption` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_تيرمينال_سوماري` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_terminal_summary` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_رونتيست_بروتوكول` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_runtest_protocol` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_رونتيست_سيتوب` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_runtest_setup` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_سيسيونفينيش` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_sessionfinish` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_بلوجين_بيتيست_كونفيجور` | `flaky.flaky_pytest_plugin.FlakyPlugin.pytest_configure` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_كسديست` | `flaky.flaky_pytest_plugin.FlakyXdist` | دالة |
| `فلاكي_فلاكي_بيتيست_بلوجين_فلاكي_كسديست_بيتيست_تيستنوديدون` | `flaky.flaky_pytest_plugin.FlakyXdist.pytest_testnodedown` | دالة |
| `فلاكي_فلاكي_مزخرف_فلاكي` | `flaky.flaky_decorator.flaky` | دالة |
| `فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO` | `flaky.multiprocess_string_io.MultiprocessingStringIO` | دالة |
| `فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_اكتب` | `flaky.multiprocess_string_io.MultiprocessingStringIO.write` | دالة |
| `فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_جيتفالوي` | `flaky.multiprocess_string_io.MultiprocessingStringIO.getvalue` | دالة |
| `فلاكي_مولتيبروسيس_نص_يو_مولتيبروسيسينج_نص_IO_وريتيلينيس` | `flaky.multiprocess_string_io.MultiprocessingStringIO.writelines` | دالة |
| `فلاكي_ناميس_فلاكي_ناميس` | `flaky.names.FlakyNames` | دالة |
| `فلاكي_ناميس_فلاكي_ناميس_عناصر` | `flaky.names.FlakyNames.items` | دالة |
| `فلاكي_ناميس_فلاكي_ناميس_MAX_RUNS` | `flaky.names.FlakyNames.MAX_RUNS` | ثابت |
| `فلاكي_ناميس_فلاكي_ناميس_MIN_باسيس` | `flaky.names.FlakyNames.MIN_PASSES` | ثابت |
| `فلاكي_ناميس_فلاكي_ناميس_RERUN_صفّي` | `flaky.names.FlakyNames.RERUN_FILTER` | ثابت |
| `فلاكي_ناميس_فلاكي_ناميس_كورينت_RUNS` | `flaky.names.FlakyNames.CURRENT_RUNS` | ثابت |
| `فلاكي_ناميس_فلاكي_ناميس_كورينت_باسيس` | `flaky.names.FlakyNames.CURRENT_PASSES` | ثابت |
| `فلاكي_ناميس_فلاكي_ناميس_كورينت_يرورس` | `flaky.names.FlakyNames.CURRENT_ERRORS` | ثابت |
