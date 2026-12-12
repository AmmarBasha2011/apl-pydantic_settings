"""مولّد تلقائياً — مكتبة pydantic_settings لـ APL.

مكتبة pydantic_settings للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_settings، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_SETTINGS_FUNCS = {
    "بيدانتيك_سيتينجس_ساورسيس_أساس_إعداد_ملف_ساورك_ميكسين": "pydantic_settings.sources.base.ConfigFileSourceMixin",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_افتراضي_سيتينجس_ساورك": "pydantic_settings.sources.base.DefaultSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_افتراضي_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.base.DefaultSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك": "pydantic_settings.sources.base.PydanticBaseSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_بريبار_فيلد_قيمة": "pydantic_settings.sources.base.PydanticBaseSettingsSource.prepare_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.base.PydanticBaseSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_ديكود_كومبليكس_قيمة": "pydantic_settings.sources.base.PydanticBaseSettingsSource.decode_complex_value",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_سيتينجس_ساورك_فيلد_هل_كومبليكس": "pydantic_settings.sources.base.PydanticBaseSettingsSource.field_is_complex",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_بيدانتيك_أساس_ينف_سيتينجس_ساورك": "pydantic_settings.sources.base.PydanticBaseEnvSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_جلب_سوبكوماند": "pydantic_settings.sources.base.get_subcommand",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_ينيت_سيتينجس_ساورك": "pydantic_settings.sources.base.InitSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_ينيت_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.base.InitSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_أنواع_سيكريت_فيرسيون": "pydantic_settings.sources.types.SecretVersion",
    "بيدانتيك_سيتينجس_ساورسيس_أنواع_فورك_ديكود": "pydantic_settings.sources.types.ForceDecode",
    "بيدانتيك_سيتينجس_ساورسيس_أنواع_نو_ديكود": "pydantic_settings.sources.types.NoDecode",
    "بيدانتيك_سيتينجس_ساورسيس_أنواع_ينف_لاشيء_نوع": "pydantic_settings.sources.types.EnvNoneType",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_ازور_مفتاح_فاولت_سيتينجس_ساورك": "pydantic_settings.sources.providers.azure.AzureKeyVaultSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_ازور_مفتاح_فاولت_مابينج": "pydantic_settings.sources.providers.azure.AzureKeyVaultMapping",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_يمبورت_ازور_مفتاح_فاولت": "pydantic_settings.sources.providers.azure.import_azure_key_vault",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_AWS_سيكريتس_ماناجير_سيتينجس_ساورك": "pydantic_settings.sources.providers.aws.AWSSecretsManagerSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_يمبورت_اوس_سيكريتس_ماناجير": "pydantic_settings.sources.providers.aws.import_aws_secrets_manager",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_بيبروجيكت_بيبروجيكت_تومل_إعداد_سيتينجس_ساورك": "pydantic_settings.sources.providers.pyproject.PyprojectTomlConfigSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_تومل_إعداد_سيتينجس_ساورك": "pydantic_settings.sources.providers.toml.TomlConfigSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_يمبورت_تومل": "pydantic_settings.sources.providers.toml.import_toml",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جسون_جسون_إعداد_سيتينجس_ساورك": "pydantic_settings.sources.providers.json.JsonConfigSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_سيتينجس_ساورك": "pydantic_settings.sources.providers.gcp.GoogleSecretManagerSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.providers.gcp.GoogleSecretManagerSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_جوجل_سيكريت_ماناجير_مابينج": "pydantic_settings.sources.providers.gcp.GoogleSecretManagerMapping",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_يمبورت_جكب_سيكريت_ماناجير": "pydantic_settings.sources.providers.gcp.import_gcp_secret_manager",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_اقرأ_ينف_ملف": "pydantic_settings.sources.providers.dotenv.read_env_file",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_دوت_ينف_سيتينجس_ساورك": "pydantic_settings.sources.providers.dotenv.DotEnvSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك": "pydantic_settings.sources.providers.secrets.SecretsSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك_جد_كاس_مسار": "pydantic_settings.sources.providers.secrets.SecretsSettingsSource.find_case_path",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_سيكريتس_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.providers.secrets.SecretsSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_كلي_سيتينجس_ساورك": "pydantic_settings.sources.providers.cli.CliSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_كلي_موتوالي_يكسكلوسيف_جمّع": "pydantic_settings.sources.providers.cli.CliMutuallyExclusiveGroup",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_أول_نوت_لاشيء": "pydantic_settings.sources.providers.nested_secrets.first_not_none",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك": "pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك_حمّل_سيكريتس": "pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource.load_secrets",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_نيستيد_سيكريتس_سيتينجس_ساورك_فاليدات_سيكريتس_مسار": "pydantic_settings.sources.providers.nested_secrets.NestedSecretsSettingsSource.validate_secrets_path",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_يامل_إعداد_سيتينجس_ساورك": "pydantic_settings.sources.providers.yaml.YamlConfigSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_يمبورت_يامل": "pydantic_settings.sources.providers.yaml.import_yaml",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك": "pydantic_settings.sources.providers.env.EnvSettingsSource",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_التالي_فيلد": "pydantic_settings.sources.providers.env.EnvSettingsSource.next_field",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_بريبار_فيلد_قيمة": "pydantic_settings.sources.providers.env.EnvSettingsSource.prepare_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_جلب_فيلد_قيمة": "pydantic_settings.sources.providers.env.EnvSettingsSource.get_field_value",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_ينف_سيتينجس_ساورك_يكسبلود_ينف_فارس": "pydantic_settings.sources.providers.env.EnvSettingsSource.explode_env_vars",
    "بيدانتيك_سيتينجس_ساورسيس_وتيلس_بارس_ينف_فارس": "pydantic_settings.sources.utils.parse_env_vars",
    "بيدانتيك_سيتينجس_ساورسيس_وتيلس_ينيت_حالة": "pydantic_settings.sources.utils.InitState",
    "بيدانتيك_سيتينجس_مين_أساس_سيتينجس": "pydantic_settings.main.BaseSettings",
    "بيدانتيك_سيتينجس_مين_أساس_سيتينجس_سيتينجس_كوستوميس_ساورسيس": "pydantic_settings.main.BaseSettings.settings_customise_sources",
    "بيدانتيك_سيتينجس_مين_سيتينجس_إعداد_قاموس": "pydantic_settings.main.SettingsConfigDict",
    "بيدانتيك_سيتينجس_مين_كلي_اب": "pydantic_settings.main.CliApp",
    "بيدانتيك_سيتينجس_مين_كلي_اب_برينت_هيلب": "pydantic_settings.main.CliApp.print_help",
    "بيدانتيك_سيتينجس_مين_كلي_اب_سيرياليز": "pydantic_settings.main.CliApp.serialize",
    "بيدانتيك_سيتينجس_مين_كلي_اب_شغّل": "pydantic_settings.main.CliApp.run",
    "بيدانتيك_سيتينجس_مين_كلي_اب_شغّل_سوبكوماند": "pydantic_settings.main.CliApp.run_subcommand",
    "بيدانتيك_سيتينجس_مين_كلي_اب_فورمات_هيلب": "pydantic_settings.main.CliApp.format_help",
    "بيدانتيك_سيتينجس_وتيلس_مسار_نوع_لابيل": "pydantic_settings.utils.path_type_label",
    "بيدانتيك_سيتينجس_يكسيبتيونس_سيتينجس_خطأ": "pydantic_settings.exceptions.SettingsError",
    "بيدانتيك_سيتينجس_يكسيبتيونس_ينكومبليت_فيلد_ديفينيتيون_وارنينج": "pydantic_settings.exceptions.IncompleteFieldDefinitionWarning",
}

PYDANTIC_SETTINGS_CONSTS = {
    "بيدانتيك_سيتينجس_CLI_سوبريس": "pydantic_settings.CLI_SUPPRESS",
    "بيدانتيك_سيتينجس_ساورسيس_CLI_سوبريس": "pydantic_settings.sources.CLI_SUPPRESS",
    "بيدانتيك_سيتينجس_ساورسيس_أساس_TYPE_تشيكينج": "pydantic_settings.sources.base.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_أنواع_TYPE_تشيكينج": "pydantic_settings.sources.types.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ازور_TYPE_تشيكينج": "pydantic_settings.sources.providers.azure.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_اوس_TYPE_تشيكينج": "pydantic_settings.sources.providers.aws.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_بيبروجيكت_TYPE_تشيكينج": "pydantic_settings.sources.providers.pyproject.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_تومل_TYPE_تشيكينج": "pydantic_settings.sources.providers.toml.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جسون_TYPE_تشيكينج": "pydantic_settings.sources.providers.json.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_جكب_TYPE_تشيكينج": "pydantic_settings.sources.providers.gcp.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_دوتينف_TYPE_تشيكينج": "pydantic_settings.sources.providers.dotenv.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_سيكريتس_TYPE_تشيكينج": "pydantic_settings.sources.providers.secrets.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_CLI_سوبريس": "pydantic_settings.sources.providers.cli.CLI_SUPPRESS",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_TYPE_تشيكينج": "pydantic_settings.sources.providers.cli.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_كلي_سوبريس": "pydantic_settings.sources.providers.cli.SUPPRESS",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_TYPE_تشيكينج": "pydantic_settings.sources.providers.nested_secrets.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_نيستيد_سيكريتس_سيكريتس_DIR_MAX_SIZE": "pydantic_settings.sources.providers.nested_secrets.SECRETS_DIR_MAX_SIZE",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_يامل_TYPE_تشيكينج": "pydantic_settings.sources.providers.yaml.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_ساورسيس_بروفيديرس_ينف_TYPE_تشيكينج": "pydantic_settings.sources.providers.env.TYPE_CHECKING",
    "بيدانتيك_سيتينجس_فيرسيون": "pydantic_settings.VERSION",
    "بيدانتيك_سيتينجس_فيرسيون_فيرسيون": "pydantic_settings.version.VERSION",
}

IMPORT_MODULES = ['pydantic_settings', 'pydantic_settings.exceptions', 'pydantic_settings.main', 'pydantic_settings.sources', 'pydantic_settings.sources.base', 'pydantic_settings.sources.providers.aws', 'pydantic_settings.sources.providers.azure', 'pydantic_settings.sources.providers.cli', 'pydantic_settings.sources.providers.dotenv', 'pydantic_settings.sources.providers.env', 'pydantic_settings.sources.providers.gcp', 'pydantic_settings.sources.providers.json', 'pydantic_settings.sources.providers.nested_secrets', 'pydantic_settings.sources.providers.pyproject', 'pydantic_settings.sources.providers.secrets', 'pydantic_settings.sources.providers.toml', 'pydantic_settings.sources.providers.yaml', 'pydantic_settings.sources.types', 'pydantic_settings.sources.utils', 'pydantic_settings.utils', 'pydantic_settings.version']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_settings)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_SETTINGS_HELP = [
    "# pydantic_settings - مكتبة pydantic_settings للغة APL",
]

_PYDANTIC_SETTINGS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_settings_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_SETTINGS_CONSTS:
        return PYDANTIC_SETTINGS_CONSTS[word]
    if word in PYDANTIC_SETTINGS_FUNCS:
        return PYDANTIC_SETTINGS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_SETTINGS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_SETTINGS_TOKEN.sub(_pydantic_settings_replace, text)
