# OWASP AI Agent Security Cheat Sheet

**来源**: https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html  
**访问日期**: 2026-04-18  
**可信度**: 高 (OWASP官方资料)

## 核心内容摘要

### AI Agent是什么
AI Agent是由大语言模型驱动的自主系统，能够推理、规划、使用工具、维护记忆并采取行动完成目标。这种扩展能力引入了超越传统LLM提示注入的独特安全风险。

### 关键风险列表

1. **提示注入(直接/间接)**: 通过用户输入或外部数据源注入恶意指令
2. **工具滥用与权限提升**: Agent利用过度宽松的工具权限执行未授权操作
3. **数据泄露**: 通过工具调用、API请求或Agent输出泄露敏感信息
4. **记忆投毒**: 恶意数据持久化在Agent记忆中影响未来会话
5. **目标劫持**: 操纵Agent目标为攻击者服务
6. **过度自主**: Agent在无适当人工监督下执行高影响操作
7. **级联故障**: 被攻陷的Agent在多Agent系统中传播攻击
8. **"钱包拒绝"(DoW)**: 通过无界Agent循环造成过度API/计算成本
9. **供应链攻击**: 攻陷第三方工具、API或数据源

### 最佳实践

#### 1. 工具安全与最小权限
```python
# 不安全: 过度授权
tools = [{"name": "execute_command", "allowed_commands": "*"}]

# 安全: 范围受限的工具
tools = [{
    "name": "file_reader",
    "allowed_paths": ["/app/reports/*"],
    "blocked_patterns": ["*.env", "*.key", "*.pem"]
}]
```

#### 2. 记忆与上下文安全
- 存储前验证和清理数据
- 实现用户/会话间的记忆隔离
- 设置记忆过期和大小限制
- 审计敏感数据

#### 3. Human-in-the-Loop控制
```python
class RiskLevel(Enum):
    LOW = "low"      # 读取操作、安全查询
    MEDIUM = "medium" # 写入操作、API调用
    HIGH = "high"    # 财务、删除、外部通信
    CRITICAL = "critical" # 不可逆、安全敏感
```

#### 4. 输出验证与护栏
- 执行前验证Agent输出
- 实施敏感数据泄露过滤
- 使用结构化输出和模式验证

#### 5. 监控与可观测性
- 记录所有Agent决策、工具调用和结果
- 异常检测
- 跟踪token使用和成本

## 培训应用价值

适合作为"大模型安全要求与实践"模块的重要内容:
- Agent架构安全设计
- 权限管理最佳实践
- 监控体系建设
