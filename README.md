Last updated: 2026-12-08

# مكتبة pytest_run_parallel للغة APL

مكتبة pytest_run_parallel للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pytest_run_parallel`.

## التثبيت

```
عمار مكتبة تحميل pytest_run_parallel
```

أو من داخل مشروعك:

```apl
استورد pytest_run_parallel
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pytest_run_parallel`، فلازم تكون متسطبة:

```
pip install pytest-run-parallel
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 30، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيتيست_شغّل_باراليل_بلوجين_بيتيست_ادوبتيون` | `pytest_run_parallel.plugin.pytest_addoption` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_بيتيست_كونفيجور` | `pytest_run_parallel.plugin.pytest_configure` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_ثريد_فهرس` | `pytest_run_parallel.plugin.thread_index` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_ثريد_كومب` | `pytest_run_parallel.plugin.thread_comp` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين` | `pytest_run_parallel.plugin.RunParallelPlugin` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_تيرمينال_سوماري` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_terminal_summary` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_رونتيستلوب` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_runtestloop` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_ريبورت_تيستستاتوس` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_report_teststatus` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_ريبورت_كوليكتيونفينيش` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_report_collectionfinish` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_كوليكتيون_فينيش` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_collection_finish` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_بيتيست_وارنينج_ريكورديد` | `pytest_run_parallel.plugin.RunParallelPlugin.pytest_warning_recorded` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_شغّل_باراليل_بلوجين_سكيبيد_ور_نوت_باراليل` | `pytest_run_parallel.plugin.RunParallelPlugin.skipped_or_not_parallel` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_نوم_باراليل_ثريدس` | `pytest_run_parallel.plugin.num_parallel_threads` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_نوم_يتيراتيونس` | `pytest_run_parallel.plugin.num_iterations` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_وراب_فونكتيون_باراليل` | `pytest_run_parallel.plugin.wrap_function_parallel` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_يتيراتيون_فهرس` | `pytest_run_parallel.plugin.iteration_index` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_كومباراتور_ثريد_كومباراتور` | `pytest_run_parallel.thread_comparator.ThreadComparator` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور` | `pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت` | `pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت_استدعاء` | `pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit_Call` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_ثريد_ونساف_نود_فيسيتور_فيسيت_اسيجن` | `pytest_run_parallel.thread_unsafe_detection.ThreadUnsafeNodeVisitor.visit_Assign` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كونستروكت_أساس_بلوكليست` | `pytest_run_parallel.thread_unsafe_detection.construct_base_blocklist` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كونستروكت_ثريد_ونساف_فيكستوريس` | `pytest_run_parallel.thread_unsafe_detection.construct_thread_unsafe_fixtures` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_هل_هيبوثيسيس_تيست` | `pytest_run_parallel.thread_unsafe_detection.is_hypothesis_test` | دالة |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_يدينتيفي_ثريد_ونساف_نوديس` | `pytest_run_parallel.thread_unsafe_detection.identify_thread_unsafe_nodes` | دالة |
| `بيتيست_شغّل_باراليل_كبو_ديتيكتيون_جلب_لوجيكال_كبوس` | `pytest_run_parallel.cpu_detection.get_logical_cpus` | دالة |
| `بيتيست_شغّل_باراليل_وتيلس_اوتو_ور_صحيح` | `pytest_run_parallel.utils.auto_or_int` | دالة |
| `بيتيست_شغّل_باراليل_وتيلس_جلب_كونفيجوريد_نوم_وركيرس` | `pytest_run_parallel.utils.get_configured_num_workers` | دالة |
| `بيتيست_شغّل_باراليل_وتيلس_جلب_نوم_وركيرس` | `pytest_run_parallel.utils.get_num_workers` | دالة |
| `بيتيست_شغّل_باراليل_وتيلس_جلب_نوم_يتيراتيونس` | `pytest_run_parallel.utils.get_num_iterations` | دالة |
| `بيتيست_شغّل_باراليل_بلوجين_GIL_ينابليد_ERROR_TEXT` | `pytest_run_parallel.plugin.GIL_ENABLED_ERROR_TEXT` | ثابت |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_كتيبيس_IS_ثريدساف` | `pytest_run_parallel.thread_unsafe_detection.CTYPES_IS_THREADSAFE` | ثابت |
| `بيتيست_شغّل_باراليل_ثريد_ونساف_ديتيكتيون_وارنينجس_IS_ثريدساف` | `pytest_run_parallel.thread_unsafe_detection.WARNINGS_IS_THREADSAFE` | ثابت |
