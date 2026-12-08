# مكتبة aldertech_asg للغة APL

مكتبة asg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asg`.

## التثبيت

```
عمار مكتبة تحميل aldertech_asg
```

أو من داخل مشروعك:

```apl
استورد asg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asg`، فلازم تكون متسطبة:

```
pip install aldertech-asg
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسج_إعداد_جلب` | `asg.config.get` | دالة |
| `اسج_إعداد_حمّل_إعداد` | `asg.config.load_config` | دالة |
| `اسج_إعداد_ينيت` | `asg.config.init` | دالة |
| `اسج_بول_فاليداتور_بول_فاليداتيون_خطأ` | `asg.pool_validator.PoolValidationError` | دالة |
| `اسج_بول_فاليداتور_جلب_بول_ماونت` | `asg.pool_validator.get_pool_mount` | دالة |
| `اسج_بول_فاليداتور_ريكوير_بول` | `asg.pool_validator.require_pool` | دالة |
| `اسج_بول_فاليداتور_فاليدات_بول` | `asg.pool_validator.validate_pool` | دالة |
| `اسج_سكروب_كونترولير_جلب_حمّل_متوسط` | `asg.scrub_controller.get_load_average` | دالة |
| `اسج_سكروب_كونترولير_جلب_يو_وتيليساتيون` | `asg.scrub_controller.get_io_utilisation` | دالة |
| `اسج_سكروب_كونترولير_شغّل_سكروب` | `asg.scrub_controller.run_scrub` | دالة |
| `اسج_سكروب_كونترولير_هل_سيستيم_بوسي` | `asg.scrub_controller.is_system_busy` | دالة |
| `اسج_سنابشوت_بريدج_إنشاء_سنابشوت` | `asg.snapshot_bridge.create_snapshot` | دالة |
| `اسج_سنابشوت_بريدج_شغّل_سنابشوت_دورة` | `asg.snapshot_bridge.run_snapshot_cycle` | دالة |
| `اسج_سنابشوت_بريدج_قائمة_سنابشوتس` | `asg.snapshot_bridge.list_snapshots` | دالة |
| `اسج_سنابشوت_بريدج_كلينوب_سنابشوتس` | `asg.snapshot_bridge.cleanup_snapshots` | دالة |
| `اسج_كاباسيتي_ينجين_بارس_وساج` | `asg.capacity_engine.parse_usage` | دالة |
| `اسج_كاباسيتي_ينجين_بريديكت_أيام_إلى_فول` | `asg.capacity_engine.predict_days_to_full` | دالة |
| `اسج_كاباسيتي_ينجين_تشيك_ميتاداتا_كونسينتراتيون` | `asg.capacity_engine.check_metadata_concentration` | دالة |
| `اسج_كاباسيتي_ينجين_ريكورد_سنابشوت` | `asg.capacity_engine.record_snapshot` | دالة |
| `اسج_كاباسيتي_ينجين_شغّل_كاباسيتي_ريبورت` | `asg.capacity_engine.run_capacity_report` | دالة |
| `اسج_كاباسيتي_ينجين_كالكولات_ريل_فري_سباك` | `asg.capacity_engine.calculate_real_free_space` | دالة |
| `اسج_كلي_كمد_تشيك` | `asg.cli.cmd_check` | دالة |
| `اسج_كلي_كمد_ستاتوس` | `asg.cli.cmd_status` | دالة |
| `اسج_كلي_كمد_سكروب` | `asg.cli.cmd_scrub` | دالة |
| `اسج_كلي_كمد_سنابشوت` | `asg.cli.cmd_snapshot` | دالة |
| `اسج_كلي_كمد_كاباسيتي` | `asg.cli.cmd_capacity` | دالة |
| `اسج_كلي_كمد_كلينوب` | `asg.cli.cmd_cleanup` | دالة |
| `اسج_كلي_مين` | `asg.cli.main` | دالة |
| `اسج_نوتيفير_سيند` | `asg.notifier.send` | دالة |
| `اسج_ينتيجريتي_مونيتور_برينت_ستاتوس` | `asg.integrity_monitor.print_status` | دالة |
| `اسج_ينتيجريتي_مونيتور_تشيك_ينتيجريتي` | `asg.integrity_monitor.check_integrity` | دالة |
