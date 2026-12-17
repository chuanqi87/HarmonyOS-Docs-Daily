# HarmonyOS 中文文档每日变化

[浏览 Markdown 全文](docs/) · [按日期查看报告](changes/) · [查看提交记录](../../commits/main/) · [华为开发者文档中心](https://developer.huawei.com/consumer/cn/doc/)

这里记录华为开发者网站中文文档中心的变化。每天采集成功后，提交标题会列出新增、正文变化、标题或链接变化、移出目录的篇数。打开对应日期的报告，点击标题即可访问官网。首份[历史报告](changes/2026-11-30.md)对比 2026 年 11 月 16 日和 30 日两次快照。

## 如何解读

- 范围取官网 [llms 索引](https://developer.huawei.com/config/llms.txt) 与文档中心目录树的并集。用文档 ID 匹配相邻两次成功采集，改 ID 会表现为移出和新增。移出不代表官网删除了页面。
- 正文比较使用 Markdown 的 SHA-256，排除采集头信息和部分 CDN 临时路径。示例、链接、排版或图片文件名变化也可能计入，图片文件内容未单独比较。若正文和标题同时变化，仅计入正文变化。
- 日期按北京时间的采集开始日记录，不能据此判断官网实际编辑时间。无变化也生成当日报告。漏采后会对比上次成功版本。
- [公开索引](index.json)仅含日期、文档 ID、标题、官网链接和指纹。Git 历史可查哪些页面发生变化。从 2026 年 11 月 30 日起，Markdown 全文按栏目保存在 [docs/](docs/)。打开单篇文件的 History 可查看历次正文差异。全文保留官网链接，去掉采集头信息和临时下载签名。图片及附件引用外部地址，部分链接可能失效。原始 HTML、元数据和采集状态仅保存在本地。

## 在 macOS 上运行

需要 Python 3.11+、Git 和具有目标仓库写权限的 Git 凭据。先确认 `origin` 指向自己的仓库，当前分支为 `main`。建议使用专用工作目录，避免混入未推送的个人提交。

```sh
python3 -B -m unittest discover -s tests -t .
bash scripts/install.sh
```

安装脚本会立即启动一次，并在用户登录时由 launchd 按 Mac 本地时间每天 08:15 和 13:15 调用。第二次调用用于失败重试，已成功时跳过抓取并检查推送。请保持网络可用。全量采集约需 70 分钟或更久，运行期间阻止空闲休眠。手动运行和查看日志可用以下命令。

```sh
python3 -B -m harmonyos_docs.daily
tail -f ~/Library/Logs/HarmonyOS-Docs-Daily/sync.log
```

采集使用 8 个线程，全局每秒最多 5 个正文请求。连续收到限流或拒绝响应会停止。同日重试复用已校验的文件。校验目录和正文完整性后才替换 `current/`。如上次文档 ID 超过 5% 消失，暂停发布并保留旧版，需核查官网目录。每日任务暂存 Markdown 全文、索引和当日报告，正常推送至 origin/main，不强制覆盖远端。

停止和卸载定时任务可运行

```sh
launchctl bootout "gui/$(id -u)/local.harmonyos-docs-daily"
rm "$HOME/Library/LaunchAgents/local.harmonyos-docs-daily.plist"
```

此项目为非官方观察记录，文档及示例权利归原权利人。使用采集工具前请确认适用的网站条款与授权范围。
