"""مولّد تلقائياً — مكتبة pydantic_ai_backend لـ APL.

مكتبة pydantic_ai_backends للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pydantic_ai_backends، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYDANTIC_AI_BACKEND_FUNCS = {
    "بيدانتيك_ي_باكيندس_أنواع_اكتب_نتيجة": "pydantic_ai_backends.types.WriteResult",
    "بيدانتيك_ي_باكيندس_أنواع_جريب_طابق": "pydantic_ai_backends.types.GrepMatch",
    "بيدانتيك_ي_باكيندس_أنواع_رونتيم_إعداد": "pydantic_ai_backends.types.RuntimeConfig",
    "بيدانتيك_ي_باكيندس_أنواع_ساندبوكس_وساج": "pydantic_ai_backends.types.SandboxUsage",
    "بيدانتيك_ي_باكيندس_أنواع_كوماند_اوتكوم": "pydantic_ai_backends.types.CommandOutcome",
    "بيدانتيك_ي_باكيندس_أنواع_ملف_بيانات": "pydantic_ai_backends.types.FileData",
    "بيدانتيك_ي_باكيندس_أنواع_ملف_معلومات": "pydantic_ai_backends.types.FileInfo",
    "بيدانتيك_ي_باكيندس_أنواع_يديت_نتيجة": "pydantic_ai_backends.types.EditResult",
    "بيدانتيك_ي_باكيندس_أنواع_يكسيكوت_ريسبونس": "pydantic_ai_backends.types.ExecuteResponse",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند": "pydantic_ai_backends.backends.state.StateBackend",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_احذف": "pydantic_ai_backends.backends.state.StateBackend.remove",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_اقرأ_بايتات": "pydantic_ai_backends.backends.state.StateBackend.read_bytes",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_اكتب_بايتات": "pydantic_ai_backends.backends.state.StateBackend.write_bytes",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_حجم": "pydantic_ai_backends.backends.state.StateBackend.size",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_قائمة_دير": "pydantic_ai_backends.backends.state.StateBackend.list_dir",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_ماك_دير": "pydantic_ai_backends.backends.state.StateBackend.make_dir",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_هل_دير": "pydantic_ai_backends.backends.state.StateBackend.is_dir",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_هل_ملف": "pydantic_ai_backends.backends.state.StateBackend.is_file",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_حالة_باكيند_يكسيستس": "pydantic_ai_backends.backends.state.StateBackend.exists",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_رونتيميس_جلب_رونتيم": "pydantic_ai_backends.backends.docker.runtimes.get_runtime",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_إيقاف": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.stop",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_إيقاف_كوماند": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.stop_command",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_إيقاف_كونفيرميد": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.stop_confirmed",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_افتح_بروسير_تشانيل": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.open_browser_channel",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_بدء": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.start",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_تاوتش": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.touch",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_ريساورك_وساج": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.resource_usage",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_ريستور_بروسير_بروفيل": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.restore_browser_profile",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_شغّل_كوماند": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.run_command",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_كونتينير_وسير": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.container_user",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_هل_اليف": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.is_alive",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_هل_اليف_فريش": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.is_alive_fresh",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_دوكير_ساندبوكس_يكسبورت_بروسير_بروفيل": "pydantic_ai_backends.backends.docker.sandbox.DockerSandbox.export_browser_profile",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_آخر_اكتيفيتي_من": "pydantic_ai_backends.backends.docker.session.last_activity_of",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_اليف_من": "pydantic_ai_backends.backends.docker.session.alive_of",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_حد_يكسيديد": "pydantic_ai_backends.backends.docker.session.SessionLimitExceeded",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير": "pydantic_ai_backends.backends.docker.session.SessionManager",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_إيقاف_كلينوب_لوب": "pydantic_ai_backends.backends.docker.session.SessionManager.stop_cleanup_loop",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_بدء_كلينوب_لوب": "pydantic_ai_backends.backends.docker.session.SessionManager.start_cleanup_loop",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_جلب_ور_إنشاء": "pydantic_ai_backends.backends.docker.session.SessionManager.get_or_create",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_ريليس": "pydantic_ai_backends.backends.docker.session.SessionManager.release",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_شوتدون": "pydantic_ai_backends.backends.docker.session.SessionManager.shutdown",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_سيسيون_ماناجير_كلينوب_يدل": "pydantic_ai_backends.backends.docker.session.SessionManager.cleanup_idle",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_كونفيرميد_إيقاف": "pydantic_ai_backends.backends.docker.session.ConfirmedStop",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_كونفيرميد_إيقاف_إيقاف_كونفيرميد": "pydantic_ai_backends.backends.docker.session.ConfirmedStop.stop_confirmed",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_إيقاف": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.stop",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_إيقاف_كوماند": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.stop_command",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_اتاتش": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.attach",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_بدء": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.start",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_تاوتش": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.touch",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_شغّل_كوماند": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.run_command",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_كوبيرنيتيس_بود_ساندبوكس_هل_اليف": "pydantic_ai_backends.backends.kubernetes.KubernetesPodSandbox.is_alive",
    "بيدانتيك_ي_باكيندس_بروتوكول_ساندبوكس_بروب_خطأ": "pydantic_ai_backends.protocol.SandboxProbeError",
    "بيدانتيك_ي_باكيندس_بروتوكول_ساندبوكس_ونافيلابل_خطأ": "pydantic_ai_backends.protocol.SandboxUnavailableError",
    "بيدانتيك_ي_باكيندس_بروتوكول_كوماند_رونير": "pydantic_ai_backends.protocol.CommandRunner",
    "بيدانتيك_ي_باكيندس_بروتوكول_كوماند_رونير_إيقاف_كوماند": "pydantic_ai_backends.protocol.CommandRunner.stop_command",
    "بيدانتيك_ي_باكيندس_بروتوكول_كوماند_رونير_شغّل_كوماند": "pydantic_ai_backends.protocol.CommandRunner.run_command",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_أنواع_بيرميسيون_رول": "pydantic_ai_backends.permissions.types.PermissionRule",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_أنواع_بيرميسيون_روليسيت": "pydantic_ai_backends.permissions.types.PermissionRuleset",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_أنواع_بيرميسيون_روليسيت_جلب_وبيراتيون_بيرميسيونس": "pydantic_ai_backends.permissions.types.PermissionRuleset.get_operation_permissions",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_أنواع_وبيراتيون_بيرميسيونس": "pydantic_ai_backends.permissions.types.OperationPermissions",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_بريسيتس_إنشاء_روليسيت": "pydantic_ai_backends.permissions.presets.create_ruleset",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_بريسيتس_ديني_روليس": "pydantic_ai_backends.permissions.presets.deny_rules",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_اسك_خطأ": "pydantic_ai_backends.permissions.checker.PermissionAskError",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير": "pydantic_ai_backends.permissions.checker.PermissionChecker",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_تشيك": "pydantic_ai_backends.permissions.checker.PermissionChecker.check",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_تشيك_تزامن": "pydantic_ai_backends.permissions.checker.PermissionChecker.check_sync",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_جد_ماتشينج_رول": "pydantic_ai_backends.permissions.checker.PermissionChecker.find_matching_rule",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_ريكويريس_ابروفال": "pydantic_ai_backends.permissions.checker.PermissionChecker.requires_approval",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_هل_الويد": "pydantic_ai_backends.permissions.checker.PermissionChecker.is_allowed",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_تشيكير_هل_دينيد": "pydantic_ai_backends.permissions.checker.PermissionChecker.is_denied",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_خطأ": "pydantic_ai_backends.permissions.checker.PermissionError",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_بيرميسيون_دينيد_خطأ": "pydantic_ai_backends.permissions.checker.PermissionDeniedError",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_مطابقات_باتيرن": "pydantic_ai_backends.permissions.checker.matches_pattern",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_اب": "pydantic_ai_backends.desktop.apps.App",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_اب_خطأ": "pydantic_ai_backends.desktop.apps.AppError",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_جد": "pydantic_ai_backends.desktop.apps.find",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_لاونتش": "pydantic_ai_backends.desktop.apps.launch",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_مين": "pydantic_ai_backends.desktop.apps.main",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_ينستاليد": "pydantic_ai_backends.desktop.apps.installed",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف": "pydantic_ai_backends.remote.archive.WorkspaceArchive",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_أغلق": "pydantic_ai_backends.remote.archive.WorkspaceArchive.close",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_اقرأ": "pydantic_ai_backends.remote.archive.WorkspaceArchive.read",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_اقرأ_بايتات": "pydantic_ai_backends.remote.archive.WorkspaceArchive.read_bytes",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_تري": "pydantic_ai_backends.remote.archive.WorkspaceArchive.tree",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_تريس": "pydantic_ai_backends.remote.archive.WorkspaceArchive.trees",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_خطأ": "pydantic_ai_backends.remote.archive.WorkspaceArchiveError",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_ارتشيف_لس": "pydantic_ai_backends.remote.archive.WorkspaceArchive.ls",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_وركسباك_تري": "pydantic_ai_backends.remote.archive.WorkspaceTree",
    "بيدانتيك_ي_باكيندس_ريموت_بريبار_مين": "pydantic_ai_backends.remote.prepare.main",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_إنشاء_اب": "pydantic_ai_backends.remote.server.create_app",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ابلي_بوليسي_حدّث": "pydantic_ai_backends.remote.server.apply_policy_update",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_احذف_بيرسيستيد_كونتينير": "pydantic_ai_backends.remote.server.remove_persisted_container",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_بريبار_رونتيميس": "pydantic_ai_backends.remote.server.prepare_runtimes",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_بوليسي_حدّث_خطأ": "pydantic_ai_backends.remote.server.PolicyUpdateError",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_بوليسي_وفيريديس_واتشير": "pydantic_ai_backends.remote.server.PolicyOverridesWatcher",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_بوليسي_وفيريديس_واتشير_بول": "pydantic_ai_backends.remote.server.PolicyOverridesWatcher.poll",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_حمّل_بوليسي_وفيريديس": "pydantic_ai_backends.remote.server.load_policy_overrides",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكس_رونتيم": "pydantic_ai_backends.remote.server.SandboxRuntime",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكس_رونتيم_ديسكريبيس": "pydantic_ai_backends.remote.server.SandboxRuntime.describes",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكس_رونتيم_ريسولفيد_رونتيم": "pydantic_ai_backends.remote.server.SandboxRuntime.resolved_runtime",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكس_رونتيم_يماج_لابيل": "pydantic_ai_backends.remote.server.SandboxRuntime.image_label",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكسد_إعداد": "pydantic_ai_backends.remote.server.SandboxdConfig",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكسد_إعداد_ريسولف_رونتيم": "pydantic_ai_backends.remote.server.SandboxdConfig.resolve_runtime",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_ساندبوكسد_إعداد_ليميتس_فور": "pydantic_ai_backends.remote.server.SandboxdConfig.limits_for",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_سويب_كونتينيرس": "pydantic_ai_backends.remote.server.sweep_containers",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_سويب_وركسباسيس": "pydantic_ai_backends.remote.server.sweep_workspaces",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_شغّل": "pydantic_ai_backends.remote.server.run",
    "بيدانتيك_ي_باكيندس_ريموت_وير_إنشاء_سيسيون_ريكويست": "pydantic_ai_backends.remote.wire.CreateSessionRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_اقرأ_بايتات_ريسبونس": "pydantic_ai_backends.remote.wire.ReadBytesResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_اقرأ_بايتات_ريكويست": "pydantic_ai_backends.remote.wire.ReadBytesRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_اقرأ_ريسبونس": "pydantic_ai_backends.remote.wire.ReadResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_اقرأ_ريكويست": "pydantic_ai_backends.remote.wire.ReadRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_بوليسي_حدّث": "pydantic_ai_backends.remote.wire.PolicyUpdate",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تري_ريسبونس": "pydantic_ai_backends.remote.wire.TreeResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تري_ريكويست": "pydantic_ai_backends.remote.wire.TreeRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تري_نتيجة": "pydantic_ai_backends.remote.wire.TreeResult",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تريس_ريسبونس": "pydantic_ai_backends.remote.wire.TreesResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تريس_ريكويست": "pydantic_ai_backends.remote.wire.TreesRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_رونتيم_بوليسي": "pydantic_ai_backends.remote.wire.RuntimePolicy",
    "بيدانتيك_ي_باكيندس_ريموت_وير_رونتيم_ليميتس_حدّث": "pydantic_ai_backends.remote.wire.RuntimeLimitsUpdate",
    "بيدانتيك_ي_باكيندس_ريموت_وير_ريلباث_ريسبونس": "pydantic_ai_backends.remote.wire.RealpathResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيرفيك_بوليسي": "pydantic_ai_backends.remote.wire.ServicePolicy",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيرفيك_فهرس": "pydantic_ai_backends.remote.wire.ServiceIndex",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيرفيك_هيلث": "pydantic_ai_backends.remote.wire.ServiceHealth",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_قائمة": "pydantic_ai_backends.remote.wire.SessionList",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_كريتيد": "pydantic_ai_backends.remote.wire.SessionCreated",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_معلومات": "pydantic_ai_backends.remote.wire.SessionInfo",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_وساج": "pydantic_ai_backends.remote.wire.SessionUsage",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_يفينت": "pydantic_ai_backends.remote.wire.SessionEvent",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_يفينتس": "pydantic_ai_backends.remote.wire.SessionEvents",
    "بيدانتيك_ي_باكيندس_ريموت_وير_شغّل_ريسبونس": "pydantic_ai_backends.remote.wire.RunResponse",
    "بيدانتيك_ي_باكيندس_ريموت_وير_شغّل_ريكويست": "pydantic_ai_backends.remote.wire.RunRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_فيليسيستيم_بيندينج": "pydantic_ai_backends.remote.wire.FilesystemBinding",
    "بيدانتيك_ي_باكيندس_ريموت_وير_لس_ريكويست": "pydantic_ai_backends.remote.wire.LsRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_ملف_مسار_ريكويست": "pydantic_ai_backends.remote.wire.FilePathRequest",
    "بيدانتيك_ي_باكيندس_ريموت_وير_ملف_ينتري": "pydantic_ai_backends.remote.wire.FileEntry",
    "بيدانتيك_ي_باكيندس_ريموت_ينف_إعداد_فروم_ينف": "pydantic_ai_backends.remote.env.config_from_env",
    "بيدانتيك_ي_باكيندس_ريموت_ينف_بيند_فروم_ينف": "pydantic_ai_backends.remote.env.bind_from_env",
    "بيدانتيك_ي_باكيندس_ريموت_ينف_ساندبوكسد_إعداد_خطأ": "pydantic_ai_backends.remote.env.SandboxdConfigError",
    "بيدانتيك_ي_باكيندس_هاشلين_ابلي_هاشلين_يديت": "pydantic_ai_backends.hashline.apply_hashline_edit",
    "بيدانتيك_ي_باكيندس_هاشلين_ابلي_هاشلين_يديت_ويث_سوماري": "pydantic_ai_backends.hashline.apply_hashline_edit_with_summary",
    "بيدانتيك_ي_باكيندس_هاشلين_سطر_هاش": "pydantic_ai_backends.hashline.line_hash",
    "بيدانتيك_ي_باكيندس_هاشلين_فورمات_هاشلين_اوتبوت": "pydantic_ai_backends.hashline.format_hashline_output",
}

PYDANTIC_AI_BACKEND_CONSTS = {
    "بيدانتيك_ي_باكيندس_TYPE_تشيكينج": "pydantic_ai_backends.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_باكيندس_حالة_BYTES_يرورس": "pydantic_ai_backends.backends.state.BYTES_ERRORS",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_رونتيميس_NODE_WORK_DIR": "pydantic_ai_backends.backends.docker.runtimes.NODE_WORK_DIR",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_رونتيميس_كودينج_TOOLS": "pydantic_ai_backends.backends.docker.runtimes.CODING_TOOLS",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_ALIVE_CACHE_ثوانٍ": "pydantic_ai_backends.backends.docker.sandbox.ALIVE_CACHE_SECONDS",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_MAX_RUN_اوتبوت_BYTES": "pydantic_ai_backends.backends.docker.sandbox.MAX_RUN_OUTPUT_BYTES",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_TMPFS_خيارات": "pydantic_ai_backends.backends.docker.sandbox.TMPFS_OPTIONS",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_TYPE_تشيكينج": "pydantic_ai_backends.backends.docker.sandbox.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_ساندبوكس_افتراضي_PIDS_LIMIT": "pydantic_ai_backends.backends.docker.sandbox.DEFAULT_PIDS_LIMIT",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_TYPE_تشيكينج": "pydantic_ai_backends.backends.docker.session.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_افتراضي_كلينوب_ينتيرفال": "pydantic_ai_backends.backends.docker.session.DEFAULT_CLEANUP_INTERVAL",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_ليجاسي_IDLE_مهلة_ATTR": "pydantic_ai_backends.backends.docker.session.LEGACY_IDLE_TIMEOUT_ATTR",
    "بيدانتيك_ي_باكيندس_باكيندس_دوكير_سيسيون_ليجاسي_اكتيفيتي_ATTR": "pydantic_ai_backends.backends.docker.session.LEGACY_ACTIVITY_ATTR",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_MAX_RUN_اوتبوت_BYTES": "pydantic_ai_backends.backends.kubernetes.MAX_RUN_OUTPUT_BYTES",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_POLL_ثوانٍ": "pydantic_ai_backends.backends.kubernetes.POLL_SECONDS",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_STOP_GRACE_ثوانٍ": "pydantic_ai_backends.backends.kubernetes.STOP_GRACE_SECONDS",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_افتراضي_WORK_DIR": "pydantic_ai_backends.backends.kubernetes.DEFAULT_WORK_DIR",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_افتراضي_ستارتوب_مهلة": "pydantic_ai_backends.backends.kubernetes.DEFAULT_STARTUP_TIMEOUT",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_ستوبير": "pydantic_ai_backends.backends.kubernetes.STOPPER",
    "بيدانتيك_ي_باكيندس_باكيندس_كوبيرنيتيس_سيجنال_EXIT_BASE": "pydantic_ai_backends.backends.kubernetes.SIGNAL_EXIT_BASE",
    "بيدانتيك_ي_باكيندس_بروتوكول_TYPE_تشيكينج": "pydantic_ai_backends.protocol.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_بريسيتس_دانجيراوس_ديسكريبتيون": "pydantic_ai_backends.permissions.presets.DANGEROUS_DESCRIPTION",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_بريسيتس_سيستيم_ديسكريبتيون": "pydantic_ai_backends.permissions.presets.SYSTEM_DESCRIPTION",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_بريسيتس_سيكريتس_ديسكريبتيون": "pydantic_ai_backends.permissions.presets.SECRETS_DESCRIPTION",
    "بيدانتيك_ي_باكيندس_بيرميسيونس_تشيكير_باتيرن_CACHE_SIZE": "pydantic_ai_backends.permissions.checker.PATTERN_CACHE_SIZE",
    "بيدانتيك_ي_باكيندس_ديسكتوب_TEXT_INPUT_ENV": "pydantic_ai_backends.desktop.TEXT_INPUT_ENV",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_OPEN_ثوانٍ": "pydantic_ai_backends.desktop.apps.OPEN_SECONDS",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_ديسكتوب": "pydantic_ai_backends.desktop.apps.DESKTOP",
    "بيدانتيك_ي_باكيندس_ديسكتوب_ابس_نافذة_ثوانٍ": "pydantic_ai_backends.desktop.apps.WINDOW_SECONDS",
    "بيدانتيك_ي_باكيندس_ريموت_TOKEN_هيدير": "pydantic_ai_backends.remote.TOKEN_HEADER",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_TYPE_تشيكينج": "pydantic_ai_backends.remote.archive.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_ريموت_ارتشيف_افتراضي_مهلة_ثوانٍ": "pydantic_ai_backends.remote.archive.DEFAULT_TIMEOUT_SECONDS",
    "بيدانتيك_ي_باكيندس_ريموت_بريبار_محاولات": "pydantic_ai_backends.remote.prepare.ATTEMPTS",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_MAX_RUN_اوتبوت_BYTES": "pydantic_ai_backends.remote.server.MAX_RUN_OUTPUT_BYTES",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_MOUNT_PATH": "pydantic_ai_backends.remote.server.MOUNT_PATH",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_STATE_ديريكتوري": "pydantic_ai_backends.remote.server.STATE_DIRECTORY",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_TYPE_تشيكينج": "pydantic_ai_backends.remote.server.TYPE_CHECKING",
    "بيدانتيك_ي_باكيندس_ريموت_سيرفير_USAGE_CACHE_ثوانٍ": "pydantic_ai_backends.remote.server.USAGE_CACHE_SECONDS",
    "بيدانتيك_ي_باكيندس_ريموت_سيسيون_ID_باتيرن": "pydantic_ai_backends.remote.SESSION_ID_PATTERN",
    "بيدانتيك_ي_باكيندس_ريموت_وير_MAX_TREES": "pydantic_ai_backends.remote.wire.MAX_TREES",
    "بيدانتيك_ي_باكيندس_ريموت_وير_NOT_ناتيف_ستاتوس": "pydantic_ai_backends.remote.wire.NOT_NATIVE_STATUS",
    "بيدانتيك_ي_باكيندس_ريموت_وير_RUN_ID_باتيرن": "pydantic_ai_backends.remote.wire.RUN_ID_PATTERN",
    "بيدانتيك_ي_باكيندس_ريموت_وير_TOKEN_هيدير": "pydantic_ai_backends.remote.wire.TOKEN_HEADER",
    "بيدانتيك_ي_باكيندس_ريموت_وير_تينانت_باتيرن": "pydantic_ai_backends.remote.wire.TENANT_PATTERN",
    "بيدانتيك_ي_باكيندس_ريموت_وير_سيسيون_ID_باتيرن": "pydantic_ai_backends.remote.wire.SESSION_ID_PATTERN",
    "بيدانتيك_ي_باكيندس_ريموت_ينف_بريفيكس": "pydantic_ai_backends.remote.env.PREFIX",
}

IMPORT_MODULES = ['pydantic_ai_backends', 'pydantic_ai_backends.backends.docker.runtimes', 'pydantic_ai_backends.backends.docker.sandbox', 'pydantic_ai_backends.backends.docker.session', 'pydantic_ai_backends.backends.kubernetes', 'pydantic_ai_backends.backends.state', 'pydantic_ai_backends.desktop', 'pydantic_ai_backends.desktop.apps', 'pydantic_ai_backends.hashline', 'pydantic_ai_backends.permissions.checker', 'pydantic_ai_backends.permissions.presets', 'pydantic_ai_backends.permissions.types', 'pydantic_ai_backends.protocol', 'pydantic_ai_backends.remote', 'pydantic_ai_backends.remote.archive', 'pydantic_ai_backends.remote.env', 'pydantic_ai_backends.remote.prepare', 'pydantic_ai_backends.remote.server', 'pydantic_ai_backends.remote.wire', 'pydantic_ai_backends.types']
IMPORT_CHECK = r"(?<![\w.])(?:pydantic_ai_backends)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYDANTIC_AI_BACKEND_HELP = [
    "# pydantic_ai_backend - مكتبة pydantic_ai_backends للغة APL",
]

_PYDANTIC_AI_BACKEND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pydantic_ai_backend_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYDANTIC_AI_BACKEND_CONSTS:
        return PYDANTIC_AI_BACKEND_CONSTS[word]
    if word in PYDANTIC_AI_BACKEND_FUNCS:
        return PYDANTIC_AI_BACKEND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYDANTIC_AI_BACKEND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYDANTIC_AI_BACKEND_TOKEN.sub(_pydantic_ai_backend_replace, text)
