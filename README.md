Last updated: 2026-12-13

# مكتبة sonora للغة APL

مكتبة sonora للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `sonora`.

## التثبيت

```
عمار مكتبة تحميل sonora
```

أو من داخل مشروعك:

```apl
استورد sonora
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `sonora`، فلازم تكون متسطبة:

```
pip install sonora
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 93، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سونورا_اسجي_انيكست` | `sonora.asgi.anext` | دالة |
| `سونورا_اسجي_جربك_ASGI` | `sonora.asgi.grpcASGI` | دالة |
| `سونورا_اسجي_جربك_ASGI_أضف_جينيريك_ربك_هاندليرس` | `sonora.asgi.grpcASGI.add_generic_rpc_handlers` | دالة |
| `سونورا_اسجي_جربك_ASGI_أضف_سيكور_بورت` | `sonora.asgi.grpcASGI.add_secure_port` | دالة |
| `سونورا_اسجي_جربك_ASGI_أضف_ينسيكور_بورت` | `sonora.asgi.grpcASGI.add_insecure_port` | دالة |
| `سونورا_اسجي_جربك_ASGI_إيقاف` | `sonora.asgi.grpcASGI.stop` | دالة |
| `سونورا_اسجي_جربك_ASGI_بدء` | `sonora.asgi.grpcASGI.start` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست` | `sonora.asgi.ServicerContext` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_أضف_رد_نداء` | `sonora.asgi.ServicerContext.add_callback` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ابورت` | `sonora.asgi.ServicerContext.abort` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ابورت_ويث_ستاتوس` | `sonora.asgi.ServicerContext.abort_with_status` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_اوث_كونتيكست` | `sonora.asgi.ServicerContext.auth_context` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_بير` | `sonora.asgi.ServicerContext.peer` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_بير_يدينتيتي_مفتاح` | `sonora.asgi.ServicerContext.peer_identity_key` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_بير_يدينتيتيس` | `sonora.asgi.ServicerContext.peer_identities` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_سيند_ينيتيال_ميتاداتا` | `sonora.asgi.ServicerContext.send_initial_metadata` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_تريلينج_ميتاداتا` | `sonora.asgi.ServicerContext.set_trailing_metadata` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_ديتيلس` | `sonora.asgi.ServicerContext.set_details` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_كود` | `sonora.asgi.ServicerContext.set_code` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_كانسيل` | `sonora.asgi.ServicerContext.cancel` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_هل_اكتيف` | `sonora.asgi.ServicerContext.is_active` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_وقت_ريمينينج` | `sonora.asgi.ServicerContext.time_remaining` | دالة |
| `سونورا_اسجي_سيرفيسير_كونتيكست_ينفوكاتيون_ميتاداتا` | `sonora.asgi.ServicerContext.invocation_metadata` | دالة |
| `سونورا_بروتوكول_ب_64_وراب_ميساج` | `sonora.protocol.b64_wrap_message` | دالة |
| `سونورا_بروتوكول_ب_64_ونوراب_ميساج` | `sonora.protocol.b64_unwrap_message` | دالة |
| `سونورا_بروتوكول_بارس_مهلة` | `sonora.protocol.parse_timeout` | دالة |
| `سونورا_بروتوكول_باك_تريليرس` | `sonora.protocol.pack_trailers` | دالة |
| `سونورا_بروتوكول_ريس_فور_ستاتوس` | `sonora.protocol.raise_for_status` | دالة |
| `سونورا_بروتوكول_سيرياليز_مهلة` | `sonora.protocol.serialize_timeout` | دالة |
| `سونورا_بروتوكول_وراب_ميساج` | `sonora.protocol.wrap_message` | دالة |
| `سونورا_بروتوكول_ونباك_تريليرس` | `sonora.protocol.unpack_trailers` | دالة |
| `سونورا_بروتوكول_ونوراب_ميساج` | `sonora.protocol.unwrap_message` | دالة |
| `سونورا_بروتوكول_ونوراب_ميساج_اسجي` | `sonora.protocol.unwrap_message_asgi` | دالة |
| `سونورا_بروتوكول_ونوراب_ميساج_تدفق` | `sonora.protocol.unwrap_message_stream` | دالة |
| `سونورا_بروتوكول_ونوراب_ميساج_تدفق_اسينك` | `sonora.protocol.unwrap_message_stream_async` | دالة |
| `سونورا_بروتوكول_ويب_ربك_خطأ` | `sonora.protocol.WebRpcError` | دالة |
| `سونورا_بروتوكول_ويب_ربك_خطأ_ديتيلس` | `sonora.protocol.WebRpcError.details` | دالة |
| `سونورا_بروتوكول_ويب_ربك_خطأ_فروم_ميتاداتا` | `sonora.protocol.WebRpcError.from_metadata` | دالة |
| `سونورا_بروتوكول_ويب_ربك_خطأ_كود` | `sonora.protocol.WebRpcError.code` | دالة |
| `سونورا_بروتوكول_ينكود_هيديرس` | `sonora.protocol.encode_headers` | دالة |
| `سونورا_كلينت_استدعاء` | `sonora.client.Call` | دالة |
| `سونورا_كلينت_استدعاء_تريلينج_ميتاداتا` | `sonora.client.Call.trailing_metadata` | دالة |
| `سونورا_كلينت_استدعاء_ينيتيال_ميتاداتا` | `sonora.client.Call.initial_metadata` | دالة |
| `سونورا_كلينت_مولتيكالابل` | `sonora.client.Multicallable` | دالة |
| `سونورا_كلينت_مولتيكالابل_فوتور` | `sonora.client.Multicallable.future` | دالة |
| `سونورا_كلينت_نوت_يمبليمينتيد_مولتيكالابل` | `sonora.client.NotImplementedMulticallable` | دالة |
| `سونورا_كلينت_وناري_تدفق_استدعاء` | `sonora.client.UnaryStreamCall` | دالة |
| `سونورا_كلينت_وناري_تدفق_مولتيكالابل` | `sonora.client.UnaryStreamMulticallable` | دالة |
| `سونورا_كلينت_وناري_وناري_استدعاء` | `sonora.client.UnaryUnaryCall` | دالة |
| `سونورا_كلينت_وناري_وناري_مولتيكالابل` | `sonora.client.UnaryUnaryMulticallable` | دالة |
| `سونورا_كلينت_وناري_وناري_مولتيكالابل_ويث_استدعاء` | `sonora.client.UnaryUnaryMulticallable.with_call` | دالة |
| `سونورا_كلينت_ويب_تشانيل` | `sonora.client.WebChannel` | دالة |
| `سونورا_كلينت_ويب_تشانيل_تدفق_تدفق` | `sonora.client.WebChannel.stream_stream` | دالة |
| `سونورا_كلينت_ويب_تشانيل_تدفق_وناري` | `sonora.client.WebChannel.stream_unary` | دالة |
| `سونورا_كلينت_ويب_تشانيل_وناري_تدفق` | `sonora.client.WebChannel.unary_stream` | دالة |
| `سونورا_كلينت_ويب_تشانيل_وناري_وناري` | `sonora.client.WebChannel.unary_unary` | دالة |
| `سونورا_كلينت_ينسيكور_ويب_تشانيل` | `sonora.client.insecure_web_channel` | دالة |
| `سونورا_وسجي_جربك_WSGI` | `sonora.wsgi.grpcWSGI` | دالة |
| `سونورا_وسجي_جربك_WSGI_أضف_جينيريك_ربك_هاندليرس` | `sonora.wsgi.grpcWSGI.add_generic_rpc_handlers` | دالة |
| `سونورا_وسجي_جربك_WSGI_أضف_سيكور_بورت` | `sonora.wsgi.grpcWSGI.add_secure_port` | دالة |
| `سونورا_وسجي_جربك_WSGI_أضف_ينسيكور_بورت` | `sonora.wsgi.grpcWSGI.add_insecure_port` | دالة |
| `سونورا_وسجي_جربك_WSGI_إيقاف` | `sonora.wsgi.grpcWSGI.stop` | دالة |
| `سونورا_وسجي_جربك_WSGI_بدء` | `sonora.wsgi.grpcWSGI.start` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست` | `sonora.wsgi.ServicerContext` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_أضف_رد_نداء` | `sonora.wsgi.ServicerContext.add_callback` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ابورت` | `sonora.wsgi.ServicerContext.abort` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ابورت_ويث_ستاتوس` | `sonora.wsgi.ServicerContext.abort_with_status` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_اوث_كونتيكست` | `sonora.wsgi.ServicerContext.auth_context` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_بير` | `sonora.wsgi.ServicerContext.peer` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_بير_يدينتيتي_مفتاح` | `sonora.wsgi.ServicerContext.peer_identity_key` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_بير_يدينتيتيس` | `sonora.wsgi.ServicerContext.peer_identities` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_سيند_ينيتيال_ميتاداتا` | `sonora.wsgi.ServicerContext.send_initial_metadata` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_تريلينج_ميتاداتا` | `sonora.wsgi.ServicerContext.set_trailing_metadata` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_ديتيلس` | `sonora.wsgi.ServicerContext.set_details` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_كود` | `sonora.wsgi.ServicerContext.set_code` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_كانسيل` | `sonora.wsgi.ServicerContext.cancel` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_هل_اكتيف` | `sonora.wsgi.ServicerContext.is_active` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_وقت_ريمينينج` | `sonora.wsgi.ServicerContext.time_remaining` | دالة |
| `سونورا_وسجي_سيرفيسير_كونتيكست_ينفوكاتيون_ميتاداتا` | `sonora.wsgi.ServicerContext.invocation_metadata` | دالة |
| `سونورا_يو_استدعاء` | `sonora.aio.Call` | دالة |
| `سونورا_يو_استدعاء_تريلينج_ميتاداتا` | `sonora.aio.Call.trailing_metadata` | دالة |
| `سونورا_يو_استدعاء_ينيتيال_ميتاداتا` | `sonora.aio.Call.initial_metadata` | دالة |
| `سونورا_يو_وناري_تدفق_استدعاء` | `sonora.aio.UnaryStreamCall` | دالة |
| `سونورا_يو_وناري_تدفق_استدعاء_اقرأ` | `sonora.aio.UnaryStreamCall.read` | دالة |
| `سونورا_يو_وناري_تدفق_مولتيكالابل` | `sonora.aio.UnaryStreamMulticallable` | دالة |
| `سونورا_يو_وناري_وناري_استدعاء` | `sonora.aio.UnaryUnaryCall` | دالة |
| `سونورا_يو_وناري_وناري_مولتيكالابل` | `sonora.aio.UnaryUnaryMulticallable` | دالة |
| `سونورا_يو_ويب_تشانيل` | `sonora.aio.WebChannel` | دالة |
| `سونورا_يو_ويب_تشانيل_تدفق_تدفق` | `sonora.aio.WebChannel.stream_stream` | دالة |
| `سونورا_يو_ويب_تشانيل_تدفق_وناري` | `sonora.aio.WebChannel.stream_unary` | دالة |
| `سونورا_يو_ويب_تشانيل_وناري_تدفق` | `sonora.aio.WebChannel.unary_stream` | دالة |
| `سونورا_يو_ويب_تشانيل_وناري_وناري` | `sonora.aio.WebChannel.unary_unary` | دالة |
| `سونورا_يو_ينسيكور_ويب_تشانيل` | `sonora.aio.insecure_web_channel` | دالة |
