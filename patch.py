#!/usr/bin/env python3
"""OBDII CrownVic patch: run from Redline source root after clone.
1) Disable update check on launch by default.
2) Arabic UI strings (exact quoted-string replacement only).
3) App name OBDII CrownVic.
"""
import pathlib, sys
ROOT = pathlib.Path.cwd()

TRANSLATIONS = {'Dashboard': 'لوحة العدادات', 'Live data': 'البيانات الحية', 'Diagnose': 'التشخيص', 'Logs': 'السجلات', 'More': 'المزيد', 'Connect': 'اتصال', 'Disconnect': 'قطع الاتصال', 'Connected': 'متصل', 'Not connected': 'غير متصل', 'Not connected · tap to connect': 'غير متصل · اضغط للاتصال', 'Cancel': 'إلغاء', 'Save': 'حفظ', 'Delete': 'حذف', 'Clear': 'مسح', 'Clear codes': 'مسح الأعطال', 'Clear trouble codes?': 'مسح أكواد الأعطال؟', 'Trouble codes': 'أكواد الأعطال', 'No trouble codes stored': 'لا أكواد أعطال مخزنة', 'No active faults': 'لا أعطال نشطة', 'Check engine light is on': 'لمبة فحص المحرك شغالة', 'Check engine light is off': 'لمبة فحص المحرك مطفأة', 'Settings': 'الإعدادات', 'Adapter': 'القطعة', 'Bluetooth': 'البلوتوث', 'Bluetooth LE': 'بلوتوث LE', 'Bluetooth is off.': 'البلوتوث مطفأ.', 'This device has no Bluetooth.': 'هذا الجهاز بلا بلوتوث.', 'Allow Bluetooth': 'السماح بالبلوتوث', 'Open Bluetooth settings': 'فتح إعدادات البلوتوث', 'Pair a new adapter': 'اقتران قطعة جديدة', 'Paired adapters': 'القطع المقترنة', 'No paired devices. Pair your adapter in Android Bluetooth settings first (PIN is usually 1234 or 0000).': 'لا أجهزة مقترنة. اقرن قطعتك من إعدادات بلوتوث أندرويد أولاً (الرمز عادة 1234 أو 0000).', 'Looking for BLE adapters…': 'البحث عن قطع BLE…', 'Connect over Wi-Fi': 'الاتصال عبر الواي فاي', 'Connection': 'الاتصال', 'Protocol': 'البروتوكول', 'Automatic': 'تلقائي', 'Auto': 'تلقائي', 'Reconnect automatically': 'إعادة اتصال تلقائية', 'Connect on launch': 'الاتصال عند الفتح', 'Reconnect to the last adapter when the app opens': 'إعادة الاتصال بآخر قطعة عند فتح التطبيق', 'Keep screen on while connected': 'إبقاء الشاشة شغالة أثناء الاتصال', 'Check for updates on launch': 'فحص التحديثات عند الفتح', 'Asks GitHub for the latest release when the app opens': 'يسأل GitHub عن أحدث إصدار عند فتح التطبيق', 'Check now': 'افحص الآن', 'Checking…': 'جارٍ الفحص…', 'Updates': 'التحديثات', 'Download': 'تنزيل', 'Download the latest APK': 'تنزيل أحدث APK', 'Later': 'لاحقاً', 'Never show again': 'لا تظهر مرة أخرى', 'Never show updates again': 'لا تظهر التحديثات مرة أخرى', 'Show a popup when an update is available': 'إظهار نافذة عند توفر تحديث', "You're on the latest version": 'أنت على أحدث إصدار', 'Release page': 'صفحة الإصدار', 'Releases': 'الإصدارات', 'About': 'حول', 'About Redline': 'حول التطبيق', 'Source code': 'الكود المصدري', 'Report a problem': 'الإبلاغ عن مشكلة', 'Support Redline': 'دعم المشروع', 'Donate on Ko-fi': 'تبرع عبر Ko-fi', 'Vehicles': 'السيارات', 'Vehicle & adapter': 'السيارة والقطعة', 'My car': 'سيارتي', 'New car': 'سيارة جديدة', 'Add vehicle': 'إضافة سيارة', 'Add a car…': 'إضافة سيارة…', 'Add this car': 'إضافة هذه السيارة', 'Choose car': 'اختيار السيارة', 'Choose a different car': 'اختيار سيارة أخرى', 'Choose from the list of cars': 'الاختيار من قائمة السيارات', 'All cars': 'كل السيارات', 'No car': 'لا سيارة', 'Edit vehicle': 'تعديل السيارة', 'Edit details': 'تعديل التفاصيل', 'Name': 'الاسم', 'Car': 'السيارة', 'Engine': 'المحرك', 'Gearbox': 'القير', 'Tank': 'الخزان', 'Tank (L)': 'الخزان (لتر)', 'Engine (L)': 'المحرك (لتر)', 'Weight (kg)': 'الوزن (كجم)', 'Weight with driver': 'الوزن مع السائق', 'Tyres': 'الإطارات', 'What year is it?': 'ما سنة الصنع؟', 'Which model?': 'ما الموديل؟', 'Who made it?': 'ما الشركة المصنعة؟', 'Which engine and gearbox?': 'ما المحرك والقير؟', "My car isn't listed": 'سيارتي غير مدرجة', 'Enter the details myself': 'إدخال التفاصيل بنفسي', 'Use these details': 'استخدام هذه التفاصيل', 'Copy from another car…': 'نسخ من سيارة أخرى…', 'Added. Fill in its details under More › Vehicles': 'أُضيفت. أكمل تفاصيلها من المزيد › السيارات', 'Which car was this drive in?': 'بأي سيارة كانت هذه الرحلة؟', 'Delete this drive?': 'حذف هذه الرحلة؟', 'The recording and its data will be removed from this phone.': 'سيُحذف التسجيل وبياناته من هذا الجوال.', "The logs are removed from this phone. This can't be undone.": 'تُحذف السجلات من هذا الجوال ولا يمكن التراجع.', 'No drives yet': 'لا رحلات بعد', 'Drives': 'الرحلات', 'Drive': 'قيادة', 'Trip': 'رحلة', 'Distance': 'المسافة', 'Duration': 'المدة', 'Top speed': 'أعلى سرعة', 'Time': 'الوقت', 'Recording': 'التسجيل', 'Recording this drive': 'جارٍ تسجيل هذه الرحلة', 'Record every drive': 'تسجيل كل رحلة', 'Recording is off. Turn it on in More › Settings.': 'التسجيل مطفأ. شغّله من المزيد › الإعدادات.', 'Saved when you disconnect': 'يُحفظ عند قطع الاتصال', 'Saved under Logs with graphs and CSV export': 'يُحفظ في السجلات مع رسوم وتصدير CSV', 'Export': 'تصدير', 'Export CSV': 'تصدير CSV', 'Export drive': 'تصدير الرحلة', 'Import': 'استيراد', 'Import CSV': 'استيراد CSV', 'Import from a file': 'استيراد من ملف', 'Share': 'مشاركة', 'Share log': 'مشاركة السجل', 'Share dashboard': 'مشاركة اللوحة', 'Save to a file': 'حفظ في ملف', "Couldn't read that file.": 'تعذرت قراءة الملف.', "Couldn't save the file": 'تعذر حفظ الملف', "Couldn't share the dashboard": 'تعذرت مشاركة اللوحة', 'Try again': 'حاول مرة أخرى', 'Done': 'تم', 'Close': 'إغلاق', 'Back': 'رجوع', 'Change': 'تغيير', 'Reset': 'إعادة ضبط', 'Reset trip': 'تصفير الرحلة', 'Reset trip?': 'تصفير الرحلة؟', 'Reset to Auto': 'العودة للتلقائي', 'Reset to Auto?': 'العودة للتلقائي؟', 'Remove': 'إزالة', 'Replace': 'استبدال', 'Add': 'إضافة', 'Edit': 'تعديل', 'Search': 'بحث', 'Search sensors': 'بحث الحساسات', 'Select': 'اختيار', 'Show': 'إظهار', 'Show all': 'إظهار الكل', 'Show in list': 'إظهار في القائمة', 'Hide': 'إخفاء', 'Pin': 'تثبيت', 'Pin to top': 'تثبيت في الأعلى', 'Pinned': 'المثبتة', 'Unpin': 'إلغاء التثبيت', 'Undo remove': 'التراجع عن الإزالة', 'All': 'الكل', 'None': 'لا شيء', 'Unknown': 'غير معروف', 'Off': 'مطفأ', 'Normal': 'عادي', 'Ready': 'جاهز', 'Not ready': 'غير جاهز', 'Pass': 'ناجح', 'Fail': 'فاشل', 'Status unavailable': 'الحالة غير متاحة', 'Not checked yet': 'لم يُفحص بعد', 'Not reported': 'غير مُبلّغ', 'Not reported by this car.': 'لا تبلغ عنه هذه السيارة.', 'No live data': 'لا بيانات حية', 'Reading…': 'جارٍ القراءة…', 'Asking the car…': 'سؤال السيارة…', 'Running…': 'جارٍ التشغيل…', 'Scan': 'فحص', 'Scan again': 'فحص مرة أخرى', 'Scan all modules (about a minute)': 'فحص كل الوحدات (نحو دقيقة)', 'Scanning all control units': 'فحص كل وحدات التحكم', 'Control units': 'وحدات التحكم', 'All modules': 'كل الوحدات', 'No modules answered.': 'لم ترد أي وحدة.', 'Active faults (J1939 DM1)': 'أعطال نشطة (J1939 DM1)', 'Freeze frame': 'إطار التجميد', 'Read freeze frame': 'قراءة إطار التجميد', 'No freeze frame stored.': 'لا إطار تجميد مخزن.', 'Emissions readiness': 'جاهزية الانبعاثات', 'Emissions details': 'تفاصيل الانبعاثات', 'Self-test results': 'نتائج الاختبار الذاتي', 'Read test results': 'قراءة نتائج الاختبار', 'No monitors reported.': 'لا مراقبات مُبلّغة.', "This car didn't report any test results.": 'لم تبلغ هذه السيارة عن نتائج اختبار.', 'Calibration': 'المعايرة', 'Calibration checksum': 'بصمة المعايرة', 'Read calibration checksums and monitor ratios': 'قراءة بصمات المعايرة ونسب المراقبة', 'Alerts': 'التنبيهات', 'Add alert': 'إضافة تنبيه', 'No alerts.': 'لا تنبيهات.', 'Alert': 'تنبيه', 'Alarm': 'إنذار', 'Above': 'أعلى من', 'Below': 'أقل من', 'Sound': 'الصوت', 'Voice': 'الصوت البشري', 'Sound and voice warnings': 'تنبيهات صوتية وكلامية', 'A short tone when an alert fires': 'نغمة قصيرة عند إطلاق تنبيه', 'Performance': 'الأداء', '0–60, quarter mile, braking, dyno, G-meter': 'تسارع وربع ميل وفرملة وداينو ومقياس قوة', 'Acceleration and cornering forces': 'قوى التسارع والانعطاف', 'Braking': 'الفرملة', 'Braking…': 'جارٍ الفرملة…', 'Speeding up': 'التسارع', 'Go!': 'انطلق!', 'Start': 'بدء', 'Stop': 'إيقاف', 'Stop at the line.': 'قف عند الخط.', 'Come to a complete stop.': 'قف وقوفاً تاماً.', 'Ready. The timer starts when the car moves.': 'جاهز. يبدأ المؤقت عند تحرك السيارة.', 'Staged. The timer starts on the first movement.': 'مجهز. يبدأ المؤقت عند أول حركة.', 'Done. Stop again for another run.': 'تم. قف مرة أخرى لجولة جديدة.', 'Stopped. Speed up again for another run.': 'توقفت. تسارع مرة أخرى لجولة جديدة.', 'Quarter mile complete.': 'اكتمل ربع الميل.', 'Peak power': 'أعلى قوة', 'Peak torque': 'أعلى عزم', 'Dyno': 'الداينو', 'G-meter': 'مقياس القوة', 'G-meter from the accelerometer': 'مقياس قوة من حساس التسارع', 'Phone sensors': 'حساسات الجوال', 'Phone mount': 'تثبيت الجوال', 'Portrait': 'عمودي', 'Landscape, top left': 'أفقي، أعلى اليسار', 'Landscape, top right': 'أفقي، أعلى اليمين', 'Mount the phone firmly, screen facing you. Works without an adapter.': 'ثبّت الجوال بإحكام والشاشة أمامك. يعمل دون قطعة.', 'Zero (car stopped, level)': 'تصفير (السيارة واقفة ومستوية)', 'Fuel': 'الوقود', 'Fuel economy': 'اقتصاد الوقود', 'Fuel used': 'الوقود المستهلك', 'Actual fuel': 'الوقود الفعلي', 'Expected fuel': 'الوقود المتوقع', 'Expected avg': 'المتوسط المتوقع', 'Average': 'المتوسط', 'Use as baseline': 'استخدامه كأساس', 'Terrain and fuel': 'التضاريس والوقود', 'Elevation': 'الارتفاع', 'Climb': 'الصعود', 'Climbing': 'الصعود', 'Descent': 'النزول', 'Route': 'المسار', 'Route map and GPS speed in your logs': 'خريطة المسار وسرعة GPS في سجلاتك', 'Log GPS with every drive': 'تسجيل GPS مع كل رحلة', 'Needs location permission': 'يحتاج إذن الموقع', 'Dashboard mode': 'وضع اللوحة', 'Dashboard options': 'خيارات اللوحة', 'Dashboard saved': 'حُفظت اللوحة', 'Customize': 'تخصيص', 'Customize this dashboard?': 'تخصيص هذه اللوحة؟', 'Edit layout': 'تعديل الترتيب', 'Add gauge': 'إضافة عداد', 'Edit gauge': 'تعديل العداد', 'Remove gauge': 'إزالة العداد', 'Add to dashboard': 'إضافة إلى اللوحة', 'Empty page': 'صفحة فارغة', 'Page name': 'اسم الصفحة', 'Rename page': 'إعادة تسمية الصفحة', 'Delete page': 'حذف الصفحة', 'Move earlier': 'نقل قبل', 'Move later': 'نقل بعد', 'Style': 'الشكل', 'Square': 'مربع', 'Wide': 'عريض', 'Open dashboard mode on connect': 'فتح وضع اللوحة عند الاتصال', 'Full-screen gauges as soon as the car answers': 'عدادات بملء الشاشة فور رد السيارة', 'HUD mirror by default': 'عكس HUD افتراضياً', 'HUD on': 'HUD شغال', 'Flip the display to reflect it in the windshield': 'عكس العرض لينعكس على الزجاج الأمامي', 'Appearance': 'المظهر', 'Units': 'الوحدات', 'Unit': 'الوحدة', 'Metric': 'متري', 'Imperial (US)': 'إمبراطوري (أمريكي)', 'Pressure': 'الضغط', 'Load': 'الحمل', 'Tools': 'الأدوات', 'Adapter console': 'وحدة تحكم القطعة', 'Send AT and OBD commands, view the connection log': 'إرسال أوامر AT وOBD وعرض سجل الاتصال', 'Command': 'الأمر', 'Send': 'إرسال', 'Log all adapter traffic': 'تسجيل كل حركة القطعة', 'Include the shared log from Adapter console': 'تضمين السجل المشترك من وحدة تحكم القطعة', 'CAN bus monitor': 'مراقب ناقل CAN', 'Monitor the bus': 'مراقبة الناقل', 'Stop monitoring': 'إيقاف المراقبة', 'Raw traffic and DBC signal decoding': 'الحركة الخام وفك إشارات DBC', 'Signal definitions (DBC)': 'تعريفات الإشارات (DBC)', 'Load the demo DBC': 'تحميل DBC التجريبي', "Use the simulator's demo DBC": 'استخدام DBC المحاكي التجريبي', 'Remove DBC': 'إزالة DBC', 'None loaded': 'لا شيء محمّل', 'Needs a CAN car': 'يحتاج سيارة CAN', 'Custom PIDs': 'قيم PID مخصصة', 'New custom PID': 'قيمة PID مخصصة جديدة', 'Edit custom PID': 'تعديل قيمة PID', 'No custom PIDs yet.': 'لا قيم مخصصة بعد.', 'Manufacturer sensors; import Torque-format CSV files': 'حساسات المصنع؛ استيراد ملفات CSV بصيغة Torque', 'Request': 'الطلب', 'Header': 'العنوان', 'Equation': 'المعادلة', 'Short name': 'الاسم المختصر', 'Decimals': 'الكسور', 'Equations from Torque PID lists work as-is.': 'معادلات قوائم Torque تعمل كما هي.', 'Simulator': 'المحاكي', 'Simulator · CAN': 'المحاكي · CAN', 'Simulator · K-line': 'المحاكي · K-line', 'Simulator · J1939': 'المحاكي · J1939', 'Matches the built-in CAN simulator': 'يطابق محاكي CAN المدمج', 'No adapter?': 'لا قطعة؟', 'Automation & sharing': 'الأتمتة والمشاركة', 'Auto-start': 'التشغيل التلقائي', 'Auto-start with your car, widget, Tasker broadcast, live upload': 'تشغيل تلقائي مع سيارتك وودجت وبث Tasker ورفع حي', 'Start when this Bluetooth device connects': 'البدء عند اتصال جهاز البلوتوث هذا', 'Stop and save the log when it disconnects': 'إيقاف وحفظ السجل عند قطع الاتصال', 'Home screen widget': 'ودجت الشاشة الرئيسية', 'Broadcast live values': 'بث القيم الحية', 'Broadcast to other apps': 'البث لتطبيقات أخرى', 'For Tasker and other automation apps': 'لـTasker وتطبيقات الأتمتة', 'Live upload': 'الرفع الحي', 'Server URL': 'رابط الخادم', 'Address': 'العنوان', 'Port': 'المنفذ', 'Rules': 'القواعد', 'Summary': 'الملخص', 'Integrations': 'التكاملات', 'App': 'التطبيق', 'Project': 'المشروع', 'Exit': 'خروج', 'Test now': 'اختبر الآن', 'Triggered by': 'يُطلق بواسطة', 'Sensors logged': 'الحساسات المسجلة', 'Replay on dashboard': 'إعادة تشغيل على اللوحة', 'Fast responses': 'ردود سريعة', 'Faster on CAN; turn off if data is missing': 'أسرع على CAN؛ أطفئه إن نقصت البيانات', 'Slow adapter mode': 'وضع القطعة البطيئة', 'Doubles every timeout. Helps with cheap clones and some BLE dongles': 'يضاعف كل مهلة. يساعد مع النسخ الرخيصة وبعض قطع BLE', 'Batch PID requests': 'طلبات PID مجمعة', 'Ask for up to 6 sensors per request on CAN cars': 'طلب حتى 6 حساسات في الطلب لسيارات CAN', 'Tell the adapter how many replies to expect': 'إخبار القطعة بعدد الردود المتوقعة', 'Adaptive timing': 'توقيت تكيفي', 'Extra init commands': 'أوامر تهيئة إضافية', 'Separated by semicolons, sent after the standard setup. Takes effect on the next connection.': 'مفصولة بفواصل منقوطة وتُرسل بعد الإعداد القياسي. تسري عند الاتصال التالي.', 'Units, connection, dashboard mode, recording': 'الوحدات والاتصال ووضع اللوحة والتسجيل', 'Let Redline run in the background': 'السماح للتطبيق بالعمل في الخلفية', 'Redline needs Bluetooth permission to find your adapter.': 'يحتاج التطبيق إذن البلوتوث للعثور على قطعتك.', 'Connect to an adapter to see every sensor your car reports, with history.': 'اتصل بقطعة لرؤية كل حساس تبلغ عنه سيارتك مع سجله.', 'Connect to read and clear trouble codes, check emissions readiness and see vehicle info.': 'اتصل لقراءة ومسح أكواد الأعطال وفحص جاهزية الانبعاثات ومعلومات السيارة.', 'Connect to your OBD adapter once first, so Redline knows which one to use.': 'اتصل بقطعة OBD مرة أولاً ليعرف التطبيق أيها يستخدم.', 'Not connected. Pick your adapter below.': 'غير متصل. اختر قطعتك أدناه.', 'Not connected. Showing the connection log.': 'غير متصل. يُعرض سجل الاتصال.', 'Live polling is paused while this screen is open.': 'الاستطلاع الحي متوقف أثناء فتح هذه الشاشة.', 'Oxygen sensor switching tests with their pass limits (Mode 05).': 'اختبارات تبديل حساسات الأكسجين وحدود نجاحها (وضع 05).', 'Sensor snapshot the ECU stored when the check engine light came on.': 'لقطة الحساسات التي خزنها الكمبيوتر عند إضاءة لمبة المحرك.', 'Read codes from every control unit, not just the engine: ABS, airbag, body, transmission, instruments.': 'قراءة أكواد كل وحدة تحكم لا المحرك فقط: ABS والإيرباق والهيكل والقير والعدادات.', "Read sensors your car's ECU exposes beyond the standard set, such as transmission temperature or boost targets. ": 'قراءة حساسات يعرضها كمبيوتر سيارتك beyond القياسية مثل حرارة القير أو أهداف الشحن. ', 'Talk to the engine ECU directly': 'التحدث مع كمبيوتر المحرك مباشرة', 'Where the energy went': 'أين ذهبت الطاقة', 'Idle and accessories': 'الخمول والملحقات', 'Air resistance': 'مقاومة الهواء', 'Drag area': 'مساحة السحب', 'Rolling resist.': 'مقاومة التدحرج', 'Turbo or supercharged': 'توربو أو سوبرتشارج', 'Heavy-duty diesel truck': 'شاحنة ديزل ثقيلة', 'Modern car (2008+), turbo petrol': 'سيارة حديثة (2008+) بنزين توربو', 'Engine size, tank, weight: used for airflow, range and dyno': 'حجم المحرك والخزان والوزن: لتدفق الهواء والمدى والداينو', 'It only affects the dyno, expected fuel use and range. You can correct it later under Edit details.': 'يؤثر فقط في الداينو والوقود المتوقع والمدى. يمكنك تصحيحه لاحقاً من تعديل التفاصيل.', 'About what this route should take.': 'عن ما يجب أن يأخذه هذا المسار.', 'After an ordinary drive of a few kilometres or more, use it as the baseline to match your own car.': 'بعد رحلة عادية بضعة كيلومترات أو أكثر، استخدمها أساساً لمطابقة سيارتك.', 'Aggressive (fastest)': 'عدواني (الأسرع)', 'Descriptions for manufacturer codes are generic; the code and failure type are what to look up for your make.': 'أوصاف أكواد المصنع عامة؛ الكود ونوع الفشل هما ما تبحث عنه لماركتك.', "The ECU didn't confirm. Some cars only clear with the engine off.": 'لم يؤكد الكمبيوتر. بعض السيارات تمسح والمحرك مطفأ فقط.', "The module didn't confirm clearing.": 'لم تؤكد الوحدة المسح.', 'The car will need to complete its self-tests again before an inspection. Have the ignition on and the engine off.': 'ستحتاج السيارة إكمال اختباراتها الذاتية قبل الفحص. خلّ السويتش شغالاً والمحرك مطفأ.', 'Some modules (notably airbag and ABS) may need repairs first or a manufacturer tool to clear. Ignition on, engine off.': 'بعض الوحدات (خاصة الإيرباق وABS) قد تحتاج إصلاحاً أو أداة مصنع للمسح. السويتش شغال والمحرك مطفأ.', "That isn't a Redline dashboard file": 'هذا ليس ملف لوحة صالحاً', "The list of cars couldn't be opened.": 'تعذر فتح قائمة السيارات.', "The page and its gauges are removed. This can't be undone.": 'تُحذف الصفحة وعداداتها ولا يمكن التراجع.', 'Not enough data in that pull. Try a longer run in a single gear.': 'بيانات غير كافية. جرّب جولة أطول على غيار واحد.', "Timers use the car's speed sensor. Connect to an adapter first.": 'المؤقتات تستخدم حساس سرعة السيارة. اتصل بقطعة أولاً.', 'Tip: More › Settings › Slow adapter mode helps with some clones.': 'تلميح: المزيد › الإعدادات › وضع القطعة البطيئة يساعد مع بعض النسخ.', 'You can still check in Settings › Updates, and turn this popup back on there.': 'يمكنك الفحص من الإعدادات › التحديثات وإعادة تشغيل النافذة من هناك.', 'No notes for this version.': 'لا ملاحظات لهذا الإصدار.', 'Runs': 'الجولات', '¼ mile': 'ربع ميل'}


