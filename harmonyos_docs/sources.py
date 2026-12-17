"""Public source endpoints and navigation labels, recorded by the crawler."""

API_BASE = (
    "https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal"
)
SITE_ORIGIN = "https://developer.huawei.com"
DOC_BASE = "https://developer.huawei.com/consumer/cn/doc"
LLMS_INDEX_URL = "https://developer.huawei.com/config/llms.txt"
SITEMAP_URL = "https://developer.huawei.com/consumer/cn/sitemap/doc/sitemap1.xml"

USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)

DEFAULT_HEADERS = {
    "User-Agent": USER_AGENT,
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Origin": SITE_ORIGIN,
    "Referer": f"{DOC_BASE}/",
}

# Official Doc Center level-1 names, in nav order.
L1_ORDER = [
    "版本说明",
    "工具",
    "设计",
    "指南与API参考",
    "开发与测试",
    "上架分发与运营",
    "问题处理与运维",
    "最佳实践",
    "行业解决方案",
]

# llms.txt English section heading -> Chinese L1 name
LLMS_SECTION_TO_L1 = {
    "release notes": "版本说明",
    "tools": "工具",
    "design": "设计",
    "guides and api reference": "指南与API参考",
    "development and testing": "开发与测试",
    "submission, distribution, and operations": "上架分发与运营",
    "troubleshooting and operations": "问题处理与运维",
    "best practices": "最佳实践",
    "industry solutions": "行业解决方案",
}

# Known level-2 alias -> (L1, default L2 Chinese name)
ALIAS_META: dict[str, tuple[str, str]] = {
    "release-notes": ("版本说明", "HarmonyOS版本"),
    "deveco-studio": ("工具", "开发工具"),
    "ux-design": ("设计", "应用设计"),
    "capabilities": ("指南与API参考", "指南"),
    "references": ("指南与API参考", "API参考"),
    "getting-started": ("开发与测试", "入门与准备"),
    "architecture": ("开发与测试", "方案设计"),
    "celia": ("开发与测试", "小艺开放平台"),
    "atomic-service": ("开发与测试", "元服务开发"),
    "games": ("开发与测试", "游戏开发"),
    "testing": ("开发与测试", "测试"),
    "submission": ("上架分发与运营", "上架"),
    "distribution": ("上架分发与运营", "分发"),
    "operations": ("上架分发与运营", "运营"),
    "connect-api": ("上架分发与运营", "Connect API"),
    "tools-faq": ("问题处理与运维", "工具问题"),
    "dev-faq": ("问题处理与运维", "开发与测试问题"),
    "monitoring": ("问题处理与运维", "线上运维与监控"),
    "advanced-features": ("最佳实践", "创新特性开发"),
    "multi-device": ("最佳实践", "多设备开发"),
    "scenario": ("最佳实践", "场景化开发"),
    "app-security": ("最佳实践", "应用安全"),
    "app-quality": ("最佳实践", "应用质量"),
    "ui-dev": ("最佳实践", "界面开发"),
    "feature-dev": ("最佳实践", "功能开发"),
    "engineering-tools": ("最佳实践", "工程工具"),
    "industry-solutions": ("行业解决方案", "行业分类"),
}
