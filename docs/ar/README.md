# لينادور أدريان-بوت · وضع تسهيل النقل العام (رينفي-مترو إقليم مدريد)

تطبيق متعدد المنصات لتحضير **طلب موعد**، و**إجراء المعاملة حضورياً أو إلكترونياً**، و**التسليم الفوري** لبطاقة النقل العام، ومعالجة **فقدان البطاقة أو سرقته**.

## الوظائف
- حجز موعد في مكاتب إدارة بطاقة النقل العام.
- المعاملة الحضورية (قائمة المستندات) والإلكترونية (رموز تتبع تجريبية).
- تسليم فوري: بطاقة رقمية تجريبية مع رمز QR وخيار البطاقة المادية.
- الفقدان/السرقة: تحضير الحظر وإصدار بطاقة جديدة ونقل الرصيد والاشتراك.
- طرق التحقق: الشهادة الرقمية/الهوية الإلكترونية، Cl@ve PIN، Cl@ve الدائم، Cl@ve عبر الهاتف، المستخدم/كلمة المرور، والختم الإلكتروني.

## مهم
هذا البرنامج **لا يطلب كلمات المرور ولا يخزنها**، والرموز التي يولدها **للعرض فقط**. لإتمام المعاملة الحقيقية استخدم البوابة الرسمية:
https://www.comunidad.madrid/servicios/transporte/tarjeta-transporte-publico

## الإصدارات
Windows (.NET 10)، Linux (.NET 10 و Java)، macOS (.NET 10 و Flutter)، iOS و Android (Flutter).

## اختبار سريع
```bash
python3 Scrippts/python/facilitador.py --json selftest
dotnet run --project Scrippts/dotnet/Linux/FacilitadorLinux/FacilitadorLinux.csproj -- --json selftest
cd Scrippts/java && javac Facilitador.java && java Facilitador --json selftest
```

## المرآة والإصدار
تتزامن GitHub و GitLab في الاتجاهين عبر GitHub Actions و GitLab CI. تتضمن الإصدارات ملفات ZIP لكل منصة وملفات .NET التنفيذية و `Facilitador.jar`.