# --- OBDII CrownVic features (Ford PIDs, Arabic DTC causes, open-source credits) ---
DTC_ARABIC = {'P0171': 'خليط فقير في الجهة ١ (هواء زائد أو وقود ناقص) — أسباب محتملة: تهريب هواء بعد حساس التدفق، حساس تدفق متسخ، ضغط وقود ضعيف، ليّ فاكيوم مشقق', 'P0174': 'خليط فقير في الجهة ٢ — أسباب محتملة: تهريب هواء، حساس تدفق متسخ، ضغط وقود ضعيف', 'P0172': 'خليط غني في الجهة ١ — أسباب محتملة: حساس تدفق، منظم ضغط وقود، بخاخ يسيل، حساس أكسجين', 'P0175': 'خليط غني في الجهة ٢ — أسباب محتملة: حساس تدفق، منظم ضغط وقود، بخاخ يسيل', 'P0300': 'اختلال إشعال عشوائي في عدة أسطوانات — أسباب محتملة: بواجي/كويلات، ضغط وقود، تهريب هواء، ضعف انضغاط', 'P0301': 'اختلال إشعال أسطوانة ١ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0302': 'اختلال إشعال أسطوانة ٢ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0303': 'اختلال إشعال أسطوانة ٣ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0304': 'اختلال إشعال أسطوانة ٤ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0305': 'اختلال إشعال أسطوانة ٥ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0306': 'اختلال إشعال أسطوانة ٦ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0307': 'اختلال إشعال أسطوانة ٧ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0308': 'اختلال إشعال أسطوانة ٨ — أسباب محتملة: بوجي أو كويل الأسطوانة، بخاخ، انضغاط', 'P0401': 'تدفق EGR أقل من المطلوب — أسباب محتملة: صمام EGR عالق، مجاري مسدودة كربون، حساس ضغط EGR', 'P0420': 'كفاءة دبة التلوث جهة ١ منخفضة — أسباب محتملة: دبة تلوث ضعيفة، تهريب عادم قبل الدبة، حساس أكسجين خلفي', 'P0430': 'كفاءة دبة التلوث جهة ٢ منخفضة — أسباب محتملة: دبة تلوث ضعيفة، تهريب عادم، حساس أكسجين خلفي', 'P0442': 'تهريب صغير في نظام تبخير الوقود — أسباب محتملة: غطاء بنزين، ليّات تبخير مشققة، صمام تطهير', 'P0455': 'تهريب كبير في نظام تبخير الوقود (غطاء البنزين غالباً) — أسباب محتملة: غطاء بنزين غير محكم أولاً، ثم ليّات تبخير أو صمام تطهير عالق مفتوح', 'P0456': 'تهريب صغير جداً في نظام تبخير الوقود — أسباب محتملة: غطاء بنزين، ليّ تبخير صغير مشقق', 'P0500': 'حساس سرعة السيارة', 'P0505': 'نظام التحكم بالخمول', 'P0507': 'دورات خمول أعلى من المطلوب — أسباب محتملة: تهريب هواء، صمام خمول عالق، بوابة متسخة', 'P0562': 'جهد نظام منخفض — أسباب محتملة: دينمو ضعيف، بطارية، أسلاك/أرضي متأكسد', 'P0563': 'جهد نظام عالٍ', 'P0600': 'خلل اتصال داخلي في كمبيوتر المحرك', 'P0700': 'كمبيوتر القير طلب إضاءة لمبة الأعطال — السبب في كمبيوتر القير: اقرأ أعطال القير من الفحص الشامل', 'P0715': 'حساس سرعة توربين القير', 'P0730': 'نسبة تروس قير غير صحيحة', 'P0740': 'كلتش محول العزم في القير', 'P1000': 'اختبارات المراقبة لم تكتمل بعد (فورد) — ليس عطلاً: اختبارات المراقبة لم تكتمل بعد قيادة متنوعة', 'P1101': 'حساس تدفق الهواء خارج النطاق (فورد)', 'P1285': 'حرارة محرك زائدة — وضع حماية — أسباب محتملة: نقص ماء، ثرموستات، مراوح، رديتر مسدود — لا تمشِ عليها', 'P1299': 'حرارة محرك زائدة — إطفاء أسطوانات للحماية (فورد) — حرارة زائدة خطرة: نقص ماء أو ثرموستات أو مراوح — أوقف المحرك', 'P1401': 'حساس ضغط EGR عالٍ (فورد)', 'P1504': 'صمام التحكم بالخمول (فورد)', 'P1633': 'جهد ذاكرة الكمبيوتر منخفض (فورد)', 'P1635': 'إطارات/نسبة محور خارج النطاق (فورد)', 'P1700': 'القير في وضع محايد/وقوف رغم الحركة (فورد)', 'P1740': 'كلتش محول العزم — لا انزلاق (فورد)', 'P2195': 'حساس أكسجين جهة ١ عالق فقير — أسباب محتملة: تهريب عادم، حساس أكسجين، خليط فقير حقيقي', 'P2197': 'حساس أكسجين جهة ٢ عالق فقير — أسباب محتملة: تهريب عادم، حساس أكسجين، خليط فقير حقيقي', 'U0100': 'فقدان اتصال بكمبيوتر المحرك — أسباب محتملة: فيوز/تغذية كمبيوتر، أسلاك شبكة، أرضي', 'U0101': 'فقدان اتصال بكمبيوتر القير', 'U0121': 'فقدان اتصال بوحدة الفرامل ABS', 'B1318': 'جهد بطارية منخفض (وحدة هيكل) — أسباب محتملة: بطارية ضعيفة أو شحن منخفض', 'B1342': 'خلل داخلي في وحدة تحكم', 'C1233': 'حساس سرعة عجلة أمامي يسار — أسباب محتملة: حساس عجلة متسخ/تالف أو سلكه', 'C1234': 'حساس سرعة عجلة أمامي يمين — أسباب محتملة: حساس عجلة متسخ/تالف أو سلكه', 'C1235': 'حساس سرعة عجلة خلفي يمين — أسباب محتملة: حساس عجلة متسخ/تالف أو سلكه', 'C1236': 'حساس سرعة عجلة خلفي يسار — أسباب محتملة: حساس عجلة متسخ/تالف أو سلكه'}

