# مرجع مكتبة الأيقونات الإسلامية (Islamicons)

مكتبة أيقونات إسلامية مفتوحة المصدر (رخصة `MIT`، © 2026 Nureddin Haji)، مرسومة بمعيار واحد على شبكة `24×24`، كل أيقونة ملف `SVG` مستقل مع بيانها العربي والإنجليزي.

- **المستودع الرسمي:** https://github.com/nureddinhaji/islamicons
- **الموقع التفاعلي:** https://islamicons.org (عربي) و https://islamicons.org/en (إنجليزي)
- **النسخة المستنسخة:** تُستنسخ في أي مجلد (`git clone --depth 1 https://github.com/nureddinhaji/islamicons.git`) وتُحدَّد في `config.local.ini` أو المتغير البيئي `ISLAMICONS_DIR` أو الراية `--repo` (للقراءة فحسب؛ لا يُعدَّل داخلها). وإن لم تُضبط قرأ السكربت حزمة `@islamicons/svg` المثبتة في المشروع.
- **دليل المهارة:** [SKILL.md](../SKILL.md) (تشغيل: `python scripts/islamicons.py ...`)
- **MCP:** لا يوجد لها خادم MCP رسمي، ولا حاجة إلى بنائه لأنها 276 ملف SVG ساكناً (~1.25 MB) يكفيها البحث المحلي بالسكربت.

## الإحصاء والتصنيفات (276 أيقونة في 15 تصنيفاً)

| المعرّف (`id`) | التصنيف | التصنيف الإنجليزي | العدد | أمثلة من الأسماء |
| --- | --- | --- | ---: | --- |
| `sacred-names` | الله ورسوله ﷺ | Allah and His Messenger ﷺ | 3 | `allah`, `muhammad`, `salawat` |
| `quran` | القرآن الكريم | Quran | 53 | `quran`, `quran-open`, `rehal`, `surah`, `ayah`, `tajweed`, `tafsir`, `hifz`, `mutashabihat`, `tadabbur` |
| `knowledge` | السنة والعلم | Sunnah and knowledge | 42 | `hadith`, `isnad`, `scholar`, `halaqah`, `aqidah`, `fiqh`, `fatwa`, `seerah` |
| `worship` | الإسلام والإيمان | Islam and iman | 7 | `pillars-of-islam`, `pillars-of-iman`, `tawhid`, `tazkiyah` |
| `purity` | الطهارة | Purification | 8 | `wudu`, `ewer`, `miswak`, `ghusl`, `tayammum` |
| `prayer` | الصلاة | Prayer | 17 | `adhan`, `adhan-off`, `prayer-mat`, `qiyam`, `ruku`, `sujud`, `khutbah` |
| `direction` | المواقيت والقبلة | Prayer times and qibla | 16 | `prayer-times`, `fajr`, `dhuhr`, `asr`, `maghrib`, `isha`, `qibla-compass` |
| `dhikr` | الذكر والدعاء | Dhikr and dua | 23 | `dua`, `adhkar-morning`, `adhkar-evening`, `ruqyah`, `prayer-beads`, `tasbih-counter` |
| `charity` | الزكاة والصدقة | Zakat and sadaqah | 14 | `zakat`, `zakat-al-fitr`, `fidyah`, `orphan-sponsorship`, `waqf`, `udhiyah` |
| `calendar` | رمضان والتقويم | Ramadan and calendar | 28 | `crescent`, `hijri-calendar`, `jumaa`, `ramadan`, `lantern`, `suhur`, `iftar`, `itikaf` |
| `hajj` | الحج والعمرة | Hajj and umrah | 22 | `kaaba`, `umrah`, `hajj`, `ihram`, `talbiyah`, `tawaf`, `sai`, `zamzam` |
| `halal` | الحلال والحرام | Halal and haram | 10 | `halal`, `halal-scan`, `haram`, `mushbooh`, `riba`, `riba-off` |
| `architecture` | العمارة | Architecture | 15 | `mosque`, `dome`, `minaret`, `mihrab`, `minbar`, `masjid-al-haram`, `al-aqsa-mosque` |
| `family` | الأسرة والمجتمع | Family and community | 10 | `family`, `nikah`, `user-beard`, `user-hijab`, `hijab`, `handshake` |
| `reading` | أدوات القراءة | Reading tools | 8 | `font-size`, `font-increase`, `font-decrease`, `diacritics`, `diacritics-off` |

## قواعد العرض والوصولية

1. **السمك والإطار (مهم عند النسخ من `icons/`):**
   - الملفات الخام في `icons/<name>.svg` مرسومة بسُمك `2` داخل حدود `2..22`.
   - الصيغة المعروضة والمُصدَّرة من المكتبة تُضبط بسُمك `1.5` (ولحجم `16px` يُستعمل `1.4`) مع تحجيم حول المركز `(12, 12)` بالمعادلة: `scale = 1.1 - stroke_width / 20` (أي `1.025` عند `1.5`)، وسمة `overflow="visible"`.
   - سكربت المهارة `scripts/islamicons.py --get <name>` يطبّق هذه المعادلة افتراضياً ليُخرج SVG جاهزاً للنسخ المباشر، ومع `--raw` يعيد الملف الخام.
2. **اللون:** تأخذ الأيقونة لون النص المحيط (`currentColor`)؛ وعند التصدير لملف مستقل يُستبدل `currentColor` باللون المطلوب (`--color`).
3. **قارئات الشاشة والوصولية:**
   - متى كان بجانب الأيقونة نصٌّ يغني عنها فضع `aria-hidden="true"`.
   - متى قامت الأيقونة وحدها مقام المعنى فضع `role="img"` مع `aria-label` واضح (بالعربية أو بلغة الواجهة).

## حزم npm (للمشاريع المبنية بـ JS/TS)

- `@islamicons/svg`: ملفات SVG الجاهزة بسُمك `1.5`، والعناوين والتصنيفات والوسوم بالعربية والإنجليزية بلا أوصاف. ويقرؤها سكربت المهارة ولا يعيد تحجيمها.
- `@islamicons/react`: مكونات React (بأسماء PascalCase، وتدعم Server Components).
- `@islamicons/svelte`: مكونات Svelte 5.
- `@islamicons/vue`: مكونات Vue 3.

> تنبيه: أسماء الأيقونات ومساراتها ثابتة لا تتغير ولا تُحذف إلا في إصدار رئيسي جديد.
> ورموز واجهة الموقع (Tabler Icons) ومكوناته (shadcn-svelte) ليستا جزءاً من حزمة الأيقونات.
