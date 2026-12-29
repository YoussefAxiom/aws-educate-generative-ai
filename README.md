# AWS Educate Generative AI — tokenisation, prompts and retrieval in code

## English

**Course:** AWS Educate Introduction to Generative AI (training badge, Credly, 29 December 2026).

**What was built:** The course concepts turned into runnable pieces: a tokenizer, a prompt template with instruction/context/question sections, a cosine-similarity passage ranker that shows how context is selected before a model sees it, and a rough token counter for context-window checks.

**How to run it:**
```bash
python3 -m unittest -v
```

**What was tested:** 5 unit tests, all passing.

## العربية

**الكورس:** AWS Educate — Introduction to Generative AI (بادج تدريبي على Credly، ٢٩ ديسمبر ٢٠٢٦).

**اللي اتبني:** مفاهيم الكورس ككود شغال: tokenizer، قالب prompt بأقسام instruction/context/question، ترتيب المقاطع بالتشابه (cosine) اللي بيوضح إزاي السياق بيتختار قبل ما الموديل يشوفه، وعدّاد تقريبي للتوكنز.

**طريقة التشغيل:**
```bash
شغّل python3 -m unittest -v
```

**اللي اتجرب:** ٥ اختبارات، كلها ناجحة.