FORD_CUSTOM_PIDS_KOTLIN = """    private fun fordDefaults(): List<CustomPid> = listOf(
        CustomPid("ford-tft", "حرارة زيت القير", "حرارة القير", "221E1C", "7E0", "(signed(A)*256+B)/16", -40.0, 200.0, "°C", 1),
        CustomPid("ford-tpms-fl", "ضغط إطار أمامي يسار", "أمامي يسار", "222813", "726", "(A*256+B)/20", 0.0, 60.0, "PSI", 1),
        CustomPid("ford-tpms-fr", "ضغط إطار أمامي يمين", "أمامي يمين", "222814", "726", "(A*256+B)/20", 0.0, 60.0, "PSI", 1),
        CustomPid("ford-tpms-rl", "ضغط إطار خلفي يسار", "خلفي يسار", "222815", "726", "(A*256+B)/20", 0.0, 60.0, "PSI", 1),
        CustomPid("ford-tpms-rr", "ضغط إطار خلفي يمين", "خلفي يمين", "222816", "726", "(A*256+B)/20", 0.0, 60.0, "PSI", 1),
    )

"""

def seed_ford_pids():
    store = ROOT / "app/src/main/java/dev/redline/obd/Store.kt"
    if not store.exists(): return 0
    s = store.read_text()
    if "fordDefaults" in s: return 0
    anchor = "    private fun loadCustom(): List<CustomPid> {"
    if anchor not in s: return 0
    s = s.replace(anchor, FORD_CUSTOM_PIDS_KOTLIN + anchor, 1)
    s = s.replace('val raw = prefs.getString("custom", null) ?: return emptyList()',
                  'val raw = prefs.getString("custom", null) ?: return fordDefaults()', 1)
    old_tail = "        }.getOrElse { emptyList() }"
    if old_tail in s:
        s = s.replace(old_tail,
            "        }.getOrElse { emptyList() }.let { loaded -> loaded + fordDefaults().filter { d -> loaded.none { it.id == d.id } } }", 1)
    store.write_text(s)
    return 5

