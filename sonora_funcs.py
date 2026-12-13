"""مولّد تلقائياً — مكتبة sonora لـ APL.

مكتبة sonora للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sonora، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SONORA_FUNCS = {
    "سونورا_اسجي_انيكست": "sonora.asgi.anext",
    "سونورا_اسجي_جربك_ASGI": "sonora.asgi.grpcASGI",
    "سونورا_اسجي_جربك_ASGI_أضف_جينيريك_ربك_هاندليرس": "sonora.asgi.grpcASGI.add_generic_rpc_handlers",
    "سونورا_اسجي_جربك_ASGI_أضف_سيكور_بورت": "sonora.asgi.grpcASGI.add_secure_port",
    "سونورا_اسجي_جربك_ASGI_أضف_ينسيكور_بورت": "sonora.asgi.grpcASGI.add_insecure_port",
    "سونورا_اسجي_جربك_ASGI_إيقاف": "sonora.asgi.grpcASGI.stop",
    "سونورا_اسجي_جربك_ASGI_بدء": "sonora.asgi.grpcASGI.start",
    "سونورا_اسجي_سيرفيسير_كونتيكست": "sonora.asgi.ServicerContext",
    "سونورا_اسجي_سيرفيسير_كونتيكست_أضف_رد_نداء": "sonora.asgi.ServicerContext.add_callback",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ابورت": "sonora.asgi.ServicerContext.abort",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ابورت_ويث_ستاتوس": "sonora.asgi.ServicerContext.abort_with_status",
    "سونورا_اسجي_سيرفيسير_كونتيكست_اوث_كونتيكست": "sonora.asgi.ServicerContext.auth_context",
    "سونورا_اسجي_سيرفيسير_كونتيكست_بير": "sonora.asgi.ServicerContext.peer",
    "سونورا_اسجي_سيرفيسير_كونتيكست_بير_يدينتيتي_مفتاح": "sonora.asgi.ServicerContext.peer_identity_key",
    "سونورا_اسجي_سيرفيسير_كونتيكست_بير_يدينتيتيس": "sonora.asgi.ServicerContext.peer_identities",
    "سونورا_اسجي_سيرفيسير_كونتيكست_سيند_ينيتيال_ميتاداتا": "sonora.asgi.ServicerContext.send_initial_metadata",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_تريلينج_ميتاداتا": "sonora.asgi.ServicerContext.set_trailing_metadata",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_ديتيلس": "sonora.asgi.ServicerContext.set_details",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ضبط_كود": "sonora.asgi.ServicerContext.set_code",
    "سونورا_اسجي_سيرفيسير_كونتيكست_كانسيل": "sonora.asgi.ServicerContext.cancel",
    "سونورا_اسجي_سيرفيسير_كونتيكست_هل_اكتيف": "sonora.asgi.ServicerContext.is_active",
    "سونورا_اسجي_سيرفيسير_كونتيكست_وقت_ريمينينج": "sonora.asgi.ServicerContext.time_remaining",
    "سونورا_اسجي_سيرفيسير_كونتيكست_ينفوكاتيون_ميتاداتا": "sonora.asgi.ServicerContext.invocation_metadata",
    "سونورا_بروتوكول_ب_64_وراب_ميساج": "sonora.protocol.b64_wrap_message",
    "سونورا_بروتوكول_ب_64_ونوراب_ميساج": "sonora.protocol.b64_unwrap_message",
    "سونورا_بروتوكول_بارس_مهلة": "sonora.protocol.parse_timeout",
    "سونورا_بروتوكول_باك_تريليرس": "sonora.protocol.pack_trailers",
    "سونورا_بروتوكول_ريس_فور_ستاتوس": "sonora.protocol.raise_for_status",
    "سونورا_بروتوكول_سيرياليز_مهلة": "sonora.protocol.serialize_timeout",
    "سونورا_بروتوكول_وراب_ميساج": "sonora.protocol.wrap_message",
    "سونورا_بروتوكول_ونباك_تريليرس": "sonora.protocol.unpack_trailers",
    "سونورا_بروتوكول_ونوراب_ميساج": "sonora.protocol.unwrap_message",
    "سونورا_بروتوكول_ونوراب_ميساج_اسجي": "sonora.protocol.unwrap_message_asgi",
    "سونورا_بروتوكول_ونوراب_ميساج_تدفق": "sonora.protocol.unwrap_message_stream",
    "سونورا_بروتوكول_ونوراب_ميساج_تدفق_اسينك": "sonora.protocol.unwrap_message_stream_async",
    "سونورا_بروتوكول_ويب_ربك_خطأ": "sonora.protocol.WebRpcError",
    "سونورا_بروتوكول_ويب_ربك_خطأ_ديتيلس": "sonora.protocol.WebRpcError.details",
    "سونورا_بروتوكول_ويب_ربك_خطأ_فروم_ميتاداتا": "sonora.protocol.WebRpcError.from_metadata",
    "سونورا_بروتوكول_ويب_ربك_خطأ_كود": "sonora.protocol.WebRpcError.code",
    "سونورا_بروتوكول_ينكود_هيديرس": "sonora.protocol.encode_headers",
    "سونورا_كلينت_استدعاء": "sonora.client.Call",
    "سونورا_كلينت_استدعاء_تريلينج_ميتاداتا": "sonora.client.Call.trailing_metadata",
    "سونورا_كلينت_استدعاء_ينيتيال_ميتاداتا": "sonora.client.Call.initial_metadata",
    "سونورا_كلينت_مولتيكالابل": "sonora.client.Multicallable",
    "سونورا_كلينت_مولتيكالابل_فوتور": "sonora.client.Multicallable.future",
    "سونورا_كلينت_نوت_يمبليمينتيد_مولتيكالابل": "sonora.client.NotImplementedMulticallable",
    "سونورا_كلينت_وناري_تدفق_استدعاء": "sonora.client.UnaryStreamCall",
    "سونورا_كلينت_وناري_تدفق_مولتيكالابل": "sonora.client.UnaryStreamMulticallable",
    "سونورا_كلينت_وناري_وناري_استدعاء": "sonora.client.UnaryUnaryCall",
    "سونورا_كلينت_وناري_وناري_مولتيكالابل": "sonora.client.UnaryUnaryMulticallable",
    "سونورا_كلينت_وناري_وناري_مولتيكالابل_ويث_استدعاء": "sonora.client.UnaryUnaryMulticallable.with_call",
    "سونورا_كلينت_ويب_تشانيل": "sonora.client.WebChannel",
    "سونورا_كلينت_ويب_تشانيل_تدفق_تدفق": "sonora.client.WebChannel.stream_stream",
    "سونورا_كلينت_ويب_تشانيل_تدفق_وناري": "sonora.client.WebChannel.stream_unary",
    "سونورا_كلينت_ويب_تشانيل_وناري_تدفق": "sonora.client.WebChannel.unary_stream",
    "سونورا_كلينت_ويب_تشانيل_وناري_وناري": "sonora.client.WebChannel.unary_unary",
    "سونورا_كلينت_ينسيكور_ويب_تشانيل": "sonora.client.insecure_web_channel",
    "سونورا_وسجي_جربك_WSGI": "sonora.wsgi.grpcWSGI",
    "سونورا_وسجي_جربك_WSGI_أضف_جينيريك_ربك_هاندليرس": "sonora.wsgi.grpcWSGI.add_generic_rpc_handlers",
    "سونورا_وسجي_جربك_WSGI_أضف_سيكور_بورت": "sonora.wsgi.grpcWSGI.add_secure_port",
    "سونورا_وسجي_جربك_WSGI_أضف_ينسيكور_بورت": "sonora.wsgi.grpcWSGI.add_insecure_port",
    "سونورا_وسجي_جربك_WSGI_إيقاف": "sonora.wsgi.grpcWSGI.stop",
    "سونورا_وسجي_جربك_WSGI_بدء": "sonora.wsgi.grpcWSGI.start",
    "سونورا_وسجي_سيرفيسير_كونتيكست": "sonora.wsgi.ServicerContext",
    "سونورا_وسجي_سيرفيسير_كونتيكست_أضف_رد_نداء": "sonora.wsgi.ServicerContext.add_callback",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ابورت": "sonora.wsgi.ServicerContext.abort",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ابورت_ويث_ستاتوس": "sonora.wsgi.ServicerContext.abort_with_status",
    "سونورا_وسجي_سيرفيسير_كونتيكست_اوث_كونتيكست": "sonora.wsgi.ServicerContext.auth_context",
    "سونورا_وسجي_سيرفيسير_كونتيكست_بير": "sonora.wsgi.ServicerContext.peer",
    "سونورا_وسجي_سيرفيسير_كونتيكست_بير_يدينتيتي_مفتاح": "sonora.wsgi.ServicerContext.peer_identity_key",
    "سونورا_وسجي_سيرفيسير_كونتيكست_بير_يدينتيتيس": "sonora.wsgi.ServicerContext.peer_identities",
    "سونورا_وسجي_سيرفيسير_كونتيكست_سيند_ينيتيال_ميتاداتا": "sonora.wsgi.ServicerContext.send_initial_metadata",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_تريلينج_ميتاداتا": "sonora.wsgi.ServicerContext.set_trailing_metadata",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_ديتيلس": "sonora.wsgi.ServicerContext.set_details",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ضبط_كود": "sonora.wsgi.ServicerContext.set_code",
    "سونورا_وسجي_سيرفيسير_كونتيكست_كانسيل": "sonora.wsgi.ServicerContext.cancel",
    "سونورا_وسجي_سيرفيسير_كونتيكست_هل_اكتيف": "sonora.wsgi.ServicerContext.is_active",
    "سونورا_وسجي_سيرفيسير_كونتيكست_وقت_ريمينينج": "sonora.wsgi.ServicerContext.time_remaining",
    "سونورا_وسجي_سيرفيسير_كونتيكست_ينفوكاتيون_ميتاداتا": "sonora.wsgi.ServicerContext.invocation_metadata",
    "سونورا_يو_استدعاء": "sonora.aio.Call",
    "سونورا_يو_استدعاء_تريلينج_ميتاداتا": "sonora.aio.Call.trailing_metadata",
    "سونورا_يو_استدعاء_ينيتيال_ميتاداتا": "sonora.aio.Call.initial_metadata",
    "سونورا_يو_وناري_تدفق_استدعاء": "sonora.aio.UnaryStreamCall",
    "سونورا_يو_وناري_تدفق_استدعاء_اقرأ": "sonora.aio.UnaryStreamCall.read",
    "سونورا_يو_وناري_تدفق_مولتيكالابل": "sonora.aio.UnaryStreamMulticallable",
    "سونورا_يو_وناري_وناري_استدعاء": "sonora.aio.UnaryUnaryCall",
    "سونورا_يو_وناري_وناري_مولتيكالابل": "sonora.aio.UnaryUnaryMulticallable",
    "سونورا_يو_ويب_تشانيل": "sonora.aio.WebChannel",
    "سونورا_يو_ويب_تشانيل_تدفق_تدفق": "sonora.aio.WebChannel.stream_stream",
    "سونورا_يو_ويب_تشانيل_تدفق_وناري": "sonora.aio.WebChannel.stream_unary",
    "سونورا_يو_ويب_تشانيل_وناري_تدفق": "sonora.aio.WebChannel.unary_stream",
    "سونورا_يو_ويب_تشانيل_وناري_وناري": "sonora.aio.WebChannel.unary_unary",
    "سونورا_يو_ينسيكور_ويب_تشانيل": "sonora.aio.insecure_web_channel",
}

SONORA_CONSTS = {
}

IMPORT_MODULES = ['sonora', 'sonora.aio', 'sonora.asgi', 'sonora.client', 'sonora.protocol', 'sonora.wsgi']
IMPORT_CHECK = r"(?<![\w.])(?:sonora)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SONORA_HELP = [
    "# sonora - مكتبة sonora للغة APL",
]

_SONORA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sonora_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SONORA_CONSTS:
        return SONORA_CONSTS[word]
    if word in SONORA_FUNCS:
        return SONORA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SONORA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SONORA_TOKEN.sub(_sonora_replace, text)
