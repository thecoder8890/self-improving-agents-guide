# Worked Solutions — Module 04: Tool Use, ReAct & RLEF

Environment observation tokens must be masked ($m_t = 0$) in RLEF [10] so the policy gradient credits only model-generated actions rather than imitating compiler tracebacks or tool outputs.

For the consolidated cross-module reference, see [Master Solutions Guide](./master-solutions-guide.md).
