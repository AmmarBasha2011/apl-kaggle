Last updated: 2026-12-04

# مكتبة kaggle للغة APL

مكتبة kaggle للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kaggle`.

## التثبيت

```
عمار مكتبة تحميل kaggle
```

أو من داخل مشروعك:

```apl
استورد kaggle
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kaggle`، فلازم تكون متسطبة:

```
pip install kaggle
```

## الكلمات اللي بتضيفها

**52 عنصراً عربياً** (الدوال: 47، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاجل_كلي_بارس_إعداد` | `kaggle.cli.parse_config` | دالة |
| `كاجل_كلي_بارس_اوث` | `kaggle.cli.parse_auth` | دالة |
| `كاجل_كلي_بارس_بينتشمارك_تاسكس` | `kaggle.cli.parse_benchmark_tasks` | دالة |
| `كاجل_كلي_بارس_بينتشماركس` | `kaggle.cli.parse_benchmarks` | دالة |
| `كاجل_كلي_بارس_بينتشماركس_اوث` | `kaggle.cli.parse_benchmarks_auth` | دالة |
| `كاجل_كلي_بارس_بينتشماركس_كوتا` | `kaggle.cli.parse_benchmarks_quota` | دالة |
| `كاجل_كلي_بارس_بينتشماركس_ليديربورد` | `kaggle.cli.parse_benchmarks_leaderboard` | دالة |
| `كاجل_كلي_بارس_بينتشماركس_ينيت` | `kaggle.cli.parse_benchmarks_init` | دالة |
| `كاجل_كلي_بارس_داتاسيتس` | `kaggle.cli.parse_datasets` | دالة |
| `كاجل_كلي_بارس_سيرتش` | `kaggle.cli.parse_search` | دالة |
| `كاجل_كلي_بارس_فورومس` | `kaggle.cli.parse_forums` | دالة |
| `كاجل_كلي_بارس_فيليس` | `kaggle.cli.parse_files` | دالة |
| `كاجل_كلي_بارس_كوتا` | `kaggle.cli.parse_quota` | دالة |
| `كاجل_كلي_بارس_كومبيتيتيونس` | `kaggle.cli.parse_competitions` | دالة |
| `كاجل_كلي_بارس_كيرنيلس` | `kaggle.cli.parse_kernels` | دالة |
| `كاجل_كلي_بارس_موديل_ينستانسيس` | `kaggle.cli.parse_model_instances` | دالة |
| `كاجل_كلي_بارس_موديل_ينستانك_فيرسيونس` | `kaggle.cli.parse_model_instance_versions` | دالة |
| `كاجل_كلي_بارس_موديلس` | `kaggle.cli.parse_models` | دالة |
| `كاجل_كلي_مين` | `kaggle.cli.main` | دالة |
| `كاجل_كلي_هيلب` | `kaggle.cli.Help` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_بارس` | `kaggle.models.kaggle_models_extended.parse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_تاج` | `kaggle.models.kaggle_models_extended.Tag` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت` | `kaggle.models.kaggle_models_extended.Dataset` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_جديد_ريسبونس` | `kaggle.models.kaggle_models_extended.DatasetNewResponse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_جديد_فيرسيون_ريسبونس` | `kaggle.models.kaggle_models_extended.DatasetNewVersionResponse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_داتاسيت_فيرسيون` | `kaggle.models.kaggle_models_extended.DatasetVersion` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة` | `kaggle.models.kaggle_models_extended.ResumableUploadResult` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_فيليد` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.Failed` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_كومبليت` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.Complete` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_منتهي` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.Expired` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_ينكومبليت` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.Incomplete` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_سوبميت_نتيجة` | `kaggle.models.kaggle_models_extended.SubmitResult` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_سوبميسيون` | `kaggle.models.kaggle_models_extended.Submission` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_قائمة_فيليس_نتيجة` | `kaggle.models.kaggle_models_extended.ListFilesResult` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_كومبيتيتيون` | `kaggle.models.kaggle_models_extended.Competition` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_كيرنيل` | `kaggle.models.kaggle_models_extended.Kernel` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_كيرنيل_بوش_ريسبونس` | `kaggle.models.kaggle_models_extended.KernelPushResponse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ليديربورد_ينتري` | `kaggle.models.kaggle_models_extended.LeaderboardEntry` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ملف` | `kaggle.models.kaggle_models_extended.File` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ملف_جلب_حجم` | `kaggle.models.kaggle_models_extended.File.get_size` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل` | `kaggle.models.kaggle_models_extended.Model` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل_احذف_ريسبونس` | `kaggle.models.kaggle_models_extended.ModelDeleteResponse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_موديل_جديد_ريسبونس` | `kaggle.models.kaggle_models_extended.ModelNewResponse` | دالة |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ميتاداتا` | `kaggle.models.kaggle_models_extended.Metadata` | دالة |
| `كاجل_موديلس_وبلود_ملف_وبلود_ملف` | `kaggle.models.upload_file.UploadFile` | دالة |
| `كاجل_موديلس_وبلود_ملف_وبلود_ملف_إلى_قاموس` | `kaggle.models.upload_file.UploadFile.to_dict` | دالة |
| `كاجل_موديلس_وبلود_ملف_وبلود_ملف_إلى_نص` | `kaggle.models.upload_file.UploadFile.to_str` | دالة |
| `كاجل_كلي_ISSUE_تراكير_URL` | `kaggle.cli.ISSUE_TRACKER_URL` | ثابت |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_فيليد_2` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.FAILED` | ثابت |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_كومبليت_2` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.COMPLETE` | ثابت |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_منتهي_2` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.EXPIRED` | ثابت |
| `كاجل_موديلس_كاجل_موديلس_يكستينديد_ريسومابل_وبلود_نتيجة_ينكومبليت_2` | `kaggle.models.kaggle_models_extended.ResumableUploadResult.INCOMPLETE` | ثابت |
