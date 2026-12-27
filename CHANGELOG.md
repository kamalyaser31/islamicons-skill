# Changelog

## 1.0.0 - 2026-12-27

- إطلاق المهارة مستقلةً وفق معيار `agentskills.io` مع سكربت `scripts/islamicons.py` للبحث والاستخراج من نسخة محلية من مستودع `nureddinhaji/islamicons`.
- تطبيق معادلة التحجيم والإطار (`frame.js`) تلقائياً بسُمك `1.5` مع `overflow="visible"`، ودعم تطبيع العربية في البحث.
- تضمين المرجع [references/islamicons.md](references/islamicons.md) بالتصنيفات الخمسة عشر وأعدادها وقواعد الوصولية.
- فصل إعداد المسار المحلي في `config.local.ini` (مُستثنى في `.gitignore`) مع قالب [config.example.ini](config.example.ini).
