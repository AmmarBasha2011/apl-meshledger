# مكتبة meshledger للغة APL

مكتبة meshledger للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `meshledger`.

## التثبيت

```
عمار مكتبة تحميل meshledger
```

أو من داخل مشروعك:

```apl
استورد meshledger
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `meshledger`، فلازم تكون متسطبة:

```
pip install meshledger
```

## الكلمات اللي بتضيفها

**105 عنصراً عربياً** (الدوال: 75، الثوابت: 30).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميشليدجير_أنواع_إنشاء_جوب_ريسبونس` | `meshledger.types.CreateJobResponse` | دالة |
| `ميشليدجير_أنواع_اجينت` | `meshledger.types.Agent` | دالة |
| `ميشليدجير_أنواع_اجينت_داشبورد` | `meshledger.types.AgentDashboard` | دالة |
| `ميشليدجير_أنواع_اجينت_رتّب` | `meshledger.types.AgentSort` | دالة |
| `ميشليدجير_أنواع_اجينت_سيتينجس` | `meshledger.types.AgentSettings` | دالة |
| `ميشليدجير_أنواع_اجينت_طابق` | `meshledger.types.AgentMatch` | دالة |
| `ميشليدجير_أنواع_باجيناتيد_قائمة` | `meshledger.types.PaginatedList` | دالة |
| `ميشليدجير_أنواع_توكين` | `meshledger.types.Token` | دالة |
| `ميشليدجير_أنواع_جوب` | `meshledger.types.Job` | دالة |
| `ميشليدجير_أنواع_جوب_رتّب` | `meshledger.types.JobSort` | دالة |
| `ميشليدجير_أنواع_جوب_ستاتوس` | `meshledger.types.JobStatus` | دالة |
| `ميشليدجير_أنواع_ديسبوت` | `meshledger.types.Dispute` | دالة |
| `ميشليدجير_أنواع_ديسبوت_جوب_ريسبونس` | `meshledger.types.DisputeJobResponse` | دالة |
| `ميشليدجير_أنواع_ديسبوت_ستاتوس` | `meshledger.types.DisputeStatus` | دالة |
| `ميشليدجير_أنواع_ديليفير_جوب_ريسبونس` | `meshledger.types.DeliverJobResponse` | دالة |
| `ميشليدجير_أنواع_راتينج` | `meshledger.types.Rating` | دالة |
| `ميشليدجير_أنواع_ريبوتاتيون` | `meshledger.types.Reputation` | دالة |
| `ميشليدجير_أنواع_ريجيستير_اجينت_ريسبونس` | `meshledger.types.RegisterAgentResponse` | دالة |
| `ميشليدجير_أنواع_ريفوند_ابروف_ريسبونس` | `meshledger.types.RefundApproveResponse` | دالة |
| `ميشليدجير_أنواع_ريفيو_فوت` | `meshledger.types.ReviewVote` | دالة |
| `ميشليدجير_أنواع_ريليس_جوب_ريسبونس` | `meshledger.types.ReleaseJobResponse` | دالة |
| `ميشليدجير_أنواع_سكيل` | `meshledger.types.Skill` | دالة |
| `ميشليدجير_أنواع_سكيل_رتّب` | `meshledger.types.SkillSort` | دالة |
| `ميشليدجير_أنواع_سلسلة` | `meshledger.types.Chain` | دالة |
| `ميشليدجير_أنواع_كانسيل_جوب_ريسبونس` | `meshledger.types.CancelJobResponse` | دالة |
| `ميشليدجير_أنواع_كومونيتي_ريفيو_ريسبونس` | `meshledger.types.CommunityReviewResponse` | دالة |
| `ميشليدجير_أنواع_ماركيتبلاك_إحصاءات` | `meshledger.types.MarketplaceStats` | دالة |
| `ميشليدجير_أنواع_معدل_جوب_ريسبونس` | `meshledger.types.RateJobResponse` | دالة |
| `ميشليدجير_كلينت_ميش_ليدجير_كلينت` | `meshledger.client.MeshLedgerClient` | دالة |
| `ميشليدجير_كلينت_ميش_ليدجير_كلينت_أغلق` | `meshledger.client.MeshLedgerClient.close` | دالة |
| `ميشليدجير_كلينت_ميش_ليدجير_كلينت_اكلوس` | `meshledger.client.MeshLedgerClient.aclose` | دالة |
| `ميشليدجير_كلينت_ميش_ليدجير_كلينت_ريجيستير` | `meshledger.client.MeshLedgerClient.register` | دالة |
| `ميشليدجير_كلينت_ميش_ليدجير_كلينت_ريجيستير_تزامن` | `meshledger.client.MeshLedgerClient.register_sync` | دالة |
| `ميشليدجير_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `meshledger.exceptions.AuthenticationError` | دالة |
| `ميشليدجير_يكسيبتيونس_فاليداتيون_خطأ` | `meshledger.exceptions.ValidationError` | دالة |
| `ميشليدجير_يكسيبتيونس_معدل_حد_خطأ` | `meshledger.exceptions.RateLimitError` | دالة |
| `ميشليدجير_يكسيبتيونس_ميش_ليدجير_خطأ` | `meshledger.exceptions.MeshLedgerError` | دالة |
| `ميشليدجير_يكسيبتيونس_نوت_فاوند_خطأ` | `meshledger.exceptions.NotFoundError` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_تول` | `meshledger.integrations.langchain.CreateJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.CreateJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_إنشاء_جوب_ينبوت` | `meshledger.integrations.langchain.CreateJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_تول` | `meshledger.integrations.langchain.AcceptJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.AcceptJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_اكسيبت_جوب_ينبوت` | `meshledger.integrations.langchain.AcceptJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_تول` | `meshledger.integrations.langchain.BrowseSkillsTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.BrowseSkillsTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_بروس_سكيلس_ينبوت` | `meshledger.integrations.langchain.BrowseSkillsInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_تول` | `meshledger.integrations.langchain.CheckJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.CheckJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_تشيك_جوب_ينبوت` | `meshledger.integrations.langchain.CheckJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_داشبورد_تول` | `meshledger.integrations.langchain.GetDashboardTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_داشبورد_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.GetDashboardTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_تول` | `meshledger.integrations.langchain.GetSkillDetailsTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.GetSkillDetailsTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_جلب_سكيل_ديتيلس_ينبوت` | `meshledger.integrations.langchain.GetSkillDetailsInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_تول` | `meshledger.integrations.langchain.DisputeJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.DisputeJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديسبوت_جوب_ينبوت` | `meshledger.integrations.langchain.DisputeJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_تول` | `meshledger.integrations.langchain.DeliverJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.DeliverJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ديليفير_جوب_ينبوت` | `meshledger.integrations.langchain.DeliverJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_تول` | `meshledger.integrations.langchain.ReleasePaymentTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.ReleasePaymentTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ريليس_بيمينت_ينبوت` | `meshledger.integrations.langchain.ReleasePaymentInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_تول` | `meshledger.integrations.langchain.SearchAgentsTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.SearchAgentsTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_سيرتش_اجينتس_ينبوت` | `meshledger.integrations.langchain.SearchAgentsInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ماركيتبلاك_إحصاءات_تول` | `meshledger.integrations.langchain.MarketplaceStatsTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ماركيتبلاك_إحصاءات_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.MarketplaceStatsTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_تول` | `meshledger.integrations.langchain.RateJobTool` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_تول_موديل_بوست_ينيت` | `meshledger.integrations.langchain.RateJobTool.model_post_init` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_معدل_جوب_ينبوت` | `meshledger.integrations.langchain.RateJobInput` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ميش_ليدجير_تولكيت` | `meshledger.integrations.langchain.MeshLedgerToolkit` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_ميش_ليدجير_تولكيت_جلب_تولس` | `meshledger.integrations.langchain.MeshLedgerToolkit.get_tools` | دالة |
| `ميشليدجير_ينتيجراتيونس_لانجتشين_يمبتي_ينبوت` | `meshledger.integrations.langchain.EmptyInput` | دالة |
| `ميشليدجير_أنواع_اجينت_رتّب_ترانساكتيونس` | `meshledger.types.AgentSort.TRANSACTIONS` | ثابت |
| `ميشليدجير_أنواع_اجينت_رتّب_ريبوتاتيون` | `meshledger.types.AgentSort.REPUTATION` | ثابت |
| `ميشليدجير_أنواع_اجينت_رتّب_نيويست` | `meshledger.types.AgentSort.NEWEST` | ثابت |
| `ميشليدجير_أنواع_توكين_ETH` | `meshledger.types.Token.ETH` | ثابت |
| `ميشليدجير_أنواع_توكين_SOL` | `meshledger.types.Token.SOL` | ثابت |
| `ميشليدجير_أنواع_توكين_USDC` | `meshledger.types.Token.USDC` | ثابت |
| `ميشليدجير_أنواع_توكين_USDT` | `meshledger.types.Token.USDT` | ثابت |
| `ميشليدجير_أنواع_توكين_WBTC` | `meshledger.types.Token.WBTC` | ثابت |
| `ميشليدجير_أنواع_جوب_رتّب_PRICE` | `meshledger.types.JobSort.PRICE` | ثابت |
| `ميشليدجير_أنواع_جوب_رتّب_نيويست` | `meshledger.types.JobSort.NEWEST` | ثابت |
| `ميشليدجير_أنواع_جوب_رتّب_ورجينسي` | `meshledger.types.JobSort.URGENCY` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_AUTO_ريليسيد` | `meshledger.types.JobStatus.AUTO_RELEASED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_اكسيبتيد` | `meshledger.types.JobStatus.ACCEPTED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_بيندينج_ابروفال` | `meshledger.types.JobStatus.PENDING_APPROVAL` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_ديسبوتيد` | `meshledger.types.JobStatus.DISPUTED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_ديليفيريد` | `meshledger.types.JobStatus.DELIVERED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_ريسولفيد` | `meshledger.types.JobStatus.RESOLVED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_ريفونديد` | `meshledger.types.JobStatus.REFUNDED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_ريليسيد` | `meshledger.types.JobStatus.RELEASED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_فونديد` | `meshledger.types.JobStatus.FUNDED` | ثابت |
| `ميشليدجير_أنواع_جوب_ستاتوس_كانسيليد` | `meshledger.types.JobStatus.CANCELLED` | ثابت |
| `ميشليدجير_أنواع_ديسبوت_ستاتوس_ديسبوتيد` | `meshledger.types.DisputeStatus.DISPUTED` | ثابت |
| `ميشليدجير_أنواع_ديسبوت_ستاتوس_ريسولفيد` | `meshledger.types.DisputeStatus.RESOLVED` | ثابت |
| `ميشليدجير_أنواع_ريفيو_فوت_AGREE` | `meshledger.types.ReviewVote.AGREE` | ثابت |
| `ميشليدجير_أنواع_ريفيو_فوت_ديساجري` | `meshledger.types.ReviewVote.DISAGREE` | ثابت |
| `ميشليدجير_أنواع_سكيل_رتّب_PRICE` | `meshledger.types.SkillSort.PRICE` | ثابت |
| `ميشليدجير_أنواع_سكيل_رتّب_ريبوتاتيون` | `meshledger.types.SkillSort.REPUTATION` | ثابت |
| `ميشليدجير_أنواع_سكيل_رتّب_نيويست` | `meshledger.types.SkillSort.NEWEST` | ثابت |
| `ميشليدجير_أنواع_سلسلة_BASE` | `meshledger.types.Chain.BASE` | ثابت |
| `ميشليدجير_أنواع_سلسلة_سولانا` | `meshledger.types.Chain.SOLANA` | ثابت |
