# OWASP Top 10 for Large Language Model Applications v1.1

## 来源
- 官网: https://owasp.org/www-project-top-10-for-large-language-model-applications/
- GitHub: https://github.com/OWASP/www-project-top-10-for-large-language-model-applications

## 项目背景
- OWASP GenAI Security Project的一部分
- 超过600位安全专家贡献
- 来自18个国家
- 近8000位活跃社区成员

## OWASP LLM Top 10 v1.1

### LLM01: Prompt Injection (提示词注入)
Manipulating LLMs via crafted inputs can lead to unauthorized access, data breaches, and compromised decision-making.

**政务场景重点**：
- 通过钓鱼邮件或文档注入恶意提示词
- 利用AI助手的信任获取敏感信息
- 政务文档处理中的提示词污染

### LLM02: Insecure Output Handling (不安全的输出处理)
Neglecting to validate LLM outputs may lead to downstream security exploits, including code execution that compromises systems and exposes data.

**政务场景重点**：
- AI生成的公文格式错误
- 自动执行AI输出的命令导致系统风险
- 未经审核直接发布AI生成的政策解读

### LLM03: Training Data Poisoning (训练数据投毒)
Tampered training data can impair LLM models leading to responses that may compromise security, accuracy, or ethical behavior.

**政务场景重点**：
- 政务知识库被恶意篡改
- AI政策咨询给出错误解读
- 公文写作AI学到了不当表述

### LLM04: Model Denial of Service (模型拒绝服务)
Overloading LLMs with resource-heavy operations can cause service disruptions and increased costs.

**政务场景重点**：
- 政务AI服务被恶意请求淹没
- 导致市民服务中断
- 消耗大量计算资源增加成本

### LLM05: Supply Chain Vulnerabilities (供应链漏洞)
Depending upon compromised components, services or datasets undermine system integrity, causing data breaches and system failures.

**政务场景重点**：
- 使用第三方的AI模型服务
- 开源模型的安全问题
- 数据集的来源和可靠性

### LLM06: Sensitive Information Disclosure (敏感信息泄露)
Failure to protect against disclosure of sensitive information in LLM outputs can result in legal consequences or a loss of competitive advantage.

**政务场景重点**：
- AI在回答中泄露公民个人信息
- 会议纪要中的敏感内容被AI暴露
- 政策文件内容被不当披露

### LLM07: Insecure Plugin Design (不安全的插件设计)
LLM plugins processing untrusted inputs and having insufficient access control risk severe exploits like remote code execution.

**政务场景重点**：
- 政务AI插件的安全漏洞
- 插件获得过多系统权限
- 第三方插件的信任问题

### LLM08: Excessive Agency (过度授权)
Granting LLMs unchecked autonomy to take action can lead to unintended consequences, jeopardizing reliability, privacy, and trust.

**政务场景重点**：
- AI被授权自动执行敏感操作
- 未经人工审核的自动决策
- AI越权访问政务系统

### LLM09: Overreliance (过度依赖)
Failing to critically assess LLM outputs can lead to compromised decision making, security vulnerabilities, and legal liabilities.

**政务场景重点**：
- 完全依赖AI生成的政策建议
- 不审核AI输出的公文
- 忽视AI的明显错误

### LLM10: Model Theft (模型盗窃)
Unauthorized access to proprietary large language models risks theft, competitive advantage, and dissemination of sensitive information.

**政务场景重点**：
- 自研政务大模型被窃取
- 模型参数泄露国家安全信息
- 竞争对手获取政务AI能力

## 政务AI安全关键要点

1. **提示词注入是首要威胁** - 政务场景中通过钓鱼和社会工程特别有效
2. **敏感信息泄露频发** - AI处理大量公民数据时特别需要注意
3. **过度授权风险大** - AI应该有明确的操作边界
4. **过度依赖AI** - AI是助手不是决策者，最终责任在人

## 与模块对应关系

| Top 10 | 关联模块 |
|--------|----------|
| LLM01-02 | 模块二：AI时代安全办公 |
| LLM03-06 | 模块二：数据安全 |
| LLM07-10 | 模块三：政务AI案例 |
