"""مولّد تلقائياً — مكتبة draccus لـ APL.

مكتبة draccus للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية draccus، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DRACCUS_FUNCS = {
    "دراكوس_ارجبارسينج_ارجومينت_بارسير": "draccus.argparsing.ArgumentParser",
    "دراكوس_ارجبارسينج_ارجومينت_بارسير_بارس_ارجس": "draccus.argparsing.ArgumentParser.parse_args",
    "دراكوس_ارجبارسينج_ارجومينت_بارسير_بارس_كنون_ارجس": "draccus.argparsing.ArgumentParser.parse_known_args",
    "دراكوس_ارجبارسينج_ارجومينت_بارسير_برينت_هيلب": "draccus.argparsing.ArgumentParser.print_help",
    "دراكوس_ارجبارسينج_بارس": "draccus.argparsing.parse",
    "دراكوس_ارجبارسينج_وراب": "draccus.argparsing.wrap",
    "دراكوس_بارسيرس_إعداد_بارسيرس_JSON_بارسير": "draccus.parsers.config_parsers.JSONParser",
    "دراكوس_بارسيرس_إعداد_بارسيرس_JSON_بارسير_بارس_نص": "draccus.parsers.config_parsers.JSONParser.parse_string",
    "دراكوس_بارسيرس_إعداد_بارسيرس_JSON_بارسير_حمّل_إعداد": "draccus.parsers.config_parsers.JSONParser.load_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_JSON_بارسير_ساف_إعداد": "draccus.parsers.config_parsers.JSONParser.save_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_TOML_بارسير": "draccus.parsers.config_parsers.TOMLParser",
    "دراكوس_بارسيرس_إعداد_بارسيرس_TOML_بارسير_بارس_نص": "draccus.parsers.config_parsers.TOMLParser.parse_string",
    "دراكوس_بارسيرس_إعداد_بارسيرس_TOML_بارسير_حمّل_إعداد": "draccus.parsers.config_parsers.TOMLParser.load_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_TOML_بارسير_ساف_إعداد": "draccus.parsers.config_parsers.TOMLParser.save_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_YAML_بارسير": "draccus.parsers.config_parsers.YAMLParser",
    "دراكوس_بارسيرس_إعداد_بارسيرس_YAML_بارسير_بارس_نص": "draccus.parsers.config_parsers.YAMLParser.parse_string",
    "دراكوس_بارسيرس_إعداد_بارسيرس_YAML_بارسير_حمّل_إعداد": "draccus.parsers.config_parsers.YAMLParser.load_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_YAML_بارسير_ساف_إعداد": "draccus.parsers.config_parsers.YAMLParser.save_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_بارسير": "draccus.parsers.config_parsers.Parser",
    "دراكوس_بارسيرس_إعداد_بارسيرس_بارسير_بارس_نص": "draccus.parsers.config_parsers.Parser.parse_string",
    "دراكوس_بارسيرس_إعداد_بارسيرس_بارسير_حمّل_إعداد": "draccus.parsers.config_parsers.Parser.load_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_بارسير_ساف_إعداد": "draccus.parsers.config_parsers.Parser.save_config",
    "دراكوس_بارسيرس_إعداد_بارسيرس_بارسير_ينوم": "draccus.parsers.config_parsers.ParserEnum",
    "دراكوس_بارسيرس_ديكودينج_ابلي_نوع_طبّق": "draccus.parsers.decoding.apply_type_map",
    "دراكوس_بارسيرس_ديكودينج_ديكود": "draccus.parsers.decoding.decode",
    "دراكوس_بارسيرس_ديكودينج_ديكود_اتحاد": "draccus.parsers.decoding.decode_union",
    "دراكوس_بارسيرس_ديكودينج_ديكود_تشويك_كلاس": "draccus.parsers.decoding.decode_choice_class",
    "دراكوس_بارسيرس_ديكودينج_ديكود_داتاكلاس": "draccus.parsers.decoding.decode_dataclass",
    "دراكوس_بارسيرس_ديكودينج_ديكود_صحيح": "draccus.parsers.decoding.decode_int",
    "دراكوس_بارسيرس_ديكودينج_ديكود_صف": "draccus.parsers.decoding.decode_tuple",
    "دراكوس_بارسيرس_ديكودينج_ديكود_ضبط": "draccus.parsers.decoding.decode_set",
    "دراكوس_بارسيرس_ديكودينج_ديكود_فروم_ينيت": "draccus.parsers.decoding.decode_from_init",
    "دراكوس_بارسيرس_ديكودينج_ديكود_قائمة": "draccus.parsers.decoding.decode_list",
    "دراكوس_بارسيرس_ديكودينج_ديكود_قاموس": "draccus.parsers.decoding.decode_dict",
    "دراكوس_بارسيرس_ديكودينج_ديكود_ليتيرال": "draccus.parsers.decoding.decode_literal",
    "دراكوس_بارسيرس_ديكودينج_ديكود_منطقي": "draccus.parsers.decoding.decode_bool",
    "دراكوس_بارسيرس_ديكودينج_ديكود_وبتيونال": "draccus.parsers.decoding.decode_optional",
    "دراكوس_بارسيرس_ديكودينج_ديكود_ينوم": "draccus.parsers.decoding.decode_enum",
    "دراكوس_بارسيرس_ديكودينج_ديكودينج_فونكتيون": "draccus.parsers.decoding.DecodingFunction",
    "دراكوس_بارسيرس_ديكودينج_نو_وب": "draccus.parsers.decoding.no_op",
    "دراكوس_بارسيرس_ديكودينج_هل_جينيريك_نوع": "draccus.parsers.decoding.is_generic_type",
    "دراكوس_بارسيرس_ديكودينج_يملك_كوستوم_ديكودير": "draccus.parsers.decoding.has_custom_decoder",
    "دراكوس_بارسيرس_ريجيستري_وتيلس_ريجيستري_فونك": "draccus.parsers.registry_utils.RegistryFunc",
    "دراكوس_بارسيرس_ريجيستري_وتيلس_ويثريجيستري": "draccus.parsers.registry_utils.withregistry",
    "دراكوس_بارسيرس_يامل_لودير_تضمين_كونستروكتور": "draccus.parsers.yaml_loader.include_constructor",
    "دراكوس_بارسيرس_يامل_لودير_ساف_لودير_ويث_ينكلوسيون": "draccus.parsers.yaml_loader.SafeLoaderWithInclusion",
    "دراكوس_بارسيرس_يامل_لودير_فول_لودير_ويث_ينكلوسيون": "draccus.parsers.yaml_loader.FullLoaderWithInclusion",
    "دراكوس_بارسيرس_يامل_لودير_كونستروكتور_ويث_جود_ينكلوسيون": "draccus.parsers.yaml_loader.ConstructorWithGoodInclusion",
    "دراكوس_بارسيرس_يامل_لودير_كونستروكتور_ويث_جود_ينكلوسيون_سطّح_مابينج": "draccus.parsers.yaml_loader.ConstructorWithGoodInclusion.flatten_mapping",
    "دراكوس_بارسيرس_ينكودينج_سيمبل_جسون_ينكودير": "draccus.parsers.encoding.SimpleJsonEncoder",
    "دراكوس_بارسيرس_ينكودينج_سيمبل_جسون_ينكودير_افتراضي": "draccus.parsers.encoding.SimpleJsonEncoder.default",
    "دراكوس_بارسيرس_ينكودينج_ينكود": "draccus.parsers.encoding.encode",
    "دراكوس_بارسيرس_ينكودينج_ينكود_تشويك": "draccus.parsers.encoding.encode_choice",
    "دراكوس_بارسيرس_ينكودينج_ينكود_داتاكلاس": "draccus.parsers.encoding.encode_dataclass",
    "دراكوس_بارسيرس_ينكودينج_ينكود_صف": "draccus.parsers.encoding.encode_tuple",
    "دراكوس_بارسيرس_ينكودينج_ينكود_ضبط": "draccus.parsers.encoding.encode_set",
    "دراكوس_بارسيرس_ينكودينج_ينكود_قائمة": "draccus.parsers.encoding.encode_list",
    "دراكوس_بارسيرس_ينكودينج_ينكود_قاموس": "draccus.parsers.encoding.encode_dict",
    "دراكوس_بارسيرس_ينكودينج_ينكود_ينوم": "draccus.parsers.encoding.encode_enum",
    "دراكوس_تشويك_أنواع_Q_اسم_بلوجين_ريجيستري": "draccus.choice_types.QNamePluginRegistry",
    "دراكوس_تشويك_أنواع_Q_اسم_بلوجين_ريجيستري_جلب_تشويك_اسم": "draccus.choice_types.QNamePluginRegistry.get_choice_name",
    "دراكوس_تشويك_أنواع_Q_اسم_بلوجين_ريجيستري_جلب_تشويك_كلاس": "draccus.choice_types.QNamePluginRegistry.get_choice_class",
    "دراكوس_تشويك_أنواع_بلوجين_ريجيستري": "draccus.choice_types.PluginRegistry",
    "دراكوس_تشويك_أنواع_بلوجين_ريجيستري_جلب_تشويك_كلاس": "draccus.choice_types.PluginRegistry.get_choice_class",
    "دراكوس_تشويك_أنواع_بلوجين_ريجيستري_جلب_كنون_تشويسيس": "draccus.choice_types.PluginRegistry.get_known_choices",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري": "draccus.choice_types.ChoiceRegistry",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس": "draccus.choice_types.ChoiceRegistryBase",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس_افتراضي_تشويك_اسم": "draccus.choice_types.ChoiceRegistryBase.default_choice_name",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس_جلب_تشويك_اسم": "draccus.choice_types.ChoiceRegistryBase.get_choice_name",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس_جلب_تشويك_كلاس": "draccus.choice_types.ChoiceRegistryBase.get_choice_class",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس_جلب_كنون_تشويسيس": "draccus.choice_types.ChoiceRegistryBase.get_known_choices",
    "دراكوس_تشويك_أنواع_تشويك_ريجيستري_أساس_ريجيستير_سوبكلاس": "draccus.choice_types.ChoiceRegistryBase.register_subclass",
    "دراكوس_تشويك_أنواع_تشويك_نوع": "draccus.choice_types.ChoiceType",
    "دراكوس_تشويك_أنواع_تشويك_نوع_افتراضي_تشويك_اسم": "draccus.choice_types.ChoiceType.default_choice_name",
    "دراكوس_تشويك_أنواع_تشويك_نوع_جلب_تشويك_اسم": "draccus.choice_types.ChoiceType.get_choice_name",
    "دراكوس_تشويك_أنواع_تشويك_نوع_جلب_تشويك_كلاس": "draccus.choice_types.ChoiceType.get_choice_class",
    "دراكوس_تشويك_أنواع_تشويك_نوع_جلب_كنون_تشويسيس": "draccus.choice_types.ChoiceType.get_known_choices",
    "دراكوس_خيارات_إعداد_نوع": "draccus.options.ConfigType",
    "دراكوس_خيارات_إعداد_نوع_2": "draccus.options.config_type",
    "دراكوس_خيارات_خيارات": "draccus.options.Options",
    "دراكوس_خيارات_خيارات_جلب_إعداد_نوع": "draccus.options.Options.get_config_type",
    "دراكوس_خيارات_خيارات_ضبط_إعداد_نوع": "draccus.options.Options.set_config_type",
    "دراكوس_فيلدس_فيلد": "draccus.fields.field",
    "دراكوس_كفجبارسينج_بارس_نص": "draccus.cfgparsing.parse_string",
    "دراكوس_كفجبارسينج_حمّل": "draccus.cfgparsing.load",
    "دراكوس_كفجبارسينج_حمّل_إعداد": "draccus.cfgparsing.load_config",
    "دراكوس_كفجبارسينج_ساف_إعداد": "draccus.cfgparsing.save_config",
    "دراكوس_كفجبارسينج_فرّغ": "draccus.cfgparsing.dump",
    "دراكوس_كفجبارسينج_لودس": "draccus.cfgparsing.loads",
    "دراكوس_هيلب_فورماتير_سيمبل_هيلب_فورماتير": "draccus.help_formatter.SimpleHelpFormatter",
    "دراكوس_وتيلس_احذف_ماتشينج": "draccus.utils.remove_matching",
    "دراكوس_وتيلس_افتراضي_قيمة": "draccus.utils.default_value",
    "دراكوس_وتيلس_بارسينج_خطأ": "draccus.utils.ParsingError",
    "دراكوس_وتيلس_جلب_داتاكلاس_نوع_ارج": "draccus.utils.get_dataclass_type_arg",
    "دراكوس_وتيلس_جلب_ديفاولتس_قاموس": "draccus.utils.get_defaults_dict",
    "دراكوس_وتيلس_جلب_عنصر_نوع": "draccus.utils.get_item_type",
    "دراكوس_وتيلس_جلب_نوع_ارجومينتس": "draccus.utils.get_type_arguments",
    "دراكوس_وتيلس_جلب_نوع_اسم": "draccus.utils.get_type_name",
    "دراكوس_وتيلس_داتاكلاس_ينستانك": "draccus.utils.DataclassInstance",
    "دراكوس_وتيلس_دراكوس_استثناء": "draccus.utils.DraccusException",
    "دراكوس_وتيلس_ديفلاتين": "draccus.utils.deflatten",
    "دراكوس_وتيلس_ديكودينج_خطأ": "draccus.utils.DecodingError",
    "دراكوس_وتيلس_ديكودينج_خطأ_ستريب_بريفيكس": "draccus.utils.DecodingError.strip_prefix",
    "دراكوس_وتيلس_سترينجيفي_نوع": "draccus.utils.stringify_type",
    "دراكوس_وتيلس_سطّح": "draccus.utils.flatten",
    "دراكوس_وتيلس_فورمات_خطأ": "draccus.utils.format_error",
    "دراكوس_وتيلس_كانونيكاليز_اتحاد": "draccus.utils.canonicalize_union",
    "دراكوس_وتيلس_كيب_مفاتيح": "draccus.utils.keep_keys",
    "دراكوس_وتيلس_نص_هولدير_ينوم": "draccus.utils.StringHolderEnum",
    "دراكوس_وتيلس_هل_اتحاد": "draccus.utils.is_union",
    "دراكوس_وتيلس_هل_تشويك_نوع": "draccus.utils.is_choice_type",
    "دراكوس_وتيلس_هل_جينيريك_ارج": "draccus.utils.is_generic_arg",
    "دراكوس_وتيلس_هل_داتاكلاس_نوع": "draccus.utils.is_dataclass_type",
    "دراكوس_وتيلس_هل_صف": "draccus.utils.is_tuple",
    "دراكوس_وتيلس_هل_صف_ور_قائمة": "draccus.utils.is_tuple_or_list",
    "دراكوس_وتيلس_هل_صف_ور_قائمة_من_داتاكلاسيس": "draccus.utils.is_tuple_or_list_of_dataclasses",
    "دراكوس_وتيلس_هل_ضبط": "draccus.utils.is_set",
    "دراكوس_وتيلس_هل_قائمة": "draccus.utils.is_list",
    "دراكوس_وتيلس_هل_قاموس": "draccus.utils.is_dict",
    "دراكوس_وتيلس_هل_ليتيرال": "draccus.utils.is_literal",
    "دراكوس_وتيلس_هل_منطقي": "draccus.utils.is_bool",
    "دراكوس_وتيلس_هل_هوموجينياوس_صف_نوع": "draccus.utils.is_homogeneous_tuple_type",
    "دراكوس_وتيلس_هل_وبتيونال": "draccus.utils.is_optional",
    "دراكوس_وتيلس_هل_وبتيونال_ور_اتحاد_ويث_داتاكلاس_نوع_ارج": "draccus.utils.is_optional_or_union_with_dataclass_type_arg",
    "دراكوس_وتيلس_هل_ينوم": "draccus.utils.is_enum",
    "دراكوس_وتيلس_يحتوي_داتاكلاس_نوع_ارج": "draccus.utils.contains_dataclass_type_arg",
    "دراكوس_وتيلس_يملك_جينيريك_ارج": "draccus.utils.has_generic_arg",
    "دراكوس_ورابيرس_تشويك_غلاف_اتحاد_غلاف": "draccus.wrappers.choice_wrapper.UnionWrapper",
    "دراكوس_ورابيرس_تشويك_غلاف_اتحاد_غلاف_ريجيستير_اكتيونس": "draccus.wrappers.choice_wrapper.UnionWrapper.register_actions",
    "دراكوس_ورابيرس_تشويك_غلاف_تشويك_غلاف": "draccus.wrappers.choice_wrapper.ChoiceWrapper",
    "دراكوس_ورابيرس_تشويك_غلاف_تشويك_غلاف_ريجيستير_اكتيونس": "draccus.wrappers.choice_wrapper.ChoiceWrapper.register_actions",
    "دراكوس_ورابيرس_داتاكلاس_غلاف_داتاكلاس_غلاف": "draccus.wrappers.dataclass_wrapper.DataclassWrapper",
    "دراكوس_ورابيرس_داتاكلاس_غلاف_داتاكلاس_غلاف_ريجيستير_اكتيونس": "draccus.wrappers.dataclass_wrapper.DataclassWrapper.register_actions",
    "دراكوس_ورابيرس_دوكسترينج_اتريبوت_دوك_نص": "draccus.wrappers.docstring.AttributeDocString",
    "دراكوس_ورابيرس_دوكسترينج_جلب_اتريبوت_دوكسترينج": "draccus.wrappers.docstring.get_attribute_docstring",
    "دراكوس_ورابيرس_دوكسترينج_جلب_بريفيريد_هيلب_نص": "draccus.wrappers.docstring.get_preferred_help_text",
    "دراكوس_ورابيرس_دوكسترينج_هل_داتاكلاس_اتر_سطر": "draccus.wrappers.docstring.is_dataclass_attr_line",
    "دراكوس_ورابيرس_دوكسترينج_هيلب_وردير": "draccus.wrappers.docstring.HelpOrder",
    "دراكوس_ورابيرس_سوبريسينج_ارجبارس_سوبريسينج_ارجومينت_بارسير": "draccus.wrappers.suppressing_argparse.SuppressingArgumentParser",
    "دراكوس_ورابيرس_سوبريسينج_ارجبارس_سوبريسينج_ارجومينت_بارسير_أضف_ارجومينت_جمّع": "draccus.wrappers.suppressing_argparse.SuppressingArgumentParser.add_argument_group",
    "دراكوس_ورابيرس_غلاف_اجريجات_غلاف": "draccus.wrappers.wrapper.AggregateWrapper",
    "دراكوس_ورابيرس_غلاف_اجريجات_غلاف_ريجيستير_اكتيونس": "draccus.wrappers.wrapper.AggregateWrapper.register_actions",
    "دراكوس_ورابيرس_غلاف_غلاف": "draccus.wrappers.wrapper.Wrapper",
    "دراكوس_ورابيرس_غلاف_غلاف_لينيج": "draccus.wrappers.wrapper.Wrapper.lineage",
    "دراكوس_ورابيرس_فيلد_غلاف_فقط_كيب_اكتيون_ارجس": "draccus.wrappers.field_wrapper.only_keep_action_args",
    "دراكوس_ورابيرس_فيلد_غلاف_فيلد_غلاف": "draccus.wrappers.field_wrapper.FieldWrapper",
    "دراكوس_ورابيرس_فيلد_غلاف_فيلد_غلاف_أضف_اكتيون": "draccus.wrappers.field_wrapper.FieldWrapper.add_action",
    "دراكوس_ورابيرس_فيلد_غلاف_فيلد_غلاف_جلب_ارج_خيارات": "draccus.wrappers.field_wrapper.FieldWrapper.get_arg_options",
    "دراكوس_ورابيرس_فيلد_غلاف_فيلد_غلاف_هل_ليتيرال": "draccus.wrappers.field_wrapper.FieldWrapper.is_literal",
    "دراكوس_ورابيرس_فيلد_ميتافار_جلب_ميتافار": "draccus.wrappers.field_metavar.get_metavar",
}

DRACCUS_CONSTS = {
    "دراكوس_بارسيرس_ديكودينج_تشويك_TYPE_KEY": "draccus.parsers.decoding.CHOICE_TYPE_KEY",
    "دراكوس_بارسيرس_ينكودينج_تشويك_TYPE_KEY": "draccus.parsers.encoding.CHOICE_TYPE_KEY",
    "دراكوس_تشويك_TYPE_KEY": "draccus.CHOICE_TYPE_KEY",
    "دراكوس_تشويك_أنواع_تشويك_TYPE_KEY": "draccus.choice_types.CHOICE_TYPE_KEY",
    "دراكوس_هيلب_فورماتير_ONE_OR_MORE": "draccus.help_formatter.ONE_OR_MORE",
    "دراكوس_هيلب_فورماتير_ZERO_OR_MORE": "draccus.help_formatter.ZERO_OR_MORE",
    "دراكوس_هيلب_فورماتير_بارسير": "draccus.help_formatter.PARSER",
    "دراكوس_هيلب_فورماتير_ريميندير": "draccus.help_formatter.REMAINDER",
    "دراكوس_هيلب_فورماتير_وبتيونال": "draccus.help_formatter.OPTIONAL",
    "دراكوس_وتيلس_إعداد_ARG": "draccus.utils.CONFIG_ARG",
    "دراكوس_ورابيرس_تشويك_غلاف_تشويك_TYPE_KEY": "draccus.wrappers.choice_wrapper.CHOICE_TYPE_KEY",
}

IMPORT_MODULES = ['draccus', 'draccus.argparsing', 'draccus.cfgparsing', 'draccus.choice_types', 'draccus.fields', 'draccus.help_formatter', 'draccus.options', 'draccus.parsers.config_parsers', 'draccus.parsers.decoding', 'draccus.parsers.encoding', 'draccus.parsers.registry_utils', 'draccus.parsers.yaml_loader', 'draccus.utils', 'draccus.wrappers.choice_wrapper', 'draccus.wrappers.dataclass_wrapper', 'draccus.wrappers.docstring', 'draccus.wrappers.field_metavar', 'draccus.wrappers.field_wrapper', 'draccus.wrappers.suppressing_argparse', 'draccus.wrappers.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:draccus)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DRACCUS_HELP = [
    "# draccus - مكتبة draccus للغة APL",
]

_DRACCUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _draccus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DRACCUS_CONSTS:
        return DRACCUS_CONSTS[word]
    if word in DRACCUS_FUNCS:
        return DRACCUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DRACCUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DRACCUS_TOKEN.sub(_draccus_replace, text)
