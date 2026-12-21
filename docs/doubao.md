# 在豆包试用观象知易和卜君风水布局

手机或电脑都可以先试一条。复制下方任意一个框里的全文，粘贴到[豆包新对话](https://www.doubao.com/chat/)并发送。示例不需要提供个人资料，也不依赖豆包打开 GitHub。

**聊天示例只在本次对话中提供方法。** 要使用随包脚本和资料库，请看下方的[个人插件安装](#个人插件安装)。本页提供开源下载，不代表豆包商店已上架。

## 观象知易

### 八字入门

```text
请按“观象知易”的方法教我读四柱，先讲能核对的事实，再讲传统解释。
用这组虚构教学资料，按年、月、日、时依次是己卯、丙子、戊午、丁巳。
分别指出月令和日主，解释为什么不能只数五行，再出一道小练习。
后续若缺出生时辰，不补时柱。没有可靠历法工具时请我提供已核对的盘面。
只作文化学习，不预测吉凶，也不索要姓名或证件。
```

可以先核对两点。月支为子，日干为戊。

### 六爻练习

```text
请用“观象知易”的方法演示变化过程。自下而上六次记录是 7、8、9、8、7、6。
7 和 9 是阳爻，6 和 8 是阴爻。只翻转 6 和 9，初爻在下。
请依次列出每一爻的原值、阴阳、是否变动和变后阴阳，再分上下卦。
没有可靠卦表就不猜卦名，不编造经文，也不据此推断命运。
```

第 3 和第 6 爻变动。对照[脚本算例 GX-06](doubao-evaluation.md)，本卦为既济，之卦为益。[更多八字与梅花易数用法](../chat-cn.txt)

## 卜君风水布局

```text
请按“卜君风水布局”的方法分析我的小店。进门左侧是收银台，
顾客排队时会挡住正门，右后方有卸货门。现在只有文字，没有图纸。
请分别描述顾客、员工和送货人的路线，指出哪些地方还要现场确认。
先给出不用搬收银台的试摆方案，再给一个可以移动家具的方案。
对比成本、通行和视线，说明怎样在营业高峰检查改善效果。
不要堵门，不假定尺寸或朝向。传统说法请单独标明，不承诺招财。
```

也可以把小店换成客厅、卧室或办公室。先交代门窗、家具和最难走的一段路。只有在当前对话支持看图时，再附已遮住人脸、门牌与地址的示意图。[更多住宅和地形用法](https://github.com/pursuer1130-max/bujun-fengshui-layout/blob/main/chat-cn.txt)

## 个人插件安装

适合有电脑和豆包开放平台使用权限的读者。个人插件仅在自己授权的账号生效。脚本运行、图片识别和标注能力取决于豆包当前环境。安装前先阅读[官方工具说明](https://open.doubao.com/document/plugin-docs-center/build/prepare-dev-env-dbx-cli)。

| 选择一个插件 | 配套资料 | 核对包内容 |
|---|---|---|
| [下载观象知易 1.1.0](https://raw.githubusercontent.com/pursuer1130-max/lizhoubazi/db13e155211861ee7a2ace6862ba9aef99a703fa/downloads/doubao-guanxiang-divination.zip) | 四柱、六爻、梅花易数 | [离线评测与 SHA-256](doubao-evaluation.md) · [隐私说明](doubao-privacy.md) |
| [下载卜君风水布局 8.1.0](https://raw.githubusercontent.com/pursuer1130-max/bujun-fengshui-layout/f671307d135ae20738e74a248876f943d12b5aac/downloads/doubao-fengshui-photo.zip) | 典籍、案例、空间布局 | [离线评测与 SHA-256](https://github.com/pursuer1130-max/bujun-fengshui-layout/blob/main/docs/doubao-evaluation.md) · [隐私说明](https://github.com/pursuer1130-max/bujun-fengshui-layout/blob/main/docs/doubao-privacy.md) |

1. **下载并解压**。每个 ZIP 用一个新的空文件夹。核对上表评测页末尾的 SHA-256，检查脚本和清单。进入能看到 `plugin.json`、`skills` 和 `com.doubao` 的这一层，打开终端。不要在含私人文件或已有工程的目录里操作。
2. **安装工具并登录**。准备 Node.js 22.13.0 或更高版本。已安装 `dbx` 的读者可以跳过第一行。仅在豆包官方页面授权自己的账号。

```sh
npm install -g @doubao-dev/cli@1.0.5
dbx auth login
dbx auth status
```

3. **确认目标**。检查账号和已有个人插件。新解压的工程应显示 `"bound": false`、`"resourceId": null`。若已绑定或已有同名插件，请先核对原工程，避免重复上传或覆盖修改。

```sh
dbx list --source personal --type plugin
dbx status --source personal --json
```

4. **安装到自己的账号**。确认愿意将当前插件包上传至豆包并启用后，再执行下列命令。不要添加 `--version`。成功后应显示 `"bound": true` 和平台分配的 ID。保留工程目录供后续同步，勿公开上传自己的绑定文件。

```sh
dbx upload --source personal
dbx status --source personal --json
```

5. **在豆包中试用**。用同一账号打开新对话，从「插件」或输入 `@` 后的插件列表选对应名称。若要装第二个插件，请从第 1 步另选目录，已登录时可跳过第 2 步。

| 选择的插件 | 发给豆包的问题 | 可核对的结果 |
|---|---|---|
| 观象知易 | 请用随包脚本计算 8、16、6 的上下卦和动爻，我想准备下周读书会。 | 上下卦都是坤，第六爻动，之卦为剥。 |
| 卜君风水布局 | 请查随包案例，同时涉及收银和卸货的商铺方案编号是什么，有回访证据吗？ | 案例 COMV7-003，未证实实施情况和实际效果。 |

若豆包明确提示无法执行脚本或查阅资料，请改用本页的聊天示例。仅凭答案相同无法确认工具已运行。

分享时把本页链接发给对方即可。公开上架另需[豆包平台资质与审核](https://open.doubao.com/document/doubao-developer-guide/skill-integration-guide)。未成年人请在监护人指导下使用虚构示例，不提供真实生日、住址或照片。
