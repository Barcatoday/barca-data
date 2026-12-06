/* إعلانات أدسنس: معطّلة حتى يتوفر معرّف الناشر.
   عند وصول الموافقة على أدسنس: ضع المعرّف في client بالشكل ca-pub-XXXXXXXXXXXXXXXX،
   وأرقام الوحدات في slots، واضبط enabled:true. حتى ذلك الحين لا يُحمَّل أي كود إعلانات
   ولا تظهر أي مساحة إعلانية في الصفحات.
   تطبيق الأندرويد يفتح الموقع بوسم ?src=app، وهذا الوسم يمنع أي طلب لإعلانات أدسنس
   لأن WebView غير مسجّل لدى جوجل، ويبقى enabled:false دائمًا مع هذا الوسم. */
window.ADS={enabled:false,client:'ca-pub-9954386571014623',slots:{news:'',article:''},app:/(^|[?&])src=app(&|$)/.test(location.search)};if(window.ADS.app)window.ADS.enabled=false;
