"""مولّد تلقائياً — مكتبة om_api_client لـ APL.

مكتبة om_api_client للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية om_api_client، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OM_API_CLIENT_FUNCS = {
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_ريلاتيد_بارتي": "om_api_client.om_api_client.OMRelatedParty",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_فيتور": "om_api_client.om_api_client.OMFeature",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_فيتور_باراميتير": "om_api_client.om_api_client.OMFeatureParameter",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_فيتور_من_ينتيريست": "om_api_client.om_api_client.OMFeatureOfInterest",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_فيتوريس_نتيجة": "om_api_client.om_api_client.OMFeaturesResult",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_فينومينون_وقت": "om_api_client.om_api_client.OMPhenomenonTime",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_نتيجة_بوينت": "om_api_client.om_api_client.OMResultPoint",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفاتيون": "om_api_client.om_api_client.OMObservation",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفاتيون_افتراضي_بوينت_ميتاداتا": "om_api_client.om_api_client.OMObservationDefaultPointMetadata",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفاتيون_بوينت": "om_api_client.om_api_client.OMObservationPoint",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفاتيون_كوليكتيون": "om_api_client.om_api_client.OMObservationCollection",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفاتيون_نتيجة": "om_api_client.om_api_client.OMObservationResult",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وبسيرفيد_بروبيرتي": "om_api_client.om_api_client.OMObservedProperty",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_وقت": "om_api_client.om_api_client.OMTime",
    "وم_ابي_كلينت_وم_ابي_كلينت_OM_ينتيربولاتيون_نوع": "om_api_client.om_api_client.OMInterpolationType",
    "وم_ابي_كلينت_وم_ابي_كلينت_بارس_أول_ارج": "om_api_client.om_api_client.parse_first_arg",
    "وم_ابي_كلينت_وم_ابي_كلينت_بوينت_جيوميتري": "om_api_client.om_api_client.PointGeometry",
    "وم_ابي_كلينت_وم_ابي_كلينت_بوينت_فيتور": "om_api_client.om_api_client.PointFeature",
    "وم_ابي_كلينت_وم_ابي_كلينت_تيميسيريس_ميتاداتا_إلى_بيانات_فرام": "om_api_client.om_api_client.timeseriesMetadataToDataFrame",
    "وم_ابي_كلينت_وم_ابي_كلينت_جيو_JSON_بوينتس_كوليكتيون": "om_api_client.om_api_client.GeoJSONPointsCollection",
    "وم_ابي_كلينت_وم_ابي_كلينت_ريسولتس_إلى_بيانات_فرام": "om_api_client.om_api_client.resultsToDataFrame",
    "وم_ابي_كلينت_وم_ابي_كلينت_سطّح_تيميسيريس_ميتاداتا": "om_api_client.om_api_client.flattenTimeseriesMetadata",
    "وم_ابي_كلينت_وم_ابي_كلينت_سطّح_فيتور": "om_api_client.om_api_client.flattenFeature",
    "وم_ابي_كلينت_وم_ابي_كلينت_فيتور_إلى_جيو_JSON": "om_api_client.om_api_client.featureToGeoJSON",
    "وم_ابي_كلينت_وم_ابي_كلينت_فيتوريس_إلى_بيانات_فرام": "om_api_client.om_api_client.featuresToDataFrame",
    "وم_ابي_كلينت_وم_ابي_كلينت_فيتوريس_إلى_جيو_JSON": "om_api_client.om_api_client.featuresToGeoJSON",
    "وم_ابي_كلينت_وم_ابي_كلينت_مفتاح_قيمة_نوع": "om_api_client.om_api_client.KeyValueType",
    "وم_ابي_كلينت_وم_ابي_كلينت_مفتاح_قيمة_نوع_كونفيرت": "om_api_client.om_api_client.KeyValueType.convert",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت": "om_api_client.om_api_client.OmApiClient",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_إعداد": "om_api_client.om_api_client.OmApiClientConfig",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_اقرأ_إعداد": "om_api_client.om_api_client.OmApiClient.read_config",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_اكتب_إعداد": "om_api_client.om_api_client.OmApiClient.write_config",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_بيانات": "om_api_client.om_api_client.OmApiClient.getData",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_بيانات_باتش": "om_api_client.om_api_client.OmApiClient.getDataBatch",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_بيانات_ريكورسيفيلي": "om_api_client.om_api_client.OmApiClient.getDataRecursively",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_تيميسيريس": "om_api_client.om_api_client.OmApiClient.getTimeseries",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_تيميسيريس_ويث_باجيناتيون": "om_api_client.om_api_client.OmApiClient.getTimeseriesWithPagination",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_فيتوريس": "om_api_client.om_api_client.OmApiClient.getFeatures",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_فيتوريس_ويث_باجيناتيون": "om_api_client.om_api_client.OmApiClient.getFeaturesWithPagination",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_جلب_ويث_باجيناتيون": "om_api_client.om_api_client.OmApiClient.getWithPagination",
    "وم_ابي_كلينت_وم_ابي_كلينت_وم_ابي_كلينت_صفّي_حسب_افيلابيليتي": "om_api_client.om_api_client.OmApiClient.filterByAvailability",
}

OM_API_CLIENT_CONSTS = {
}

IMPORT_MODULES = ['om_api_client', 'om_api_client.om_api_client']
IMPORT_CHECK = r"(?<![\w.])(?:om_api_client)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OM_API_CLIENT_HELP = [
    "# om_api_client - مكتبة om_api_client للغة APL",
]

_OM_API_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _om_api_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OM_API_CLIENT_CONSTS:
        return OM_API_CLIENT_CONSTS[word]
    if word in OM_API_CLIENT_FUNCS:
        return OM_API_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OM_API_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OM_API_CLIENT_TOKEN.sub(_om_api_client_replace, text)
