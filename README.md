Last updated: 2026-12-12

# مكتبة pydantic_settings للغة APL

مكتبة pydantic_settings للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pydantic_settings`.

## التثبيت

```
عمار مكتبة تحميل pydantic_settings
```

أو من داخل مشروعك:

```apl
استورد pydantic_settings
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pydantic_settings`، فلازم تكون متسطبة:

```
pip install pydantic-settings
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 61، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيدانتيك_سيتينجس_ساورسيس_أساس_إعداد_ملف_ساورك_ميكسين` | `pydantic_settings.sources.base.ConfigFileSourceMixin` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_افتراضي_سيتينجس_ساورك` | `pydantic_settings.sources.base.DefaultSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_افتراضي_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.base.DefaultSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك` | `pydantic_settings.sources.base.PydanticBaseSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_بريبار_فيلد_قيمة` | `pydantic_settings.sources.base.PydanticBaseSettingsSource.prepare_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.base.PydanticBaseSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_ديكود_كومبليكس_قيمة` | `pydantic_settings.sources.base.PydanticBaseSettingsSource.decode_complex_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_فيلد_هل_كومبليكس` | `pydantic_settings.sources.base.PydanticBaseSettingsSource.field_is_complex` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_ينف_سيتينجس_ساورك` | `pydantic_settings.sources.base.PydanticBaseEnvSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_جلب_سوبكوماند` | `pydantic_settings.sources.base.get_subcommand` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_ينيت_سيتينجس_ساورك` | `pydantic_settings.sources.base.InitSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_ينيت_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.base.InitSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أنواع_سيكريت_فيرسيون` | `pydantic_settings.sources.types.SecretVersion` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أنواع_فورك_ديكود` | `pydantic_settings.sources.types.ForceDecode` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أنواع_نو_ديكود` | `pydantic_settings.sources.types.NoDecode` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_أنواع_ينف_لاشيء_نوع` | `pydantic_settings.sources.types.EnvNoneType` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_ازور_مفتاح_فاولت_سيتينجس_ساورك` | `pydantic_settings.sources.providers.azure.AzureKeyVaultSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_ازور_مفتاح_فاولت_مابينج` | `pydantic_settings.sources.providers.azure.AzureKeyVaultMapping` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_يمبورت_ازور_مفتاح_فاولت` | `pydantic_settings.sources.providers.azure.import_azure_key_vault` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_AWS_سيكريتس_ماناجير_سيتينجس_ساورك` | `pydantic_settings.sources.providers.aws.AWSSecretsManagerSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_يمبورت_اوس_سيكريتس_ماناجير` | `pydantic_settings.sources.providers.aws.import_aws_secrets_manager` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_بيبروجيكت_بيبروجيكت_تومل_إعداد_سيتينجس_ساورك` | `pydantic_settings.sources.providers.pyproject.PyprojectTomlConfigSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_تومل_إعداد_سيتينجس_ساورك` | `pydantic_settings.sources.providers.toml.TomlConfigSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_يمبورت_تومل` | `pydantic_settings.sources.providers.toml.import_toml` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جسون_جسون_إعداد_سيتينجس_ساورك` | `pydantic_settings.sources.providers.json.JsonConfigSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_سيتينجس_ساورك` | `pydantic_settings.sources.providers.gcp.GoogleSecretManagerSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.providers.gcp.GoogleSecretManagerSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_مابينج` | `pydantic_settings.sources.providers.gcp.GoogleSecretManagerMapping` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_يمبورت_جكب_سيكريت_ماناجير` | `pydantic_settings.sources.providers.gcp.import_gcp_secret_manager` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_اقرأ_ينف_ملف` | `pydantic_settings.sources.providers.dotenv.read_env_file` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_دوت_ينف_سيتينجس_ساورك` | `pydantic_settings.sources.providers.dotenv.DotEnvSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك` | `pydantic_settings.sources.providers.secrets.SecretsSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك_جد_كاس_مسار` | `pydantic_settings.sources.providers.secrets.SecretsSettingsSource.find_case_path` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.providers.secrets.SecretsSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_كلي_سيتينجس_ساورك` | `pydantic_settings.sources.providers.cli.CliSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_كلي_موتوالي_يكسكلوسيف_جمّع` | `pydantic_settings.sources.providers.cli.CliMutuallyExclusiveGroup` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_أول_نوت_لاشيء` | `pydantic_settings.sources.providers.nested_secrets.first_not_none` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك` | `pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك_حمّل_سيكريتس` | `pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource.load_secrets` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك_فاليدات_سيكريتس_مسار` | `pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource.validate_secrets_path` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_يامل_إعداد_سيتينجس_ساورك` | `pydantic_settings.sources.providers.yaml.YamlConfigSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_يمبورت_يامل` | `pydantic_settings.sources.providers.yaml.import_yaml` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك` | `pydantic_settings.sources.providers.env.EnvSettingsSource` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_التالي_فيلد` | `pydantic_settings.sources.providers.env.EnvSettingsSource.next_field` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_بريبار_فيلد_قيمة` | `pydantic_settings.sources.providers.env.EnvSettingsSource.prepare_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_جلب_فيلد_قيمة` | `pydantic_settings.sources.providers.env.EnvSettingsSource.get_field_value` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_يكسبلود_ينف_فارس` | `pydantic_settings.sources.providers.env.EnvSettingsSource.explode_env_vars` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_وتيلس_بارس_ينف_فارس` | `pydantic_settings.sources.utils.parse_env_vars` | دالة |
| `بيدانتيك_سيتينجس_ساورسيس_وتيلس_ينيت_حالة` | `pydantic_settings.sources.utils.InitState` | دالة |
| `بيدانتيك_سيتينجس_مين_أساس_سيتينجس` | `pydantic_settings.main.BaseSettings` | دالة |
| `بيدانتيك_سيتينجس_مين_أساس_سيتينجس_سيتينجس_كوستوميس_ساورسيس` | `pydantic_settings.main.BaseSettings.settings_customise_sources` | دالة |
| `بيدانتيك_سيتينجس_مين_سيتينجس_إعداد_قاموس` | `pydantic_settings.main.SettingsConfigDict` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب` | `pydantic_settings.main.CliApp` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب_برينت_هيلب` | `pydantic_settings.main.CliApp.print_help` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب_سيرياليز` | `pydantic_settings.main.CliApp.serialize` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب_شغّل` | `pydantic_settings.main.CliApp.run` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب_شغّل_سوبكوماند` | `pydantic_settings.main.CliApp.run_subcommand` | دالة |
| `بيدانتيك_سيتينجس_مين_كلي_اب_فورمات_هيلب` | `pydantic_settings.main.CliApp.format_help` | دالة |
| `بيدانتيك_سيتينجس_وتيلس_مسار_نوع_لابيل` | `pydantic_settings.utils.path_type_label` | دالة |
| `بيدانتيك_سيتينجس_يكسيبتيونس_سيتينجس_خطأ` | `pydantic_settings.exceptions.SettingsError` | دالة |
| `بيدانتيك_سيتينجس_يكسيبتيونس_ينكومبليت_فيلد_ديفينيتيون_وارنينج` | `pydantic_settings.exceptions.IncompleteFieldDefinitionWarning` | دالة |
| `بيدانتيك_سيتينجس_CLI_سوبريس` | `pydantic_settings.CLI_SUPPRESS` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_CLI_سوبريس` | `pydantic_settings.sources.CLI_SUPPRESS` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_أساس_TYPE_تشيكينج` | `pydantic_settings.sources.base.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_أنواع_TYPE_تشيكينج` | `pydantic_settings.sources.types.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_TYPE_تشيكينج` | `pydantic_settings.sources.providers.azure.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_TYPE_تشيكينج` | `pydantic_settings.sources.providers.aws.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_بيبروجيكت_TYPE_تشيكينج` | `pydantic_settings.sources.providers.pyproject.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_TYPE_تشيكينج` | `pydantic_settings.sources.providers.toml.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جسون_TYPE_تشيكينج` | `pydantic_settings.sources.providers.json.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_TYPE_تشيكينج` | `pydantic_settings.sources.providers.gcp.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_TYPE_تشيكينج` | `pydantic_settings.sources.providers.dotenv.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_TYPE_تشيكينج` | `pydantic_settings.sources.providers.secrets.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_CLI_سوبريس` | `pydantic_settings.sources.providers.cli.CLI_SUPPRESS` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_TYPE_تشيكينج` | `pydantic_settings.sources.providers.cli.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_سوبريس` | `pydantic_settings.sources.providers.cli.SUPPRESS` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_TYPE_تشيكينج` | `pydantic_settings.sources.providers.nested_secrets.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_سيكريتس_DIR_MAX_SIZE` | `pydantic_settings.sources.providers.nested_secrets.SECRETS_DIR_MAX_SIZE` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_TYPE_تشيكينج` | `pydantic_settings.sources.providers.yaml.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_TYPE_تشيكينج` | `pydantic_settings.sources.providers.env.TYPE_CHECKING` | ثابت |
| `بيدانتيك_سيتينجس_فيرسيون` | `pydantic_settings.VERSION` | ثابت |
| `بيدانتيك_سيتينجس_فيرسيون_فيرسيون` | `pydantic_settings.version.VERSION` | ثابت |
