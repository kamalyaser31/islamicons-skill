# مهارة الأيقونات الإسلامية (`islamicons`)

مهارة وكيل ذكاء اصطناعي (Agent Skill) مبنية وفق معيار [agentskills.io](https://agentskills.io) للوكلاء مثل Claude Code وGemini CLI وAntigravity، تمكّن الوكيل من البحث في مكتبة [nureddinhaji/islamicons](https://github.com/nureddinhaji/islamicons) واستخراج أيقونات SVG مضبوطةً على معيار العرض (`stroke-width="1.5"` و`overflow="visible"`) مع بيانها العربي والإنجليزي وإرشادات الوصولية، وذلك عند بناء صفحات الويب والأدوات التفاعلية والعروض والتطبيقات.

> **تنبيه مهم:** هذه المهارة لا تُضمّن ملفات الأيقونات داخلها؛ بل تقرؤها من نسخة محلية من مستودع `nureddinhaji/islamicons`، أو من حزمة `@islamicons/svg` المثبتة في مشروعك (رخصة MIT، 276 أيقونة في 15 تصنيفاً).

---

## كيف تعمل المهارة؟

1. **الاكتشاف التلقائي (Discovery):** يقرأ الوكيل ترويسة [SKILL.md](SKILL.md) عند بدء الجلسة ليعرف اختصاص المهارة ومتى يستدعيها.
2. **التفعيل والبحث (Search):** متى احتاج الوكيل إلى أيقونة إسلامية في واجهة أو درس أو صفحة ويب، استدعى السكربت المرفق للبحث بالعربية أو الإنجليزية (مع تطبيع الهمزات والتشكيل و«ال») أو لتصفح التصنيفات.
3. **الاستخراج المهيَّأ (Framing):** يعيد السكربت ملف SVG مُحجَّماً حول المركز `(12, 12)` وفق معادلة `frame.js` الأصلية بسُمك `1.5` (أو `1.4` لحجم `16px`) ليُدرَج مباشرةً بلا قصّ في الحواف، مع `currentColor` ليتبع لون النص.
4. **الوصولية (Accessibility):** يذكّر دستور المهارة الوكيلَ بإضافة `aria-hidden="true"` للأيقونة المرفقة بنص، و`role="img"` مع `aria-label` للأيقونة القائمة وحدها.

---

## المتطلبات

- Python 3.10 أو أحدث (المكتبة القياسية وحدها، بلا اعتماديات خارجية).
- أحد مصدرين للأيقونات:

**حزمة npm:** إن كانت `@islamicons/svg` مثبتة في مشروعك وجدها السكربت وحده متى شُغّل من مجلد المشروع، بلا إعداد:

```bash
npm install @islamicons/svg
```

**أو نسخة من المستودع**، ولها الأولوية إذا ضُبط مسارها:

```bash
git clone --depth 1 https://github.com/nureddinhaji/islamicons.git
```

والبحث في النسخة المستنسخة أوسع، لأن حزمة npm خالية من أوصاف الأيقونات، فيبحث السكربت فيها في الأسماء والعناوين والوسوم وحدها، وينبّه إلى ذلك إذا لم يجد نتيجة. وخيار `--raw` يحتاج إلى النسخة المستنسخة كذلك.

---

## التثبيت والإعداد

### 1. عبر أداة Skills CLI

```bash
npx skills add kamalyaser31/islamicons-skill
# أو للتثبيت العام على مستوى النظام:
npx skills add kamalyaser31/islamicons-skill -g
```

### 2. التثبيت اليدوي

انسخ مجلد المهارة إلى مسار المهارات في وكيلك:

```text
.agents/skills/islamicons/
# أو
.claude/skills/islamicons/
```

### 3. تحديد مسار النسخة المستنسخة

من اكتفى بحزمة npm فلا يحتاج إلى هذه الخطوة. ومن استنسخ المستودع فلينسخ [config.example.ini](config.example.ini) إلى `config.local.ini` (مُستثنى من Git) وليكتب فيه مسارها، أو ليمرّر المسار عبر المتغير البيئي `ISLAMICONS_DIR`.

---

## بنية المهارة

- [SKILL.md](SKILL.md): تعليمات الوكيل، ومواضع الاستدعاء، وقواعد السُمك والوصولية.
- [references/islamicons.md](references/islamicons.md): مرجع التصنيفات الخمسة عشر وأعدادها وأمثلتها، وقواعد العرض، وحزم npm الرسمية.
- `scripts/islamicons.py`: أداة البحث والاستخراج (`--categories`، `--category`، `--search`، `--get`، مع `--raw` و`--stroke` و`--size` و`--color` و`--only` و`--json`).
- [config.example.ini](config.example.ini): قالب ضبط مسار المستودع المحلي.
- [CHANGELOG.md](CHANGELOG.md): سجل التغييرات التراكمي.
- `requirements.txt`: بيان خلو المشروع من الاعتماديات الخارجية.

---

## المساهمة

تُقبل البلاغات وطلبات التحسين عبر صفحة القضايا (Issues) أو طلبات الدمج (Pull Requests) في المستودع. أما إضافة أيقونات جديدة أو تصحيح رسومها فمحلهما المستودع الأصلي [nureddinhaji/islamicons](https://github.com/nureddinhaji/islamicons).

ولأيقونات المشروع الأصلي رخصة MIT مستقلة؛ راجع `LICENSE` داخل مستودعه عند التوزيع، ولاحظ أن أيقونات واجهة موقعه (Tabler Icons) ومكوناته (shadcn-svelte) ليستا جزءاً من المكتبة.

---

## بيانات المطور (Developer Details)

- **المطور:** كمال ياسر (Kamal Yaser)
- **البريد الإلكتروني:** [kamalyaser31@gmail.com](mailto:kamalyaser31@gmail.com)
- **تيليجرام:** [@kamalyaser31](https://t.me/kamalyaser31)

---

## رخصة الاستخدام (License)

يخضع هذا المشروع لشروط رخصة MIT License مفتوحة المصدر.
