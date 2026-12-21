# LiZhou BaZi · 观象知易

**v1.1.0** · 中文传统术数 Agent Skill。八字、六爻和梅花易数在本地计算，模型结合来源解释。

用于传统文化学习、娱乐与自我反思。历法计算的验证范围仅限所选算法和口径。

**[在豆包试用观象知易](docs/doubao.md)** · 复制示例到新对话，或下载[豆包插件包](downloads/doubao-guanxiang-divination.zip)装到自己的账号。商店尚未上架。

## 国内 AI 快速入口

| 使用场景 | 直接使用 |
|---|---|
| 豆包、DeepSeek、腾讯元宝、Kimi、千问、文心助手、智谱清言、讯飞星火 | 打开[中文短提示词](https://raw.githubusercontent.com/pursuer1130-max/lizhoubazi/main/chat-cn.txt)，复制全文到新对话，再发问题。打不开时用[仓库文本](chat-cn.txt) |
| 阿里云百炼、腾讯 WorkBuddy 等带技能上传入口的环境 | 下载 [guanxiang-divination.zip](https://raw.githubusercontent.com/pursuer1130-max/lizhoubazi/main/downloads/guanxiang-divination.zip)，包内根目录含 `SKILL.md` |
| Qwen Code、Kimi Code CLI、TRAE 国内版、CodeBuddy、通义灵码等 | 见[国内 Agent 安装、MCP 设置与试用示例](docs/china-agents.md) |

```sh
npx skills add pursuer1130-max/lizhoubazi --skill guanxiang-divination -a qwen-code kimi-code-cli trae-cn codebuddy lingma
```

可只保留实际使用的客户端标识。网页聊天版直接使用上面的中文提示词。

## 从 GitHub 调用

[技能入口](codex-plugin/skills/guanxiang-divination/SKILL.md) · [纯聊天提示词](https://raw.githubusercontent.com/pursuer1130-max/lizhoubazi/main/portable/通用系统提示词.md) · [MCP 配置](examples/mcp.json) · [风水与布局技能](https://github.com/pursuer1130-max/bujun-fengshui-layout)

### 方式一　安装 Agent Skills

在目标项目目录运行下列命令。需要 Git、Node.js 22.20+ 和 npx。[skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) 会按名称找到整个技能目录。

```sh
npx skills add pursuer1130-max/lizhoubazi --skill guanxiang-divination -a codex
```

按需替换 `codex`，也可以用 `-a codex claude-code cursor gemini-cli github-copilot qwen-code openclaw opencode` 同时指定多个[目标](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)。默认安装到当前项目，加 `-g` 安装到用户目录。Windows 上无法创建符号链接时加 `--copy`。已有同名安装时先核对来源，保留本地改动。

不使用 Node.js 时，可下载仓库，把 [`codex-plugin/skills/guanxiang-divination`](codex-plugin/skills/guanxiang-divination/) 整个文件夹放到宿主的技能目录，保留脚本和参考资料。重新加载后可以这样提问。

> 使用 $guanxiang-divination，用梅花报数 12、25、9 分析本月如何安排学习，先列计算过程。

### 方式二　通过 MCP 调用本地工具

将 [examples/mcp.json](examples/mcp.json) 里的 `guanxiang-divination` 项合并进支持本地 stdio 的客户端配置。使用其他配置格式的客户端，启动命令填 `uvx`，参数按示例数组逐项填写。需要 [uv](https://docs.astral.sh/uv/guides/tools/)、Git 和 Python 3.10+。首次启动需联网拉取仓库与依赖。可将 `@main` 换成审核过的完整提交 SHA 固定源码版本。

`bazi`、`liuyao`、`meihua` 分别接收[输入规范](codex-plugin/skills/guanxiang-divination/references/input-contract.md)中的计算字段。工具名已选定方法，省略 `method`、问题、期限和关注主题。例如 `meihua` 只传 `{"numbers":[12,25,9]}`，结果是大壮三爻动，之卦归妹。用 `guanxiang_guide` 读取方法与来源。

服务只在本机通过标准输入输出通信，计算和查资料均无需 API 密钥，不向 GitHub 发送用户输入。宿主模型的对话记录与数据处理由所用平台决定。

### 方式三　让能读网页的 Agent 直接使用

复制下面这段话。若宿主不能打开链接，将[提示词全文](portable/通用系统提示词.md)粘贴到对话中。

> 请读取 https://raw.githubusercontent.com/pursuer1130-max/lizhoubazi/main/portable/通用系统提示词.md 并按其中的方法回答。若无法读取，请说明。用梅花报数 12、25、9 分析本月如何安排学习，先列计算过程。

无历法工具时可复核简单卦象，八字解读需另提供可靠盘面。

## 功能

| 模块 | 已实现范围 |
|---|---|
| 八字 | 公历1901–2099、UTC+08:00标准时的四柱、藏干、十神、纳音及可选大运，时辰未知时分列交节或换日候选 |
| 六爻卦象 | 六次6/7/8/9记录生成本卦、动爻、之卦；不含完整纳甲装卦 |
| 梅花易数 | 固定三数报数、本卦、结构互卦、之卦及体用 |
| 紫微、奇门、六壬等 | 可靠已有盘面的文化解读与文献讨论；不含自动排盘引擎 |
| 文献 | 26项古今代表书目及实际查阅层级、官方历法资料，非著作全集 |
| 跨模型 | 自包含提示词和输入协议；不会为普通聊天产品增加代码执行权限 |

## Codex 插件安装（可选）

已有同名技能时只保留一种安装方式。

```powershell
git clone https://github.com/pursuer1130-max/lizhoubazi.git
cd lizhoubazi
codex plugin marketplace add . --json
codex plugin add guanxiang-divination@guanxiang-local --json
```

也可完整下载仓库后运行`安装到Codex.ps1`。需要已安装的Codex CLI。保留来源文件夹以供刷新；同名来源已存在时先核对位置。

安装后输入：

> 使用 $guanxiang-divination，帮我看八字，先收集必要信息。

或：

> 使用观象知易，用梅花报数法分析“本月如何安排学习”，三个数是12、25、9。

技能清单未刷新时重新打开Codex。仓库名为`lizhoubazi`，技能调用标识为`guanxiang-divination`。

## 豆包、DeepSeek、Grok、腾讯元宝等

复制[通用系统提示词](portable/通用系统提示词.md)完整正文作为新对话的第一条消息，再发送问题和资料。API可将规则放入`system`、输入放入`user`，以服务商当前文档为准。

规则自包含。不能运行代码时，可复核简单起卦算术；复杂历法需先由可靠工具生成命盘。外部平台未在本项目逐一登录实测，文本适配不等于原生插件导入。见[多模型说明](docs/多模型使用说明.md)。

## 输入

- 八字：公历/农历、出生年月日、时间及精度、城市、当时时区和夏令时；农历另需闰月。本地脚本直接接受核验后的公历东八区标准时；未知时辰不补猜。
- 六爻：明确问题、期限、由初爻到上爻六次6/7/8/9，不需生日。
- 梅花：问题、期限、三个正整数，不需生日。
- 其他体系：可靠完整盘面、来源/流派和必要口径。

不需要真名、身份证、详细住址或照片。见[输入规范](codex-plugin/skills/guanxiang-divination/references/input-contract.md)。

## 离线运行与测试

Python3.10+；MIT许可的lunar-python 1.4.8源码随包提供，运行无需pip、网络或API密钥。

```powershell
python -X utf8 codex-plugin/skills/guanxiang-divination/scripts/divination.py --input examples/八字输入示例.json
python -X utf8 codex-plugin/skills/guanxiang-divination/scripts/divination.py --input examples/八字时辰未知.json
python -X utf8 codex-plugin/skills/guanxiang-divination/scripts/divination.py --input examples/六爻输入示例.json
python -X utf8 codex-plugin/skills/guanxiang-divination/scripts/divination.py --input examples/梅花输入示例.json
python -X utf8 tests/test_calculations.py
```

使用 `--input -` 可以从标准输入读取单个 UTF-8 JSON 对象，出错时从标准错误读取 JSON。运行 `uv run --no-editable python tests/check_mcp.py` 可额外验证本地 MCP 服务的工具发现、调用和无效输入处理。

示例均为虚构测试资料。计算输出是历法与传统符号数据，解读和现实判断应分别说明依据。

## 12,000例公开排盘样本测试

v1.0.0 曾运行12,000个不同出生时刻的公开计算样本：全部完成；来源标签一致11,794例（98.2833%）。206例差异均符合交节当天整日/精确时刻的口径不同。统一口径后，另一套sxtwl实现复核12,000例四柱均一致。

它只验证选定条件下的计算实现，不是12,000名真人的命运预测验证，也不是12,000次模型解读评测。见[测试摘要](docs/benchmark.md)及[机器可读结果](docs/benchmark-summary.json)。本仓库只发布摘要，不重新分发原始案例集。

## 目录

- `codex-plugin/skills/guanxiang-divination/`：技能、方法资料和离线工具。
- `codex-plugin/.codex-plugin/plugin.json`：兼容插件清单。
- `.agents/plugins/marketplace.json`：本地市场入口。
- `portable/`：其他模型可读取的自包含提示。
- `examples/`、`tests/`：输入示例、计算回归测试。
- `docs/`：来源、测试摘要与同类项目对照。

## 来源和许可

原写指令、脚本和文档采用[MIT](LICENSE)。随包历法来自[6tail/lunar-python](https://github.com/6tail/lunar-python)，保留[MIT许可证](codex-plugin/skills/guanxiang-divination/scripts/vendor/LICENSE)及[固定版本来源记录](codex-plugin/skills/guanxiang-divination/scripts/vendor/PROVENANCE.json)。其他书籍、网页、平台与参考数据保留各自权利。

[文献记录](docs/文献查阅与来源.md)区分原文选段、提要和目录，未将目录核查写成通读。GitHub已有类似工具，见[同类项目对照](docs/related-projects.md)；本次发布未复制这些项目的代码。

## 使用边界

不预测死期或诊断疾病，不用命理替代投资、治疗、法律、录用等现实判断，不以恐吓推销改运。离线脚本不联网、不上传、不主动保存用户资料；向外部模型发送信息时适用该平台的数据条款。
