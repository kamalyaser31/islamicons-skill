# مهارة الأيقونات الإسلامية (`islamicons`)

مهارة وكيل ذكاء اصطناعي (Agent Skill) مبنية وفق معيار [agentskills.io](https://agentskills.io) للوكلاء مثل Claude Code وGemini CLI وAntigravity، تمكّن الوكيل من البحث في مكتبة [nureddinhaji/islamicons](https://github.com/nureddinhaji/islamicons) واستخراج أيقونات SVG مضبوطةً على معيار العرض (`stroke-width="1.5"` و`overflow="visible"`) مع بيانها العربي والإنجليزي وإرشادات الوصولية، وذلك عند بناء صفحات الويب والأدوات التفاعلية والعروض والتطبيقات.

> **تنبيه مهم:** هذه المهارة لا تُضمّن ملفات الأيقونات داخلها؛ بل تقرؤها من حزمة `@islamicons/svg` الرسمية (رخصة MIT، 276 أيقونة في 15 تصنيفاً). والحزمة بلا أوصاف، فالبحث في الأسماء والعناوين والوسوم.

---

## كيف تعمل المهارة؟

1. **الاكتشاف التلقائي (Discovery):** يقرأ الوكيل ترويسة [SKILL.md](SKILL.md) عند بدء الجلسة ليعرف اختصاص المهارة ومتى يستدعيها.
2. **التفعيل والبحث (Search):** متى احتاج الوكيل إلى أيقونة إسلامية في واجهة أو درس أو صفحة ويب، استدعى السكربت المرفق للبحث بالعربية أو الإنجليزية (مع تطبيع الهمزات والتشكيل و«ال») أو لتصفح التصنيفات.
3. **الاستخراج المهيَّأ (Framing):** يعيد السكربت ملف SVG بسُمك `1.5` كما في الحزمة. ومتى طُلب سُمك آخر، كـ`1.4` لحجم `16px`، أعاد تحجيم الرسم حول المركز `(12, 12)` بمعادلة `frame.js` الأصلية، مع `currentColor` ليتبع لون النص.
4. **الوصولية (Accessibility):** يذكّر دستور المهارة الوكيلَ بإضافة `aria-hidden="true"` للأيقونة المرفقة بنص، و`role="img"` مع `aria-label` للأيقونة القائمة وحدها.

---

## المتطلبات

- Python 3.10 أو أحدث (المكتبة القياسية وحدها، بلا اعتماديات خارجية).
- حزمة [`@islamicons/svg`](https://www.npmjs.com/package/@islamicons/svg)، وتثبيتها مشروح أدناه.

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

### 3. تثبيت حزمة الأيقونات

إن كان مشروعك يستعمل npm فثبّتها فيه، ويجدها السكربت متى شُغّل من مجلد المشروع:

```bash
npm install @islamicons/svg
```

وإلا فثبّتها مرة واحدة في مجلد المهارة نفسه، فتعمل من أي مكان:

```bash
npm install --no-save --prefix ".claude/skills/islamicons" @islamicons/svg
```

ولتحديث الأيقونات أعد الأمر مع `@islamicons/svg@latest`.

---

## بنية المهارة

- [SKILL.md](SKILL.md): تعليمات الوكيل، ومواضع الاستدعاء، وقواعد السُمك والوصولية.
- [references/islamicons.md](references/islamicons.md): مرجع التصنيفات الخمسة عشر وأعدادها وأمثلتها، وقواعد العرض، وحزم npm الرسمية.
- `scripts/islamicons.py`: أداة البحث والاستخراج (`--categories`، `--category`، `--search`، `--get`، مع `--stroke` و`--size` و`--color` و`--only` و`--json`).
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
