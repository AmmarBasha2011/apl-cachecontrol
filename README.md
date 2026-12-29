Last updated: 2026-12-01

# مكتبة cachecontrol للغة APL

تخزين مؤقت لـ HTTP. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cachecontrol`.

## التثبيت

```
عمار مكتبة تحميل cachecontrol
```

أو من داخل مشروعك:

```apl
استورد cachecontrol
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cachecontrol`، فلازم تكون متسطبة:

```
pip install cachecontrol
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 59، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير` | `cachecontrol.adapter.CacheControlAdapter` | دالة |
| `كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_أغلق` | `cachecontrol.adapter.CacheControlAdapter.close` | دالة |
| `كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_بويلد_ريسبونس` | `cachecontrol.adapter.CacheControlAdapter.build_response` | دالة |
| `كاش_كنترول_ادابتير_ذاكرة_مؤقتة_كونترول_ادابتير_سيند` | `cachecontrol.adapter.CacheControlAdapter.send` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة` | `cachecontrol.cache.BaseCache` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_أغلق` | `cachecontrol.cache.BaseCache.close` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_احذف` | `cachecontrol.cache.BaseCache.delete` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_جلب` | `cachecontrol.cache.BaseCache.get` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_ضبط` | `cachecontrol.cache.BaseCache.set` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة` | `cachecontrol.cache.SeparateBodyBaseCache` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة_جلب_بودي` | `cachecontrol.cache.SeparateBodyBaseCache.get_body` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_سيبارات_بودي_أساس_ذاكرة_مؤقتة_ضبط_بودي` | `cachecontrol.cache.SeparateBodyBaseCache.set_body` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة` | `cachecontrol.cache.DictCache` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_احذف` | `cachecontrol.cache.DictCache.delete` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_جلب` | `cachecontrol.cache.DictCache.get` | دالة |
| `كاش_كنترول_ذاكرة_مؤقتة_قاموس_ذاكرة_مؤقتة_ضبط` | `cachecontrol.cache.DictCache.set` | دالة |
| `كاش_كنترول_سيرياليز_سيرياليزير` | `cachecontrol.serialize.Serializer` | دالة |
| `كاش_كنترول_سيرياليز_سيرياليزير_بريبار_ريسبونس` | `cachecontrol.serialize.Serializer.prepare_response` | دالة |
| `كاش_كنترول_سيرياليز_سيرياليزير_دومبس` | `cachecontrol.serialize.Serializer.dumps` | دالة |
| `كاش_كنترول_سيرياليز_سيرياليزير_سيرياليز` | `cachecontrol.serialize.Serializer.serialize` | دالة |
| `كاش_كنترول_سيرياليز_سيرياليزير_لودس` | `cachecontrol.serialize.Serializer.loads` | دالة |
| `كاش_كنترول_غلاف_ذاكرة_مؤقتة_كونترول` | `cachecontrol.wrapper.CacheControl` | دالة |
| `كاش_كنترول_فيليورابير_رد_نداء_ملف_غلاف` | `cachecontrol.filewrapper.CallbackFileWrapper` | دالة |
| `كاش_كنترول_فيليورابير_رد_نداء_ملف_غلاف_اقرأ` | `cachecontrol.filewrapper.CallbackFileWrapper.read` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة` | `cachecontrol.caches.redis_cache.RedisCache` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_أغلق` | `cachecontrol.caches.redis_cache.RedisCache.close` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_احذف` | `cachecontrol.caches.redis_cache.RedisCache.delete` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_امسح` | `cachecontrol.caches.redis_cache.RedisCache.clear` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_جلب` | `cachecontrol.caches.redis_cache.RedisCache.get` | دالة |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_ريديس_ذاكرة_مؤقتة_ضبط` | `cachecontrol.caches.redis_cache.RedisCache.set` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة` | `cachecontrol.caches.file_cache.SeparateBodyFileCache` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_احذف` | `cachecontrol.caches.file_cache.SeparateBodyFileCache.delete` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_جلب_بودي` | `cachecontrol.caches.file_cache.SeparateBodyFileCache.get_body` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_سيبارات_بودي_ملف_ذاكرة_مؤقتة_ضبط_بودي` | `cachecontrol.caches.file_cache.SeparateBodyFileCache.set_body` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة` | `cachecontrol.caches.file_cache.FileCache` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ملف_ذاكرة_مؤقتة_احذف` | `cachecontrol.caches.file_cache.FileCache.delete` | دالة |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_ورل_إلى_ملف_مسار` | `cachecontrol.caches.file_cache.url_to_file_path` | دالة |
| `كاش_كنترول_كونترولير_بارس_وري` | `cachecontrol.controller.parse_uri` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير` | `cachecontrol.controller.CacheController` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_بارس_ذاكرة_مؤقتة_كونترول` | `cachecontrol.controller.CacheController.parse_cache_control` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_حدّث_مخزّن_ريسبونس` | `cachecontrol.controller.CacheController.update_cached_response` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_ذاكرة_مؤقتة_ريسبونس` | `cachecontrol.controller.CacheController.cache_response` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_ذاكرة_مؤقتة_ورل` | `cachecontrol.controller.CacheController.cache_url` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_كونديتيونال_هيديرس` | `cachecontrol.controller.CacheController.conditional_headers` | دالة |
| `كاش_كنترول_كونترولير_ذاكرة_مؤقتة_كونترولير_مخزّن_ريكويست` | `cachecontrol.controller.CacheController.cached_request` | دالة |
| `كاش_كنترول_هيوريستيكس_آخر_موديفيد` | `cachecontrol.heuristics.LastModified` | دالة |
| `كاش_كنترول_هيوريستيكس_آخر_موديفيد_حدّث_هيديرس` | `cachecontrol.heuristics.LastModified.update_headers` | دالة |
| `كاش_كنترول_هيوريستيكس_آخر_موديفيد_وارنينج` | `cachecontrol.heuristics.LastModified.warning` | دالة |
| `كاش_كنترول_هيوريستيكس_أساس_هيوريستيك` | `cachecontrol.heuristics.BaseHeuristic` | دالة |
| `كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_ابلي` | `cachecontrol.heuristics.BaseHeuristic.apply` | دالة |
| `كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_حدّث_هيديرس` | `cachecontrol.heuristics.BaseHeuristic.update_headers` | دالة |
| `كاش_كنترول_هيوريستيكس_أساس_هيوريستيك_وارنينج` | `cachecontrol.heuristics.BaseHeuristic.warning` | دالة |
| `كاش_كنترول_هيوريستيكس_انتهاء_بعد` | `cachecontrol.heuristics.expire_after` | دالة |
| `كاش_كنترول_هيوريستيكس_تاريخ_ووقت_إلى_هيدير` | `cachecontrol.heuristics.datetime_to_header` | دالة |
| `كاش_كنترول_هيوريستيكس_واحد_يوم_ذاكرة_مؤقتة` | `cachecontrol.heuristics.OneDayCache` | دالة |
| `كاش_كنترول_هيوريستيكس_واحد_يوم_ذاكرة_مؤقتة_حدّث_هيديرس` | `cachecontrol.heuristics.OneDayCache.update_headers` | دالة |
| `كاش_كنترول_هيوريستيكس_ينتهي_بعد` | `cachecontrol.heuristics.ExpiresAfter` | دالة |
| `كاش_كنترول_هيوريستيكس_ينتهي_بعد_حدّث_هيديرس` | `cachecontrol.heuristics.ExpiresAfter.update_headers` | دالة |
| `كاش_كنترول_هيوريستيكس_ينتهي_بعد_وارنينج` | `cachecontrol.heuristics.ExpiresAfter.warning` | دالة |
| `كاش_كنترول_ادابتير_TYPE_تشيكينج` | `cachecontrol.adapter.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_ذاكرة_مؤقتة_TYPE_تشيكينج` | `cachecontrol.cache.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_سيرياليز_TYPE_تشيكينج` | `cachecontrol.serialize.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_غلاف_TYPE_تشيكينج` | `cachecontrol.wrapper.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_فيليورابير_TYPE_تشيكينج` | `cachecontrol.filewrapper.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_كاتشيس_ريديس_ذاكرة_مؤقتة_TYPE_تشيكينج` | `cachecontrol.caches.redis_cache.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_كاتشيس_ملف_ذاكرة_مؤقتة_TYPE_تشيكينج` | `cachecontrol.caches.file_cache.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_كونترولير_TYPE_تشيكينج` | `cachecontrol.controller.TYPE_CHECKING` | ثابت |
| `كاش_كنترول_هيوريستيكس_TIME_FMT` | `cachecontrol.heuristics.TIME_FMT` | ثابت |
| `كاش_كنترول_هيوريستيكس_TYPE_تشيكينج` | `cachecontrol.heuristics.TYPE_CHECKING` | ثابت |
