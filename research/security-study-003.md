# Security study 003
Sources: https://github.com/strands-agents/box ; https://strandsagents.com/box/ ; https://github.com/NVIDIA/skillspector
Strands Box: study default-deny policy, external enforcement, credential separation and cross-tool event history. Platform documentation differs; verify pinned Linux release before testing. No Windows qualification.
SkillSpector: prioritize static mode --no-llm; dependency lookups may disclose package metadata; use synthetic fixtures and offline database for confidential workloads. No paid model endpoints. SPACE remains pending source review.
Acceptance gates: deny unauthorized file reads/writes, deny outbound network, deny unapproved execution, preserve permitted operations, record denials, fail closed on malformed policy, test rollback. No candidate code executed or superiority established.
