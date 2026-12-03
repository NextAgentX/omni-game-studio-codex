---
name: "game-networking-design"
display_name: "游戏联网设计"
display_name_en: "Game Networking Design"
description: "Design and review multiplayer game architecture, authority, synchronized state, session lifecycle, latency behavior, abuse boundaries, and network acceptance criteria across engines. Use when a game needs online co-op, competitive multiplayer, matchmaking, reconnect, or networked state; verify every engine API against the project's exact version."
description_zh: "游戏联网设计相关的游戏开发与制作指导。"
description_en: "Design and review multiplayer game architecture, authority, synchronized state, session lifecycle, latency behavior, abuse boundaries, and network acceptance criteria across engines. Use when a game needs online co-op, competitive multiplayer, matchmaking, reconnect, or networked state; verify every engine API against the project's exact version."
version: "1.0.0"
author: "AgentX"
---

# 多人游戏与联网架构

先决定游戏需要怎样的网络体验，再选择传输、服务和引擎 API。此技能给出跨引擎设计与审查框架；具体实现须基于项目锁定的引擎/包版本、平台和官方文档。

## 设计步骤

1. **界定玩法与威胁**：玩家数、合作/竞争、实时性、会话时长、掉线容忍、作弊收益、隐私/地区/跨平台需求。明确单机、本地多人或联网，以及哪些能力不能缺。
2. **选择拓扑与权威**：比较专用服务器、玩家主机/Listen Server、P2P 或混合服务；明确谁可裁定移动、伤害、掉落、货币、匹配和持久化结果。按竞争性、成本、部署与可用性逐项说明取舍，不把单一拓扑套给所有游戏。
3. **绘制状态与消息表**：每种状态写出创建者、权威写入方、订阅者、传输频率/触发条件、可靠性/顺序需求、晚加入初始化、保存周期和过期规则。区分输入请求、持续状态与一次性事件；最小化广播范围。
4. **定义延迟下的行为**：按玩法选择预测/插值/确认回滚/延迟补偿或接受延迟；记录校正与冲突规则、客户端预测的可撤销范围和弱网降级体验。不要在需求未定时硬编码 tick rate、带宽或延迟门槛。
5. **覆盖会话生命周期**：创建/加入/身份验证/准备/开局/离开/断线/超时/重连/主机退出或迁移/结算/销毁。分别处理大厅、匹配、传输、权威游戏状态与持久化，说明各服务的数据所有权和失败回退。
6. **检查信任边界**：客户端输入一律按不可信请求校验所有权、状态转换、范围、速率、资源余额与重放；敏感结果由适当的可信端裁定。明示反作弊范围、日志与隐私要求；不声称网络结构本身可阻止外挂。
7. **建立验证矩阵**：覆盖本地多实例、目标玩家数、延迟/抖动/丢包/断连、晚加入、重连、主机退出、重复/乱序/无效消息、版本不兼容和峰值带宽/服务器负载。记录工具、模拟条件、设备、构建、原始结果和接受门槛。
8. **按版本映射实现**：检查项目依赖清单、网络包/服务版本、目标平台限制和官方迁移说明。再由对应引擎技能落代码；文档路径和版本不匹配时，不输出未经核对的 API 片段。

## 输出

按需填写 `templates/docs/13-networking.md`，至少包含拓扑决策、权威表、状态/消息表、会话状态图、威胁与弱网处理、目标版本依赖、验证矩阵、监控和未决问题。

可用引擎工程技能：`cocos-engineering`、`unity-engineering`、`godot-engineering`、`unreal-engineering`。它们负责项目内具体实现；本技能负责跨角色架构约束与验收。

## 版本核验入口

开始实现时按项目确切版本打开官方资料，确认 API、服务边界和目标平台支持：

- [Unity Multiplayer Services SDK](https://docs.unity.com/en-us/mps-sdk) 与项目实际 Netcode 包文档
- [Godot 高层多人网络](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html)；若项目版本不是 stable，切换到相应版本文档
- [Unreal Engine 网络与多人](https://dev.epicgames.com/documentation/unreal-engine/networking-and-multiplayer-in-unreal-engine)
- [Cocos Creator 官方手册](https://docs.cocos.com/creator/3.8/manual/en/)以及项目实际选用的网络库/平台服务文档

链接只用于定位官方文档，不代表项目已采用该 SDK、文档一定匹配目标版本或示例可直接运行。

## 边界

- 不照搬源专家包中的固定 tick、带宽、玩家人数、延迟或百分比阈值；由目标玩法、设备、服务成本与测量结果制定。
- 不默认客户端权威，也不默认专用服务器必然适用；明确受信方及失效后果。
- 不把 Lobby/匹配/Relay/网络同步/持久化视为同一个组件；以当前官方文档和项目实际服务拆分。
- 没有项目依赖清单、版本、平台和真实构建时，只交架构方案并标记实现 `NOT ASSESSED`。
- 安全结论需独立威胁建模和针对性测试；基础联网设计不等于完成反作弊或安全审计。

持久化服务（账号、存档、库存、购买、排行榜、远程配置、备份恢复）使用 `game-online-backend` 与 `templates/docs/19-online-backend.md`。账号安全和反作弊使用 `game-account-security` 与 `templates/docs/20-security-anticheat.md`。本技能负责实时拓扑和状态交换；基础网络架构不能替代服务端事务、滥用处置或安全验证。