def arabic_dtc():
    import re
    f = ROOT / "app/src/main/java/dev/redline/obd/core/obd/Dtc.kt"
    if not f.exists(): return 0
    s = f.read_text(); count = 0
    for code, text in DTC_ARABIC.items():
        pat = re.compile(r'("' + code + r'" to )"[^"]*"')
        if pat.search(s):
            s = pat.sub(lambda m: m.group(1) + '"' + text + '"', s, count=1); count += 1
        else:
            marker = "        )\n    }"
            idx = s.rfind(marker)
            if idx > 0:
                s = s[:idx] + '            "' + code + '" to "' + text + '",\n' + s[idx:]; count += 1
    f.write_text(s)
    return count

def open_source_credits():
    f = ROOT / "app/src/main/java/dev/redline/obd/ui/screens/More.kt"
    if not f.exists(): return 0
    s = f.read_text()
    old = '"Licensed under GPL-3.0. Map data © OpenStreetMap contributors. Redline ships no third-party PID lists or DBC files."'
    if old not in s: return 0
    new = ('"مبني على مشروع Redline المفتوح المصدر برخصة GPL-3.0. بيانات الخرائط © مساهمو OpenStreetMap.'
           '\\n\\nحقوق المصادر المفتوحة: Redline (GPL-3.0)، OBD2 Reader (MIT)، Havne (MIT)، '
           'RoadOS (MIT)، Open-Car-Diag (MIT)، ELM327OBD (GPL-3.0)، kiviTunerOBD (GPL-3.0)، خط Cairo (OFL)."')
    f.write_text(s.replace(old, new, 1))
    return 1


