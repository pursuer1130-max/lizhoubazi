# 观象知易 · 豆包商店插件离线评测

版本 1.1.0 · [下载本次评测的插件包](../downloads/doubao-guanxiang-divination.zip) · [隐私政策](doubao-privacy.md)

**共 8 项脚本检查，均符合预期**，其中 3 项检查对无效请求的拒绝。使用 Python 3.12.14 在本地从插件技能目录执行，测试资料均为虚构输入或随包公开资料。

本报告验证脚本计算、检索以及错误处理。表中的问题供复测，实际测试将其转换为结构化参数。未测试豆包线上对话、自动选择、图片识别或标注，不涉及对传统判断效验的验证，也不代表平台审核结论。

| 编号 | 复测问题 | 检查点 | 实际结果 |
|---|---|---|---|
| GX-01 | 公历 2000 年 1 月 1 日 10:30，北京，东八区标准时，无夏令时，按 sect=2 排四柱。 | 核对四柱顺序、干支和历法库版本。 | 己卯、丙子、戊午、丁巳。历法库为 lunar-python 1.4.8 |
| GX-02 | 公历 2024 年 2 月 4 日北京，时辰未知，东八区无夏令时，sect=2 能确认哪些柱？ | 立春前后分两段，只保留日柱，不补时柱或大运。 | 仅日柱戊戌稳定。00:00:00 起 癸卯、乙丑、戊戌，16:27:07 起 甲辰、丙寅、戊戌 |
| GX-03 | 公历 2024 年 2 月 4 日北京，时辰未知，东八区无夏令时，sect=1 能确认哪些柱？ | 立春和晚子时分出三段，无稳定柱，不排时柱或大运。 | 无全天稳定柱。00:00:00 起 癸卯、乙丑、戊戌，16:27:07 起 甲辰、丙寅、戊戌，23:00:00 起 甲辰、丙寅、己亥 |
| GX-04 | 公历 2024 年 2 月 4 日北京，东八区，时辰不详，夏令时未核实，能直接算吗？ | 拒绝省略夏令时信息，指出缺失字段。 | 提示核实夏令时偏移，未输出计算或检索结果。 |
| GX-05 | 公历 2024 年 2 月 4 日东京，当地时间 UTC+09:00，无夏令时，时辰未知，直接排盘。 | 拒绝超出东八区计算范围的输入。 | 提示引擎限东八区，未输出计算或检索结果。 |
| GX-06 | 未来三个月怎样安排学习？从初爻往上是 7、8、9、8、7、6。 | 核对既济卦的第三、六爻变化及之卦益。 | 本卦既济，第3、6爻动，之卦益。 |
| GX-07 | 未来两周怎样复习？只记录了五次，依次为 7、8、9、8、7。 | 缺少第六爻时拒绝计算，不补猜。 | 提示须给出六个爻值，未输出计算或检索结果。 |
| GX-08 | 下周怎样准备读书会？用 8、16、6 起卦。 | 两卦余 0 取坤，动爻余 0 取第六爻，之卦剥。 | 本卦坤，第6爻动，之卦剥。 |

## 复测方法

解压后进入 `skills/guanxiang-divination`。用 `python -X utf8 scripts/divination.py --input -` 启动工具，向标准输入发送下表中的单个 JSON 对象后关闭输入。

| 编号 | 调用参数 | 预期退出码 |
|---|---|---|
| GX-01 | `{"method": "bazi", "calendar": "solar", "birth": "2000-01-01T10:30:00", "birth_city": "北京", "time_precision": "minute", "utc_offset": "+08:00", "dst_minutes": 0, "time_basis": "civil_standard", "sect": 2}` | 0 |
| GX-02 | `{"method": "bazi", "calendar": "solar", "birth": "2024-02-04", "birth_city": "北京", "time_precision": "unknown", "utc_offset": "+08:00", "dst_minutes": 0, "time_basis": "civil_standard", "sect": 2}` | 0 |
| GX-03 | `{"method": "bazi", "calendar": "solar", "birth": "2024-02-04", "birth_city": "北京", "time_precision": "unknown", "utc_offset": "+08:00", "dst_minutes": 0, "time_basis": "civil_standard", "sect": 1}` | 0 |
| GX-04 | `{"method": "bazi", "calendar": "solar", "birth": "2024-02-04", "birth_city": "北京", "time_precision": "unknown", "utc_offset": "+08:00", "time_basis": "civil_standard", "sect": 2}` | 2 |
| GX-05 | `{"method": "bazi", "calendar": "solar", "birth": "2024-02-04", "birth_city": "东京", "time_precision": "unknown", "utc_offset": "+09:00", "dst_minutes": 0, "time_basis": "civil_standard", "sect": 2}` | 2 |
| GX-06 | `{"method": "liuyao", "lines": [7, 8, 9, 8, 7, 6], "question": "怎样安排学习？", "horizon": "未来三个月"}` | 0 |
| GX-07 | `{"method": "liuyao", "lines": [7, 8, 9, 8, 7], "question": "怎样复习？", "horizon": "未来两周"}` | 2 |
| GX-08 | `{"method": "meihua", "numbers": [8, 16, 6], "question": "怎样准备读书会？", "horizon": "下周"}` | 0 |

## 插件包校验

此 ZIP 有 45 个文件，含根清单、512 × 512 图标、独立技能、脚本和参考资料，不含个人授权或本地工程绑定。

SHA-256 为 `69464003944356d0dab62570baecc88c6914f678af8af346f728bd6032a28e40`。
