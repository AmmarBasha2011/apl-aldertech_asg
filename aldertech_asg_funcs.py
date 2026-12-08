"""مولّد تلقائياً — مكتبة aldertech_asg لـ APL.

مكتبة asg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية asg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALDERTECH_ASG_FUNCS = {
    "اسج_إعداد_جلب": "asg.config.get",
    "اسج_إعداد_حمّل_إعداد": "asg.config.load_config",
    "اسج_إعداد_ينيت": "asg.config.init",
    "اسج_بول_فاليداتور_بول_فاليداتيون_خطأ": "asg.pool_validator.PoolValidationError",
    "اسج_بول_فاليداتور_جلب_بول_ماونت": "asg.pool_validator.get_pool_mount",
    "اسج_بول_فاليداتور_ريكوير_بول": "asg.pool_validator.require_pool",
    "اسج_بول_فاليداتور_فاليدات_بول": "asg.pool_validator.validate_pool",
    "اسج_سكروب_كونترولير_جلب_حمّل_متوسط": "asg.scrub_controller.get_load_average",
    "اسج_سكروب_كونترولير_جلب_يو_وتيليساتيون": "asg.scrub_controller.get_io_utilisation",
    "اسج_سكروب_كونترولير_شغّل_سكروب": "asg.scrub_controller.run_scrub",
    "اسج_سكروب_كونترولير_هل_سيستيم_بوسي": "asg.scrub_controller.is_system_busy",
    "اسج_سنابشوت_بريدج_إنشاء_سنابشوت": "asg.snapshot_bridge.create_snapshot",
    "اسج_سنابشوت_بريدج_شغّل_سنابشوت_دورة": "asg.snapshot_bridge.run_snapshot_cycle",
    "اسج_سنابشوت_بريدج_قائمة_سنابشوتس": "asg.snapshot_bridge.list_snapshots",
    "اسج_سنابشوت_بريدج_كلينوب_سنابشوتس": "asg.snapshot_bridge.cleanup_snapshots",
    "اسج_كاباسيتي_ينجين_بارس_وساج": "asg.capacity_engine.parse_usage",
    "اسج_كاباسيتي_ينجين_بريديكت_أيام_إلى_فول": "asg.capacity_engine.predict_days_to_full",
    "اسج_كاباسيتي_ينجين_تشيك_ميتاداتا_كونسينتراتيون": "asg.capacity_engine.check_metadata_concentration",
    "اسج_كاباسيتي_ينجين_ريكورد_سنابشوت": "asg.capacity_engine.record_snapshot",
    "اسج_كاباسيتي_ينجين_شغّل_كاباسيتي_ريبورت": "asg.capacity_engine.run_capacity_report",
    "اسج_كاباسيتي_ينجين_كالكولات_ريل_فري_سباك": "asg.capacity_engine.calculate_real_free_space",
    "اسج_كلي_كمد_تشيك": "asg.cli.cmd_check",
    "اسج_كلي_كمد_ستاتوس": "asg.cli.cmd_status",
    "اسج_كلي_كمد_سكروب": "asg.cli.cmd_scrub",
    "اسج_كلي_كمد_سنابشوت": "asg.cli.cmd_snapshot",
    "اسج_كلي_كمد_كاباسيتي": "asg.cli.cmd_capacity",
    "اسج_كلي_كمد_كلينوب": "asg.cli.cmd_cleanup",
    "اسج_كلي_مين": "asg.cli.main",
    "اسج_نوتيفير_سيند": "asg.notifier.send",
    "اسج_ينتيجريتي_مونيتور_برينت_ستاتوس": "asg.integrity_monitor.print_status",
    "اسج_ينتيجريتي_مونيتور_تشيك_ينتيجريتي": "asg.integrity_monitor.check_integrity",
}

ALDERTECH_ASG_CONSTS = {
}

IMPORT_MODULES = ['asg', 'asg.capacity_engine', 'asg.cli', 'asg.config', 'asg.integrity_monitor', 'asg.notifier', 'asg.pool_validator', 'asg.scrub_controller', 'asg.snapshot_bridge']
IMPORT_CHECK = r"(?<![\w.])(?:asg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALDERTECH_ASG_HELP = [
    "# aldertech_asg - مكتبة asg للغة APL",
]

_ALDERTECH_ASG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aldertech_asg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALDERTECH_ASG_CONSTS:
        return ALDERTECH_ASG_CONSTS[word]
    if word in ALDERTECH_ASG_FUNCS:
        return ALDERTECH_ASG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALDERTECH_ASG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALDERTECH_ASG_TOKEN.sub(_aldertech_asg_replace, text)