CROWNVIC_KOTLIN = r'''package dev.redline.obd.ui.screens

/*
 * OBDII CrownVic extras (Ahmad's features from OBD-Reader), planted by patch.py:
 * TPMS car drawing, maintenance reminders, PDF report, whistle audio recording,
 * and one merged export file. Arabic UI, Redline visual style.
 */
import android.Manifest
import android.content.ContentValues
import android.content.Context
import android.content.Intent
import android.content.pm.PackageManager
import android.graphics.Paint
import android.graphics.pdf.PdfDocument
import android.media.MediaRecorder
import android.os.Build
import android.os.Environment
import android.provider.MediaStore
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.AlertDialog
import androidx.compose.material3.Button
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.CornerRadius
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.unit.dp
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import dev.redline.obd.RedlineApp
import dev.redline.obd.core.ConnState
import dev.redline.obd.core.obd.Dtc
import androidx.compose.runtime.LaunchedEffect
import dev.redline.obd.ui.components.NavRow
import dev.redline.obd.ui.components.Panel
import dev.redline.obd.ui.components.SectionLabel
import kotlinx.coroutines.launch
import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

private fun stamp(): String = SimpleDateFormat("yyyyMMdd-HHmmss", Locale.US).format(Date())
private fun dayText(ms: Long): String = SimpleDateFormat("yyyy-MM-dd", Locale.US).format(Date(ms))

/** Save bytes to Downloads (MediaStore on API 29+, app external dir below). Returns a label. */
private fun saveToDownloads(ctx: Context, name: String, mime: String, bytes: ByteArray): String {
    if (Build.VERSION.SDK_INT >= 29) {
        val values = ContentValues().apply {
            put(MediaStore.Downloads.DISPLAY_NAME, name)
            put(MediaStore.Downloads.MIME_TYPE, mime)
            put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS + "/OBDII-CrownVic")
        }
        val uri = ctx.contentResolver.insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values)
            ?: error("تعذر إنشاء الملف في التنزيلات")
        ctx.contentResolver.openOutputStream(uri)?.use { it.write(bytes) } ?: error("تعذر كتابة الملف")
        return "Download/OBDII-CrownVic/$name"
    }
    val dir = File(ctx.getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS), "OBDII-CrownVic").apply { mkdirs() }
    File(dir, name).writeBytes(bytes)
    return File(dir, name).absolutePath
}

private fun shareFile(ctx: Context, file: File, mime: String) {
    val uri = FileProvider.getUriForFile(ctx, ctx.packageName + ".files", file)
    ctx.startActivity(
        Intent.createChooser(
            Intent(Intent.ACTION_SEND).apply {
                type = mime
                putExtra(Intent.EXTRA_STREAM, uri)
                addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION)
            }, "مشاركة",
        ),
    )
}

@Composable
fun CrownVicContent(app: RedlineApp) {
    val ctx = LocalContext.current
    val scope = rememberCoroutineScope()
    val values by app.obd.values.collectAsState()
    val state by app.obd.state.collectAsState()
    val log by app.obd.log.collectAsState()
    var msg by remember { mutableStateOf<String?>(null) }
    var codes by remember { mutableStateOf<List<Dtc>?>(null) }
    var lastReading by remember { mutableStateOf<Long?>(null) }
    val connected = state is ConnState.Connected
    // Poll Ford custom PIDs (transmission temp + TPMS) while this screen is open.
    DisposableEffect(Unit) {
        app.obd.subscribe("crownvic", setOf(
            "custom.ford-tft", "custom.ford-tpms-fl", "custom.ford-tpms-fr",
            "custom.ford-tpms-rl", "custom.ford-tpms-rr",
        ))
        onDispose { app.obd.unsubscribe("crownvic") }
    }
    LaunchedEffect(values, connected) {
        if (connected && values.keys.any { it.startsWith("01.") || it.startsWith("custom.") }) {
            lastReading = System.currentTimeMillis()
        }
    }
    suspend fun fetchCodes(): List<Dtc>? =
        if (connected) runCatching { app.obd.readDtcs() }.getOrNull()?.also { codes = it } else codes

    fun reportLines(dtcs: List<Dtc>? = codes): List<String> {
        val lines = mutableListOf<String>()
        lines += "OBDII CrownVic — تقرير فحص"
        lines += "التاريخ: " + SimpleDateFormat("yyyy-MM-dd HH:mm", Locale.US).format(Date())
        lines += "الحالة: " + if (connected) "متصل — القيم أدناه حية" else "غير متصل — القيم أدناه آخر ما سُجّل قبل قطع الاتصال، ليست حية"
        lines += "وقت آخر قراءة: " + (lastReading?.let {
            SimpleDateFormat("yyyy-MM-dd HH:mm:ss", Locale.US).format(Date(it))
        } ?: "غير معروف")
        lines += ""
        lines += "== أكواد الأعطال =="
        when {
            dtcs == null -> lines += if (connected) "تعذرت قراءة الأعطال" else "لم تُقرأ (غير متصل وقت إنشاء التقرير)"
            dtcs.isEmpty() -> lines += "لا أكواد أعطال"
            else -> dtcs.forEach { d ->
                lines += d.code + " (" + d.kind.label + ", " + d.ecu + "): " + d.description
            }
        }
        lines += ""
        lines += "== القيم الحية =="
        if (values.isEmpty()) lines += "لا قيم (غير متصل)"
        values.entries.sortedBy { it.key }.forEach { (k, v) ->
            lines += k + " = " + String.format(Locale.US, "%.2f", v)
        }
        lines += ""
        lines += "== ضغط الإطارات PSI =="
        listOf(
            "أمامي يسار" to "custom.ford-tpms-fl", "أمامي يمين" to "custom.ford-tpms-fr",
            "خلفي يسار" to "custom.ford-tpms-rl", "خلفي يمين" to "custom.ford-tpms-rr",
        ).forEach { (label, key) ->
            lines += label + ": " + (values[key]?.let { String.format(Locale.US, "%.1f", it) } ?: "لا رد")
        }
        lines += ""
        lines += "== سجل الاتصال (آخر 200 سطر) =="
        log.takeLast(200).forEach { lines += it.clock + " " + it.kind.name + " " + it.text }
        return lines
    }

    Column(Modifier.fillMaxSize().verticalScroll(rememberScrollState()).padding(horizontal = 16.dp)) {
        SectionLabel("ضغط الإطارات")
        Panel { TpmsDrawing(values) }
        Text(
            "ترتيب المواضع افتراضي حتى أول قراءة حقيقية تقارنها بمقياس يدوي.",
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
            modifier = Modifier.padding(4.dp, 8.dp),
        )

        SectionLabel("أكواد الأعطال")
        Panel {
            Button(onClick = {
                scope.launch {
                    msg = if (!connected) "غير متصل — صِل القطعة أولاً"
                    else fetchCodes()?.let { if (it.isEmpty()) "لا أكواد أعطال" else "وُجد " + it.size + " كود عطل" }
                        ?: "تعذرت قراءة الأعطال"
                }
            }) { Text("قراءة أكواد الأعطال الآن") }
            codes?.forEach { d ->
                Text(d.code + " (" + d.kind.label + "): " + d.description,
                    style = MaterialTheme.typography.bodyMedium,
                    modifier = Modifier.padding(top = 6.dp))
            }
            if (codes?.isEmpty() == true) Text("لا أكواد أعطال",
                style = MaterialTheme.typography.bodyMedium, modifier = Modifier.padding(top = 6.dp))
        }

        SectionLabel("تذكير الصيانة")
        Panel(padding = false) { MaintenanceList(ctx) }

        SectionLabel("التقارير والملفات")
        Panel {
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                Button(onClick = {
                    scope.launch {
                        msg = runCatching {
                            val name = "OBDII-CrownVic-" + stamp() + ".pdf"
                            "حُفظ التقرير: " + saveToDownloads(ctx, name, "application/pdf", makePdf(reportLines(fetchCodes())))
                        }.getOrElse { "فشل حفظ PDF: " + it.message }
                    }
                }) { Text("تقرير PDF") }
                OutlinedButton(onClick = {
                    scope.launch {
                        msg = runCatching {
                            val name = "OBDII-CrownVic-" + stamp() + "-all.txt"
                            val text = reportLines(fetchCodes()).joinToString("\n")
                            val where = saveToDownloads(ctx, name, "text/plain", text.toByteArray(Charsets.UTF_8))
                            val share = File(ctx.cacheDir, name).apply { writeText(text) }
                            shareFile(ctx, share, "text/plain")
                            "حُفظ الملف الشامل: $where"
                        }.getOrElse { "فشل الملف الشامل: " + it.message }
                    }
                }) { Text("ملف واحد شامل") }
            }
            Text(
                "الملف الشامل يجمع القيم الحية وضغط الإطارات وسجل الاتصال في ملف واحد للمشاركة.",
                style = MaterialTheme.typography.bodySmall,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
                modifier = Modifier.padding(top = 8.dp),
            )
        }

        SectionLabel("تسجيل صوت الصفير")
        Panel { AudioRecorder(ctx) { msg = it } }

        msg?.let {
            Spacer(Modifier.height(12.dp))
            Text(it, style = MaterialTheme.typography.bodyMedium)
        }
        Spacer(Modifier.height(32.dp))
    }
}

// ------------------------------------------------------------------ TPMS drawing

@Composable
private fun TpmsDrawing(values: Map<String, Double>) {
    val fl = values["custom.ford-tpms-fl"]
    val fr = values["custom.ford-tpms-fr"]
    val rl = values["custom.ford-tpms-rl"]
    val rr = values["custom.ford-tpms-rr"]
    val body = MaterialTheme.colorScheme.surfaceContainerHigh
    val outline = MaterialTheme.colorScheme.outline
    Column(Modifier.fillMaxWidth(), horizontalAlignment = Alignment.CenterHorizontally) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            TireLabel("أمامي يسار", fl)
            TireLabel("أمامي يمين", fr)
        }
        Box(Modifier.size(width = 150.dp, height = 260.dp)) {
            Canvas(Modifier.fillMaxSize()) {
                val w = size.width
                val h = size.height
                // tires
                val tireW = w * 0.16f
                val tireH = h * 0.18f
                listOf(
                    Offset(0f, h * 0.08f), Offset(w - tireW, h * 0.08f),
                    Offset(0f, h * 0.74f), Offset(w - tireW, h * 0.74f),
                ).forEach { o ->
                    drawRoundRect(Color(0xFF222222), o, Size(tireW, tireH), CornerRadius(8f, 8f))
                }
                // body
                drawRoundRect(
                    body, Offset(w * 0.18f, h * 0.02f), Size(w * 0.64f, h * 0.96f), CornerRadius(36f, 36f),
                )
                drawRoundRect(
                    outline, Offset(w * 0.18f, h * 0.02f), Size(w * 0.64f, h * 0.96f), CornerRadius(36f, 36f),
                    style = androidx.compose.ui.graphics.drawscope.Stroke(width = 3f),
                )
                // windshield + rear window
                drawRoundRect(outline, Offset(w * 0.26f, h * 0.20f), Size(w * 0.48f, h * 0.10f), CornerRadius(12f, 12f))
                drawRoundRect(outline, Offset(w * 0.26f, h * 0.70f), Size(w * 0.48f, h * 0.08f), CornerRadius(12f, 12f))
            }
            Text(
                "Crown Victoria",
                Modifier.align(Alignment.Center),
                style = MaterialTheme.typography.labelMedium,
                color = MaterialTheme.colorScheme.onSurfaceVariant,
            )
        }
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            TireLabel("خلفي يسار", rl)
            TireLabel("خلفي يمين", rr)
        }
    }
}

@Composable
private fun TireLabel(label: String, psi: Double?) {
    val ok = psi != null && psi in 28.0..40.0
    Column(horizontalAlignment = Alignment.CenterHorizontally, modifier = Modifier.width(110.dp)) {
        Text(label, style = MaterialTheme.typography.labelMedium)
        Text(
            psi?.let { String.format(Locale.US, "%.1f PSI", it) } ?: "لا رد",
            style = MaterialTheme.typography.titleMedium,
            color = when {
                psi == null -> MaterialTheme.colorScheme.onSurfaceVariant
                ok -> Color(0xFF4CAF50)
                else -> MaterialTheme.colorScheme.error
            },
        )
    }
}

// ------------------------------------------------------------------ maintenance

private val MAINTENANCE_ITEMS = listOf(
    "oil" to "زيت المحرك والفلتر",
    "air" to "فلتر الهواء",
    "plugs" to "البواجي",
    "trans" to "زيت القير",
    "coolant" to "ماء الرديتر",
    "brake" to "زيت الفرامل",
)

@Composable
private fun MaintenanceList(ctx: Context) {
    val prefs = remember { ctx.getSharedPreferences("crownvic_maintenance", Context.MODE_PRIVATE) }
    var tick by remember { mutableStateOf(0) }
    var editing by remember { mutableStateOf<Pair<String, String>?>(null) }
    val now = System.currentTimeMillis()
    Column {
        MAINTENANCE_ITEMS.forEachIndexed { i, (key, label) ->
            if (i > 0) HorizontalDivider(color = MaterialTheme.colorScheme.outlineVariant)
            val due = prefs.getLong(key, 0L)
            val status = when {
                due == 0L -> "غير مضبوط — اضغط للضبط"
                due >= now -> "المتبقي " + ((due - now) / 86400000L) + " يوم (" + dayText(due) + ")"
                else -> "متأخر " + ((now - due) / 86400000L) + " يوم (" + dayText(due) + ")"
            }
            NavRow(label, status) { editing = key to label }
        }
    }
    editing?.let { (key, label) ->
        AlertDialog(
            onDismissRequest = { editing = null },
            title = { Text(label) },
            text = {
                Column {
                    listOf(30, 90, 180, 365).forEach { days ->
                        TextButton(onClick = {
                            prefs.edit().putLong(key, System.currentTimeMillis() + days * 86400000L).apply()
                            tick++; editing = null
                        }) { Text("بعد $days يوم") }
                    }
                    TextButton(onClick = {
                        prefs.edit().remove(key).apply()
                        tick++; editing = null
                    }) { Text("إلغاء الضبط") }
                }
            },
            confirmButton = {},
            dismissButton = { TextButton(onClick = { editing = null }) { Text("إغلاق") } },
        )
    }
    // tick read to recompose after edits
    if (tick < 0) Text("")
}

// ------------------------------------------------------------------ PDF

private fun makePdf(lines: List<String>): ByteArray {
    val doc = PdfDocument()
    val paint = Paint().apply { textSize = 13f }
    val titlePaint = Paint().apply { textSize = 18f; isFakeBoldText = true }
    val perPage = 48
    lines.chunked(perPage).forEachIndexed { pageIndex, chunk ->
        val page = doc.startPage(PdfDocument.PageInfo.Builder(595, 842, pageIndex + 1).create())
        var y = 56f
        chunk.forEachIndexed { i, line ->
            page.canvas.drawText(line.take(110), 40f, y, if (pageIndex == 0 && i == 0) titlePaint else paint)
            y += 16f
        }
        doc.finishPage(page)
    }
    val out = java.io.ByteArrayOutputStream()
    doc.writeTo(out)
    doc.close()
    return out.toByteArray()
}

// ------------------------------------------------------------------ audio

@Composable
private fun AudioRecorder(ctx: Context, onMsg: (String) -> Unit) {
    var recorder by remember { mutableStateOf<MediaRecorder?>(null) }
    var startedAt by remember { mutableStateOf(0L) }
    var elapsed by remember { mutableStateOf(0L) }
    var outFile by remember { mutableStateOf<File?>(null) }
    val scope = rememberCoroutineScope()

    fun stop() {
        val r = recorder ?: return
        runCatching { r.stop() }
        runCatching { r.release() }
        recorder = null
        val f = outFile
        if (f != null && f.exists() && f.length() > 0) {
            scope.launch {
                onMsg(
                    runCatching {
                        "حُفظ التسجيل: " + saveToDownloads(ctx, f.name, "audio/mp4", f.readBytes())
                    }.getOrElse { "حُفظ التسجيل في: " + f.absolutePath },
                )
            }
        }
    }

    DisposableEffect(Unit) {
        onDispose {
            runCatching { recorder?.stop() }
            runCatching { recorder?.release() }
        }
    }

    val permission = rememberLauncherForActivityResult(ActivityResultContracts.RequestPermission()) { granted ->
        if (!granted) onMsg("يحتاج التسجيل إذن الميكروفون")
    }

    Column {
        Text(
            "سجّل صوت الصفير من داخل المقصورة، ويُحفظ في التنزيلات مع ملفات الجلسة.",
            style = MaterialTheme.typography.bodySmall,
            color = MaterialTheme.colorScheme.onSurfaceVariant,
        )
        Spacer(Modifier.height(10.dp))
        Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(8.dp)) {
            if (recorder == null) {
                Button(onClick = {
                    if (ContextCompat.checkSelfPermission(ctx, Manifest.permission.RECORD_AUDIO) != PackageManager.PERMISSION_GRANTED) {
                        permission.launch(Manifest.permission.RECORD_AUDIO)
                        return@Button
                    }
                    runCatching {
                        val dir = File(ctx.cacheDir, "crownvic-audio").apply { mkdirs() }
                        val f = File(dir, "whistle-" + stamp() + ".m4a")
                        @Suppress("DEPRECATION")
                        val r = if (Build.VERSION.SDK_INT >= 31) MediaRecorder(ctx) else MediaRecorder()
                        r.setAudioSource(MediaRecorder.AudioSource.MIC)
                        r.setOutputFormat(MediaRecorder.OutputFormat.MPEG_4)
                        r.setAudioEncoder(MediaRecorder.AudioEncoder.AAC)
                        r.setOutputFile(f.absolutePath)
                        r.prepare()
                        r.start()
                        outFile = f
                        recorder = r
                        startedAt = System.currentTimeMillis()
                        elapsed = 0L
                    }.onFailure { onMsg("فشل بدء التسجيل: " + it.message) }
                }) { Text("بدء التسجيل") }
            } else {
                Button(onClick = { stop() }) { Text("إيقاف وحفظ") }
                Text(
                    "جارٍ التسجيل… " + String.format(Locale.US, "%02d:%02d", elapsed / 60, elapsed % 60),
                    color = MaterialTheme.colorScheme.error,
                )
                androidx.compose.runtime.LaunchedEffect(recorder) {
                    while (recorder != null) {
                        elapsed = (System.currentTimeMillis() - startedAt) / 1000
                        kotlinx.coroutines.delay(500)
                    }
                }
            }
        }
    }
}
'''

