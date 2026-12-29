Last updated: 2026-12-05

# مكتبة to_requirements_txt للغة APL

مكتبة requirements_txt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `requirements_txt`.

## التثبيت

```
عمار مكتبة تحميل to_requirements_txt
```

أو من داخل مشروعك:

```apl
استورد requirements_txt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `requirements_txt`، فلازم تكون متسطبة:

```
pip install to-requirements.txt
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 32، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ريكويريمينتس_تكست_كوماندس_إعداد_سيرفيك_ضبط_إعداد` | `requirements_txt.commands.config.service.set_config` | دالة |
| `ريكويريمينتس_تكست_كوماندس_شو_سيرفيك_شو_ريكويريمينتس_تكست` | `requirements_txt.commands.show.service.show_requirements_txt` | دالة |
| `ريكويريمينتس_تكست_كوماندس_ينستال_سيرفيك_ينستال` | `requirements_txt.commands.install.service.install` | دالة |
| `ريكويريمينتس_تكست_كوماندس_ينيت_سيرفيك_ينستال_فور_فينف` | `requirements_txt.commands.init.service.install_for_venv` | دالة |
| `ريكويريمينتس_تكست_كوماندس_ينيت_سيرفيك_ينيت_فيرتوال_ينف` | `requirements_txt.commands.init.service.init_virtual_env` | دالة |
| `ريكويريمينتس_تكست_وتيلس_إعداد_اقرأ_إعداد` | `requirements_txt.utils.config.read_config` | دالة |
| `ريكويريمينتس_تكست_وتيلس_إعداد_جلب_إعداد_قيمة` | `requirements_txt.utils.config.get_config_value` | دالة |
| `ريكويريمينتس_تكست_وتيلس_إعداد_جلب_الويد_أنواع` | `requirements_txt.utils.config.get_allowed_types` | دالة |
| `ريكويريمينتس_تكست_وتيلس_إعداد_ساف_إعداد` | `requirements_txt.utils.config.save_config` | دالة |
| `ريكويريمينتس_تكست_وتيلس_ابداتا_أدرج_اب_باثس` | `requirements_txt.utils.appdata.insert_app_paths` | دالة |
| `ريكويريمينتس_تكست_وتيلس_ابداتا_جلب_اب_باثس` | `requirements_txt.utils.appdata.get_app_paths` | دالة |
| `ريكويريمينتس_تكست_وتيلس_ابداتا_فاليدات_اب_بيانات` | `requirements_txt.utils.appdata.validate_app_data` | دالة |
| `ريكويريمينتس_تكست_وتيلس_ابداتا_فاليدات_اب_بيانات_مزخرف` | `requirements_txt.utils.appdata.validate_app_data_decorator` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_بارس_باكاجيس_ناميس` | `requirements_txt.utils.pip.parsers.parse_packages_names` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_بارس_ريكويريمينتس_تكست` | `requirements_txt.utils.pip.parsers.parse_requirements_txt` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاج_اسم` | `requirements_txt.utils.pip.parsers.get_package_name` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاج_فيرسيون` | `requirements_txt.utils.pip.parsers.get_package_version` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_بارسيرس_جلب_باكاجيس_معلومات` | `requirements_txt.utils.pip.parsers.get_packages_info` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_ريستريكتيونس_تشيك_جيت_فقط_ريستريكتيون` | `requirements_txt.utils.pip.restrictions.check_git_only_restriction` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_ريستريكتيونس_جلب_ريكويريمينتس_تكست_مسار` | `requirements_txt.utils.pip.restrictions.get_requirements_txt_path` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_أضف_ينستاليد_باكاجيس_إلى_ريكويريمينتس_تكست` | `requirements_txt.utils.pip.service.add_installed_packages_to_requirements_txt` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_احذف_ونينستاليد_باكاجيس_فروم_ريكويريمينتس_تكست` | `requirements_txt.utils.pip.service.remove_uninstalled_packages_from_requirements_txt` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_كلوستير_باكاج_ناميس` | `requirements_txt.utils.pip.service.cluster_package_names` | دالة |
| `ريكويريمينتس_تكست_وتيلس_بيب_سيرفيك_هل_باكاج_فولدير` | `requirements_txt.utils.pip.service.is_package_folder` | دالة |
| `ريكويريمينتس_تكست_وتيلس_تسجيل_شو_كل_دون_ميساج` | `requirements_txt.utils.logging.show_all_done_message` | دالة |
| `ريكويريمينتس_تكست_وتيلس_تسجيل_ضبط_فيربوس` | `requirements_txt.utils.logging.set_verbose` | دالة |
| `ريكويريمينتس_تكست_وتيلس_تشيك_هل_بيب_اسم` | `requirements_txt.utils.check.is_pip_name` | دالة |
| `ريكويريمينتس_تكست_وتيلس_كروسبلاتفورم_جلب_ديستيناتيون_كوماند` | `requirements_txt.utils.crossplatform.get_destination_command` | دالة |
| `ريكويريمينتس_تكست_وتيلس_مسار_جد_فيرتوالينف` | `requirements_txt.utils.path.find_virtualenv` | دالة |
| `ريكويريمينتس_تكست_وتيلس_مسار_جلب_بيب_مسار` | `requirements_txt.utils.path.get_pip_path` | دالة |
| `ريكويريمينتس_تكست_وتيلس_مسار_جلب_بيثون_مسار` | `requirements_txt.utils.path.get_python_path` | دالة |
| `ريكويريمينتس_تكست_وتيلس_وفيريد_وفيريد_بيب` | `requirements_txt.utils.override.override_pip` | دالة |
| `ريكويريمينتس_تكست_ستاتيك_جديد_بيب_PIP_RT_فيرسيون` | `requirements_txt.static.new_pip.PIP_RT_VERSION` | ثابت |
| `ريكويريمينتس_تكست_وتيلس_تسجيل_ALL_DONE` | `requirements_txt.utils.logging.ALL_DONE` | ثابت |
| `ريكويريمينتس_تكست_وتيلس_كونستس_ALL_DONE` | `requirements_txt.utils.consts.ALL_DONE` | ثابت |
