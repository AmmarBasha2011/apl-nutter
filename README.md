# مكتبة nutter للغة APL

مكتبة cli للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cli`.

## التثبيت

```
عمار مكتبة تحميل nutter
```

أو من داخل مشروعك:

```apl
استورد cli
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cli`، فلازم تكون متسطبة:

```
pip install nutter
```

## الكلمات اللي بتضيفها

**26 عنصراً عربياً** (الدوال: 22، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كلي_ريبورتسمان_جلب_ريبورت_وريتير_ماناجير` | `cli.reportsman.get_report_writer_manager` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتير_ماناجير` | `cli.reportsman.ReportWriterManager` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_أضف_نتيجة` | `cli.reportsman.ReportWriterManager.add_result` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_اكتب` | `cli.reportsman.ReportWriterManager.write` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_بروفيديرس_ناميس` | `cli.reportsman.ReportWriterManager.providers_names` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتير_ماناجير_يملك_بروفيديرس` | `cli.reportsman.ReportWriterManager.has_providers` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتيرس` | `cli.reportsman.ReportWriters` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتيرس_أنواع` | `cli.reportsman.ReportWritersTypes` | دالة |
| `كلي_ريسولتسفاليداتور_تيست_كاس_فيلور_استثناء` | `cli.resultsvalidator.TestCaseFailureException` | دالة |
| `كلي_ريسولتسفاليداتور_جوب_يكسيكوتيون_فيلور_استثناء` | `cli.resultsvalidator.JobExecutionFailureException` | دالة |
| `كلي_ريسولتسفاليداتور_نوتيبوك_يكسيكوتيون_فيلور_استثناء` | `cli.resultsvalidator.NotebookExecutionFailureException` | دالة |
| `كلي_ريسولتسفاليداتور_يكسيكوتيون_ريسولتس_فاليداتور` | `cli.resultsvalidator.ExecutionResultsValidator` | دالة |
| `كلي_ريسولتسفاليداتور_يكسيكوتيون_ريسولتس_فاليداتور_فاليدات` | `cli.resultsvalidator.ExecutionResultsValidator.validate` | دالة |
| `كلي_ريسولتسفاليداتور_ينفاليد_نوتيبوك_اوتبوت_استثناء` | `cli.resultsvalidator.InvalidNotebookOutputException` | دالة |
| `كلي_نوتيركلي_جلب_كلي_فيرسيون` | `cli.nuttercli.get_cli_version` | دالة |
| `كلي_نوتيركلي_جلب_كلي_هيدير` | `cli.nuttercli.get_cli_header` | دالة |
| `كلي_نوتيركلي_مين` | `cli.nuttercli.main` | دالة |
| `كلي_نوتيركلي_نوتير_CLI` | `cli.nuttercli.NutterCLI` | دالة |
| `كلي_نوتيركلي_نوتير_CLI_شغّل` | `cli.nuttercli.NutterCLI.run` | دالة |
| `كلي_نوتيركلي_نوتير_CLI_قائمة` | `cli.nuttercli.NutterCLI.list` | دالة |
| `كلي_يفينثاندليرس_كونسول_يفينت_هاندلير` | `cli.eventhandlers.ConsoleEventHandler` | دالة |
| `كلي_يفينثاندليرس_كونسول_يفينت_هاندلير_هاندل` | `cli.eventhandlers.ConsoleEventHandler.handle` | دالة |
| `كلي_ريبورتسمان_ريبورت_وريتيرس_JUNIT` | `cli.reportsman.ReportWriters.JUNIT` | ثابت |
| `كلي_ريبورتسمان_ريبورت_وريتيرس_TAGS` | `cli.reportsman.ReportWriters.TAGS` | ثابت |
| `كلي_نوتيركلي_BUILD_رقم_ENV_VAR` | `cli.nuttercli.BUILD_NUMBER_ENV_VAR` | ثابت |
| `كلي_نوتيركلي_افتراضي_POLL_WAIT_TIME` | `cli.nuttercli.DEFAULT_POLL_WAIT_TIME` | ثابت |