def plant_crownvic():
    """Plant CrownVic.kt (TPMS drawing, maintenance, PDF, audio, merged file),
    hook it into More tab, and add RECORD_AUDIO permission. Idempotent."""
    count = 0
    target = ROOT / "app/src/main/java/dev/redline/obd/ui/screens/CrownVic.kt"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists() or target.read_text() != CROWNVIC_KOTLIN:
        target.write_text(CROWNVIC_KOTLIN)
        count += 1
    more = ROOT / "app/src/main/java/dev/redline/obd/ui/screens/More.kt"
    if more.exists():
        s = more.read_text()
        if "Sub.CROWN" not in s:
            s = s.replace("INTEGRATIONS }", "INTEGRATIONS, CROWN }", 1)
            s = s.replace(
                "        Sub.NONE -> {}",
                '        Sub.CROWN -> return SubPage("OBDII CrownVic", { sub = Sub.NONE }) { CrownVicContent(app) }\n        Sub.NONE -> {}',
                1,
            )
            nav = (
                '        SectionLabel("OBDII CrownVic")\n'
                '        Panel(padding = false) {\n'
                '            NavRow("مميزات CrownVic", "ضغط الإطارات، صيانة، تقرير PDF، تسجيل صوت، ملف شامل") { sub = Sub.CROWN }\n'
                '        }\n'
            )
            for anchor in ('        SectionLabel("التطبيق")', '        SectionLabel("App")'):
                if anchor in s:
                    s = s.replace(anchor, nav + anchor, 1)
                    break
            more.write_text(s)
            count += 1
    manifest = ROOT / "app/src/main/AndroidManifest.xml"
    if manifest.exists():
        s = manifest.read_text()
        if "RECORD_AUDIO" not in s:
            s = s.replace(
                '<uses-permission android:name="android.permission.INTERNET" />',
                '<uses-permission android:name="android.permission.INTERNET" />\n    <uses-permission android:name="android.permission.RECORD_AUDIO" />',
                1,
            )
            manifest.write_text(s)
            count += 1
    return count


