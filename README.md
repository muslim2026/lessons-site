# lessons-site

> ## ⚠️ هذا المستودع فيه موقعان مختلفان: «موقع الدروس» و«موقع عثمان الثاني»
> (Two different sites live in this repo. Do not confuse them. Site 3 is a separate repo: [dars-sawti](https://github.com/muslim2026/dars-sawti).)
>
> أسماء المواقع الثلاثة كما حدّدها عثمان (رسالة صوتية تيليغرام 76351290، 2026-12-07). هذه الأسماء هي المعتمدة عند أي طلب: **كل عمل يُنفَّذ على الموقع الذي سمّاه، ولا يُعدَّل موقع آخر.**
>
> ### الموقع 1: «موقع الدروس»
> - هو الموقع الأصلي، بتصميمه الجميل، **بلا صوت**.
> - مكانه: جذر هذا المستودع. الرابط: https://muslim2026.github.io/lessons-site/ ، وملف `index.html` في الجذر يحوّل إلى أحدث إصدار.
> - ملفاته: `1-lessons_vNN.html` (الأحدث الآن `1-lessons_v59.html`) ومعها الملفات القديمة `lessons_vN.html` و`2-lessons_*` وما شابهها. كل إصدار يبقى محفوظًا ولا يُستبدل.
>
> ### الموقع 2: «موقع عثمان الثاني»
> - هو الموقع الذي أُنشئ ليكون **القراءة فيه جزءًا جزءًا (قسمًا قسمًا)** مع قاعدة القراءة، فيه **اختبارات**، وفيه **صوت لكل قسم**.
> - هو **آخر موقع جرى تعديله** في الأيام الأخيرة. وقد نفّذ فعليًا فكرة الموقع 3 (قراءة الدرس كاملًا والمادة كاملة).
> - مكانه: **داخل هذا المستودع نفسه** (وليس في مستودع مستقل). الرابط: https://muslim2026.github.io/lessons-site/dars/ ، وملف `dars/index.html` يحوّل إلى أحدث إصدار.
> - ملفاته: `1-dars_vNN.html` (الأحدث الآن `1-dars_v19.html`) وأجزاؤها في `parts_v*/` ومسار التجميع في `.github/workflows/assemble_v*.yml`.
> - الصوت: مجلد `audio/`.
>
> ### الموقع 3: «موقع عثمان ثلاثة»
> - اسمه القديم «موقع الصوت». مستودعه المستقل: https://github.com/muslim2026/dars-sawti ، ورابطه https://muslim2026.github.io/dars-sawti/
> - فكرته الأساسية: **قراءة الدرس كاملًا والمادة كاملة (لا فقرات)**، وفيه **وضع مباشر (Live)** و**وضع ليلي**.
> - **متوقف جانبًا حاليًا: لا يُمسّ حتى يقول عثمان.**
>
> ### قاعدة منع الالتباس
> سبق أن طلب عثمان الموقع 3 فعُدِّل الموقع 2 بالخطأ. لذلك: «موقع عثمان ثلاثة» = مستودع `dars-sawti` فقط. أي تعديل على `1-dars_v*.html` أو `dars/` هو تعديل على «موقع عثمان الثاني». وأي تعديل على `1-lessons_v*.html` أو `index.html` الجذر هو تعديل على «موقع الدروس».
>
> | الاسم | الاسم القديم | المكان | الرابط | أحدث ملف |
> |---|---|---|---|---|
> | موقع الدروس (1) | موقع الدروس | جذر `lessons-site` | /lessons-site/ | `1-lessons_v59.html` |
> | موقع عثمان الثاني (2) | | `lessons-site/dars/` | /lessons-site/dars/ | `1-dars_v19.html` |
> | موقع عثمان ثلاثة (3) | موقع الصوت | مستودع `dars-sawti` | /dars-sawti/ | `1-index_v6.html` |

Offline study HTML files for the user's lessons. Every version is kept as its own commit, oldest to newest. Nothing is overwritten.

1. lessons_v3.html (kept, unchanged): version 3 of the six-subject platform (الصرف، العروض، المنطق، النقد، الأدب المغربي، الفرنسية), 294 questions in 53 parts, works offline.
2. received/file-df68f8d5.html: received file, as sent. Title: خلاصات ألفاظ غريب القرآن (glossary of rare Quran words, from النبأ to الطارق).
3. received/file-3a6b61f8.html: received file, as sent. Title: أمثال العرب والعجم من القرآن (parables in the Quran).

4. received/file-7ca8ee0a.html: received file, as sent. Title: شرح مادة التفسير اللغوي — الفصل الأول ومصادره ومسائل نافع بن الأزرق

5. lessons_v4.html: version 4 of the platform, now seven subjects. New seventh subject: التفسير اللغوي للقرآن (from received/file-7ca8ee0a.html, all 111 pages with every word kept, in the same reader as the other six), 87 questions in 12 parts with a reason for every option, and verification links T1-T7. The other six subjects are byte-identical to v3. Works offline.
6. lessons_v5.html: version 5 = v4 plus "المراقبة المستمرة" for the tafsir subject: the user picks a track (الأمثال الكامنة: 36 items, or غريب جزء عم: 100 items, both taken from the two received files with their words unchanged), the choice and the place where he stopped are remembered and can be changed; card types: verse shown with the tafsir hidden, typed answer with lenient matching (tashkeel, hamza forms, ya/alif maqsura, ta marbuta ignored) and a faint hint note under the box, and a pick-the-right-one card; missed items come back after a few cards. The other six subjects and the 111 tafsir lesson pages are unchanged. Works offline.
7. lessons_v6.html: version 6 = v5 plus display fixes in the shared reader of all seven subjects: zoom now scales only the lesson pages, so the side drawer and its close button stay usable at every zoom level; fixed content that was clipped or overflowing (cover stats grid, giant section headings, grid blowouts, grid-column spans, French index rows); floating badges are now in-flow so headings can never cover text under zoom. The tafsir index drawer is rebuilt from the file's own فهرس المحتوى (70 entries in 5 chapter groups with page ranges), organized like the other six subjects. المراقبة المستمرة reworked: a popup picks the track, a page then chooses اختبار or معاينة; the quiz runs items in order from start to end with missed items returning in a final review under a different question form each time, and typed answers carry a clear notice that lenient matching accepts any correct wording; معاينة offers an organized full-page browse resembling the original files (with their layout problems fixed) or one-verse-at-a-time browsing with previous/next and nothing hidden. Verified at 390px and 1280px at every zoom level the control allows (10 levels, all seven subjects, no anomalies). Works offline.

8. lessons_v8.html: version 8 = v7 plus final quizzes per subject. Each subject card on the home page has a new button "اختبارات المادة النهائية" that opens a menu in the same quiz window: one quiz per axis (محور), one comprehensive quiz for the subject (15-16 questions), and one extended comprehensive quiz that combines every axis and subject question (35-55 questions). 286 unique questions in total, taken from the final-quizzes set of lessons-teaching-bot (content/finals/), converted to the site's format with the option order shuffled once at build time (the source keeps the correct answer first). Each question shows the explanation on the correct option; the last score per quiz is remembered on the device. The in-lesson quizzes between parts, all lesson pages and المراقبة المستمرة are unchanged. Applied questions for the rule subjects (sarf, logic, arud, fr). Works offline.

Files in received/ are unchanged copies. Their place in the project is not decided yet.
