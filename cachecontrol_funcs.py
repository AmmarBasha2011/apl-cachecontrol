"""مولّد تلقائياً — مكتبة cachecontrol لـ APL.

تخزين مؤقت لـ HTTP.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cachecontrol، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CACHECONTROL_FUNCS = {
    "كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير": "cachecontrol.adapter.CacheControlAdapter",
    "كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_أغلق": "cachecontrol.adapter.CacheControlAdapter.close",
    "كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_بويلد_ريسبونس": "cachecontrol.adapter.CacheControlAdapter.build_response",
    "كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_سيند": "cachecontrol.adapter.CacheControlAdapter.send",
    "كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة": "cachecontrol.cache.BaseCache",
    "كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_أغلق": "cachecontrol.cache.BaseCache.close",
    "كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_احذف": "cachecontrol.cache.BaseCache.delete",
    "كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_جلب": "cachecontrol.cache.BaseCache.get",
    "كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_ضبط": "cachecontrol.cache.BaseCache.set",
    "كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة": "cachecontrol.cache.SeparateBodyBaseCache",
    "كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة_جلب_بودي": "cachecontrol.cache.SeparateBodyBaseCache.get_body",
    "كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة_ضبط_بودي": "cachecontrol.cache.SeparateBodyBaseCache.set_body",
    "كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة": "cachecontrol.cache.DictCache",
    "كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_احذف": "cachecontrol.cache.DictCache.delete",
    "كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_جلب": "cachecontrol.cache.DictCache.get",
    "كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_ضبط": "cachecontrol.cache.DictCache.set",
    "كاش_كنترول_سيرياليز_سيرياليزير": "cachecontrol.serialize.Serializer",
    "كاش_كنترول_سيرياليز_سيرياليزير_بريبار_ريسبونس": "cachecontrol.serialize.Serializer.prepare_response",
    "كاش_كنترول_سيرياليز_سيرياليزير_دومبس": "cachecontrol.serialize.Serializer.dumps",
    "كاش_كنترول_سيرياليز_سيرياليزير_سيرياليز": "cachecontrol.serialize.Serializer.serialize",
    "كاش_كنترول_سيرياليز_سيرياليزير_لودس": "cachecontrol.serialize.Serializer.loads",
    "كاش_كنترول_غلاف_ذاكرة_مؤقتة_كونترول": "cachecontrol.wrapper.CacheControl",
    "كاش_كنترول_فيليورابير_رد_نداء_ملف_غلاف": "cachecontrol.filewrapper.CallbackFileWrapper",
    "كاش_كنترول_فيليورابير_رد_نداء_ملف_غلاف_اقرأ": "cachecontrol.filewrapper.CallbackFileWrapper.read",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة": "cachecontrol.caches.redis_cache.RedisCache",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_أغلق": "cachecontrol.caches.redis_cache.RedisCache.close",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_احذف": "cachecontrol.caches.redis_cache.RedisCache.delete",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_امسح": "cachecontrol.caches.redis_cache.RedisCache.clear",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_جلب": "cachecontrol.caches.redis_cache.RedisCache.get",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ضبط": "cachecontrol.caches.redis_cache.RedisCache.set",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة": "cachecontrol.caches.file_cache.SeparateBodyFileCache",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_احذف": "cachecontrol.caches.file_cache.SeparateBodyFileCache.delete",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_جلب_بودي": "cachecontrol.caches.file_cache.SeparateBodyFileCache.get_body",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_ضبط_بودي": "cachecontrol.caches.file_cache.SeparateBodyFileCache.set_body",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة": "cachecontrol.caches.file_cache.FileCache",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة_احذف": "cachecontrol.caches.file_cache.FileCache.delete",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ورل_إلى_ملف_مسار": "cachecontrol.caches.file_cache.url_to_file_path",
    "كاش_كنترول_كونترولير_بارس_وري": "cachecontrol.controller.parse_uri",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير": "cachecontrol.controller.CacheController",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_بارس_ذاكرة_مؤقتة_كونترول": "cachecontrol.controller.CacheController.parse_cache_control",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_حدّث_مخزّن_ريسبونس": "cachecontrol.controller.CacheController.update_cached_response",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_ذاكرة_مؤقتة_ريسبونس": "cachecontrol.controller.CacheController.cache_response",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_ذاكرة_مؤقتة_ورل": "cachecontrol.controller.CacheController.cache_url",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_كونديتيونال_هيديرس": "cachecontrol.controller.CacheController.conditional_headers",
    "كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_مخزّن_ريكويست": "cachecontrol.controller.CacheController.cached_request",
    "كاش_كنترول_هيوريستيكس_آخر_موديفيد": "cachecontrol.heuristics.LastModified",
    "كاش_كنترول_هيوريستيكس_آخر_موديفيد_حدّث_هيديرس": "cachecontrol.heuristics.LastModified.update_headers",
    "كاش_كنترول_هيوريستيكس_آخر_موديفيد_وارنينج": "cachecontrol.heuristics.LastModified.warning",
    "كاش_كنترول_هيوريستيكس_أساس_هيوريستيك": "cachecontrol.heuristics.BaseHeuristic",
    "كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_ابلي": "cachecontrol.heuristics.BaseHeuristic.apply",
    "كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_حدّث_هيديرس": "cachecontrol.heuristics.BaseHeuristic.update_headers",
    "كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_وارنينج": "cachecontrol.heuristics.BaseHeuristic.warning",
    "كاش_كنترول_هيوريستيكس_انتهاء_بعد": "cachecontrol.heuristics.expire_after",
    "كاش_كنترول_هيوريستيكس_تاريخ_ووقت_إلى_هيدير": "cachecontrol.heuristics.datetime_to_header",
    "كاش_كنترول_هيوريستيكس_واحد_يوم_ذاكرة_مؤقتة": "cachecontrol.heuristics.OneDayCache",
    "كاش_كنترول_هيوريستيكس_واحد_يوم_ذاكرة_مؤقتة_حدّث_هيديرس": "cachecontrol.heuristics.OneDayCache.update_headers",
    "كاش_كنترول_هيوريستيكس_ينتهي_بعد": "cachecontrol.heuristics.ExpiresAfter",
    "كاش_كنترول_هيوريستيكس_ينتهي_بعد_حدّث_هيديرس": "cachecontrol.heuristics.ExpiresAfter.update_headers",
    "كاش_كنترول_هيوريستيكس_ينتهي_بعد_وارنينج": "cachecontrol.heuristics.ExpiresAfter.warning",
}

CACHECONTROL_CONSTS = {
    "كاش_كنترول_ادابتير_TYPE_تشيكينج": "cachecontrol.adapter.TYPE_CHECKING",
    "كاش_كنترول_ذاكرة_مؤقتة_TYPE_تشيكينج": "cachecontrol.cache.TYPE_CHECKING",
    "كاش_كنترول_سيرياليز_TYPE_تشيكينج": "cachecontrol.serialize.TYPE_CHECKING",
    "كاش_كنترول_غلاف_TYPE_تشيكينج": "cachecontrol.wrapper.TYPE_CHECKING",
    "كاش_كنترول_فيليورابير_TYPE_تشيكينج": "cachecontrol.filewrapper.TYPE_CHECKING",
    "كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_TYPE_تشيكينج": "cachecontrol.caches.redis_cache.TYPE_CHECKING",
    "كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_TYPE_تشيكينج": "cachecontrol.caches.file_cache.TYPE_CHECKING",
    "كاش_كنترول_كونترولير_TYPE_تشيكينج": "cachecontrol.controller.TYPE_CHECKING",
    "كاش_كنترول_هيوريستيكس_TIME_FMT": "cachecontrol.heuristics.TIME_FMT",
    "كاش_كنترول_هيوريستيكس_TYPE_تشيكينج": "cachecontrol.heuristics.TYPE_CHECKING",
}

IMPORT_MODULES = ['cachecontrol', 'cachecontrol.adapter', 'cachecontrol.cache', 'cachecontrol.caches.file_cache', 'cachecontrol.caches.redis_cache', 'cachecontrol.controller', 'cachecontrol.filewrapper', 'cachecontrol.heuristics', 'cachecontrol.serialize', 'cachecontrol.wrapper']
IMPORT_CHECK = r"(?<![\w.])(?:cachecontrol)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CACHECONTROL_HELP = [
    "# cachecontrol - تخزين مؤقت لـ HTTP",
]

_CACHECONTROL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cachecontrol_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CACHECONTROL_CONSTS:
        return CACHECONTROL_CONSTS[word]
    if word in CACHECONTROL_FUNCS:
        return CACHECONTROL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CACHECONTROL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CACHECONTROL_TOKEN.sub(_cachecontrol_replace, text)