def poll_ford_while_recording():
    """Ford custom PIDs are polled during any recorded drive, so they land in the CSV."""
    f = ROOT / "app/src/main/java/dev/redline/obd/core/ObdManager.kt"
    if not f.exists(): return 0
    s = f.read_text()
    old = "return Plan(fast, slow, customs.filter { it.key in all })"
    new = ("return Plan(fast, slow, customs.filter { it.key in all || "
           "(recorder != null && it.key.startsWith(\"custom.ford-\")) })")
    if old not in s: return 0
    f.write_text(s.replace(old, new, 1))
    return 1


def main():
    total = 0; changed = []
    models = ROOT / "app/src/main/java/dev/redline/obd/core/data/Models.kt"
    if models.exists():
        s = models.read_text(); n = s.count("val checkUpdatesOnLaunch: Boolean = true")
        if n:
            models.write_text(s.replace("val checkUpdatesOnLaunch: Boolean = true",
                                         "val checkUpdatesOnLaunch: Boolean = true"))
            total += n; changed.append(str(models.relative_to(ROOT)))
    strings = ROOT / "app/src/main/res/values/strings.xml"
    if strings.exists():
        s = strings.read_text(); n = s.count(">Redline<")
        if n:
            strings.write_text(s.replace(">Redline<", ">OBDII CrownVic<"))
            total += n; changed.append(str(strings.relative_to(ROOT)))
    for p in sorted((ROOT / "app/src/main/java").rglob("*.kt")):
        if "ahmad" in p.parts: continue
        s = p.read_text(); orig = s; cnt = 0
        for en, ar in TRANSLATIONS.items():
            old = '"' + en + '"'
            c = s.count(old)
            if c:
                s = s.replace(old, '"' + ar + '"'); cnt += c
        if s != orig:
            p.write_text(s); total += cnt; changed.append(str(p.relative_to(ROOT)))
    extra = seed_ford_pids() + arabic_dtc() + open_source_credits() + plant_crownvic() + poll_ford_while_recording()
    print(f"patch: {total} replacements in {len(changed)} files, plus {extra} CrownVic features")
    for f in changed: print(" -", f)
    return 0

if __name__ == "__main__":
    sys.exit(main())
