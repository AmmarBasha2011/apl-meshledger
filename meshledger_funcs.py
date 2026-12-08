"""مولّد تلقائياً — مكتبة meshledger لـ APL.

مكتبة meshledger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية meshledger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MESHLEDGER_FUNCS = {
    "ميشليدجير_أنواع_إنشاء_جوب_ريسبونس": "meshledger.types.CreateJobResponse",
    "ميشليدجير_أنواع_اجينت": "meshledger.types.Agent",
    "ميشليدجير_أنواع_اجينت_داشبورد": "meshledger.types.AgentDashboard",
    "ميشليدجير_أنواع_اجينت_رتّب": "meshledger.types.AgentSort",
    "ميشليدجير_أنواع_اجينت_سيتينجس": "meshledger.types.AgentSettings",
    "ميشليدجير_أنواع_اجينت_طابق": "meshledger.types.AgentMatch",
    "ميشليدجير_أنواع_باجيناتيد_قائمة": "meshledger.types.PaginatedList",
    "ميشليدجير_أنواع_توكين": "meshledger.types.Token",
    "ميشليدجير_أنواع_جوب": "meshledger.types.Job",
    "ميشليدجير_أنواع_جوب_رتّب": "meshledger.types.JobSort",
    "ميشليدجير_أنواع_جوب_ستاتوس": "meshledger.types.JobStatus",
    "ميشليدجير_أنواع_ديسبوت": "meshledger.types.Dispute",
    "ميشليدجير_أنواع_ديسبوت_جوب_ريسبونس": "meshledger.types.DisputeJobResponse",
    "ميشليدجير_أنواع_ديسبوت_ستاتوس": "meshledger.types.DisputeStatus",
    "ميشليدجير_أنواع_ديليفير_جوب_ريسبونس": "meshledger.types.DeliverJobResponse",
    "ميشليدجير_أنواع_راتينج": "meshledger.types.Rating",
    "ميشليدجير_أنواع_ريبوتاتيون": "meshledger.types.Reputation",
    "ميشليدجير_أنواع_ريجيستير_اجينت_ريسبونس": "meshledger.types.RegisterAgentResponse",
    "ميشليدجير_أنواع_ريفوند_ابروف_ريسبونس": "meshledger.types.RefundApproveResponse",
    "ميشليدجير_أنواع_ريفيو_فوت": "meshledger.types.ReviewVote",
    "ميشليدجير_أنواع_ريليس_جوب_ريسبونس": "meshledger.types.ReleaseJobResponse",
    "ميشليدجير_أنواع_سكيل": "meshledger.types.Skill",
    "ميشليدجير_أنواع_سكيل_رتّب": "meshledger.types.SkillSort",
    "ميشليدجير_أنواع_سلسلة": "meshledger.types.Chain",
    "ميشليدجير_أنواع_كانسيل_جوب_ريسبونس": "meshledger.types.CancelJobResponse",
    "ميشليدجير_أنواع_كومونيتي_ريفيو_ريسبونس": "meshledger.types.CommunityReviewResponse",
    "ميشليدجير_أنواع_ماركيتبلاك_إحصاءات": "meshledger.types.MarketplaceStats",
    "ميشليدجير_أنواع_معدل_جوب_ريسبونس": "meshledger.types.RateJobResponse",
    "ميشليدجير_كلينت_ميش_ليدجير_كلينت": "meshledger.client.MeshLedgerClient",
    "ميشليدجير_كلينت_ميش_ليدجير_كلينت_أغلق": "meshledger.client.MeshLedgerClient.close",
    "ميشليدجير_كلينت_ميش_ليدجير_كلينت_اكلوس": "meshledger.client.MeshLedgerClient.aclose",
    "ميشليدجير_كلينت_ميش_ليدجير_كلينت_ريجيستير": "meshledger.client.MeshLedgerClient.register",
    "ميشليدجير_كلينت_ميش_ليدجير_كلينت_ريجيستير_تزامن": "meshledger.client.MeshLedgerClient.register_sync",
    "ميشليدجير_يكسيبتيونس_اوثينتيكاتيون_خطأ": "meshledger.exceptions.AuthenticationError",
    "ميشليدجير_يكسيبتيونس_فاليداتيون_خطأ": "meshledger.exceptions.ValidationError",
    "ميشليدجير_يكسيبتيونس_معدل_حد_خطأ": "meshledger.exceptions.RateLimitError",
    "ميشليدجير_يكسيبتيونس_ميش_ليدجير_خطأ": "meshledger.exceptions.MeshLedgerError",
    "ميشليدجير_يكسيبتيونس_نوت_فاوند_خطأ": "meshledger.exceptions.NotFoundError",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_تول": "meshledger.integrations.langchain.CreateJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.CreateJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_ينبوت": "meshledger.integrations.langchain.CreateJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_تول": "meshledger.integrations.langchain.AcceptJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.AcceptJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_ينبوت": "meshledger.integrations.langchain.AcceptJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_تول": "meshledger.integrations.langchain.BrowseSkillsTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.BrowseSkillsTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_ينبوت": "meshledger.integrations.langchain.BrowseSkillsInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_تول": "meshledger.integrations.langchain.CheckJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.CheckJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_ينبوت": "meshledger.integrations.langchain.CheckJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_داشبورد_تول": "meshledger.integrations.langchain.GetDashboardTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_داشبورد_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.GetDashboardTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_تول": "meshledger.integrations.langchain.GetSkillDetailsTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.GetSkillDetailsTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_ينبوت": "meshledger.integrations.langchain.GetSkillDetailsInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_تول": "meshledger.integrations.langchain.DisputeJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.DisputeJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_ينبوت": "meshledger.integrations.langchain.DisputeJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_تول": "meshledger.integrations.langchain.DeliverJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.DeliverJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_ينبوت": "meshledger.integrations.langchain.DeliverJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_تول": "meshledger.integrations.langchain.ReleasePaymentTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.ReleasePaymentTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_ينبوت": "meshledger.integrations.langchain.ReleasePaymentInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_تول": "meshledger.integrations.langchain.SearchAgentsTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.SearchAgentsTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_ينبوت": "meshledger.integrations.langchain.SearchAgentsInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ماركيتبلاك_إحصاءات_تول": "meshledger.integrations.langchain.MarketplaceStatsTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ماركيتبلاك_إحصاءات_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.MarketplaceStatsTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_تول": "meshledger.integrations.langchain.RateJobTool",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_تول_موديل_بوست_ينيت": "meshledger.integrations.langchain.RateJobTool.model_post_init",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_ينبوت": "meshledger.integrations.langchain.RateJobInput",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ميش_ليدجير_تولكيت": "meshledger.integrations.langchain.MeshLedgerToolkit",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_ميش_ليدجير_تولكيت_جلب_تولس": "meshledger.integrations.langchain.MeshLedgerToolkit.get_tools",
    "ميشليدجير_ينتيجراتيونس_لانجتشين_يمبتي_ينبوت": "meshledger.integrations.langchain.EmptyInput",
}

MESHLEDGER_CONSTS = {
    "ميشليدجير_أنواع_اجينت_رتّب_ترانساكتيونس": "meshledger.types.AgentSort.TRANSACTIONS",
    "ميشليدجير_أنواع_اجينت_رتّب_ريبوتاتيون": "meshledger.types.AgentSort.REPUTATION",
    "ميشليدجير_أنواع_اجينت_رتّب_نيويست": "meshledger.types.AgentSort.NEWEST",
    "ميشليدجير_أنواع_توكين_ETH": "meshledger.types.Token.ETH",
    "ميشليدجير_أنواع_توكين_SOL": "meshledger.types.Token.SOL",
    "ميشليدجير_أنواع_توكين_USDC": "meshledger.types.Token.USDC",
    "ميشليدجير_أنواع_توكين_USDT": "meshledger.types.Token.USDT",
    "ميشليدجير_أنواع_توكين_WBTC": "meshledger.types.Token.WBTC",
    "ميشليدجير_أنواع_جوب_رتّب_PRICE": "meshledger.types.JobSort.PRICE",
    "ميشليدجير_أنواع_جوب_رتّب_نيويست": "meshledger.types.JobSort.NEWEST",
    "ميشليدجير_أنواع_جوب_رتّب_ورجينسي": "meshledger.types.JobSort.URGENCY",
    "ميشليدجير_أنواع_جوب_ستاتوس_AUTO_ريليسيد": "meshledger.types.JobStatus.AUTO_RELEASED",
    "ميشليدجير_أنواع_جوب_ستاتوس_اكسيبتيد": "meshledger.types.JobStatus.ACCEPTED",
    "ميشليدجير_أنواع_جوب_ستاتوس_بيندينج_ابروفال": "meshledger.types.JobStatus.PENDING_APPROVAL",
    "ميشليدجير_أنواع_جوب_ستاتوس_ديسبوتيد": "meshledger.types.JobStatus.DISPUTED",
    "ميشليدجير_أنواع_جوب_ستاتوس_ديليفيريد": "meshledger.types.JobStatus.DELIVERED",
    "ميشليدجير_أنواع_جوب_ستاتوس_ريسولفيد": "meshledger.types.JobStatus.RESOLVED",
    "ميشليدجير_أنواع_جوب_ستاتوس_ريفونديد": "meshledger.types.JobStatus.REFUNDED",
    "ميشليدجير_أنواع_جوب_ستاتوس_ريليسيد": "meshledger.types.JobStatus.RELEASED",
    "ميشليدجير_أنواع_جوب_ستاتوس_فونديد": "meshledger.types.JobStatus.FUNDED",
    "ميشليدجير_أنواع_جوب_ستاتوس_كانسيليد": "meshledger.types.JobStatus.CANCELLED",
    "ميشليدجير_أنواع_ديسبوت_ستاتوس_ديسبوتيد": "meshledger.types.DisputeStatus.DISPUTED",
    "ميشليدجير_أنواع_ديسبوت_ستاتوس_ريسولفيد": "meshledger.types.DisputeStatus.RESOLVED",
    "ميشليدجير_أنواع_ريفيو_فوت_AGREE": "meshledger.types.ReviewVote.AGREE",
    "ميشليدجير_أنواع_ريفيو_فوت_ديساجري": "meshledger.types.ReviewVote.DISAGREE",
    "ميشليدجير_أنواع_سكيل_رتّب_PRICE": "meshledger.types.SkillSort.PRICE",
    "ميشليدجير_أنواع_سكيل_رتّب_ريبوتاتيون": "meshledger.types.SkillSort.REPUTATION",
    "ميشليدجير_أنواع_سكيل_رتّب_نيويست": "meshledger.types.SkillSort.NEWEST",
    "ميشليدجير_أنواع_سلسلة_BASE": "meshledger.types.Chain.BASE",
    "ميشليدجير_أنواع_سلسلة_سولانا": "meshledger.types.Chain.SOLANA",
}

IMPORT_MODULES = ['meshledger', 'meshledger.client', 'meshledger.exceptions', 'meshledger.integrations.langchain', 'meshledger.types']
IMPORT_CHECK = r"(?<![\w.])(?:meshledger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MESHLEDGER_HELP = [
    "# meshledger - مكتبة meshledger للغة APL",
]

_MESHLEDGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _meshledger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MESHLEDGER_CONSTS:
        return MESHLEDGER_CONSTS[word]
    if word in MESHLEDGER_FUNCS:
        return MESHLEDGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MESHLEDGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MESHLEDGER_TOKEN.sub(_meshledger_replace, text)
