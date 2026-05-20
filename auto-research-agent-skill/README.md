# Auto Research Debate Universal Skill

This is a platform-neutral skill bundle for multi-agent research debate.

It can be used with:

- ChatGPT Skills
- Claude project/skill-style instructions
- Claude Code
- Other LLM agents that can read markdown instructions and execute optional scripts

## What it does

The skill helps an LLM run a structured debate workflow:

1. Pro Agent argues for a topic.
2. Con Agent critiques and rebuts.
3. The debate runs for multiple rounds with memory.
4. Judge Agent synthesizes final research insights.

## Files

- `SKILL.md`: main cross-platform instructions
- `scripts/render_debate_report.py`: deterministic report skeleton generator
- `references/prompt_patterns.md`: reusable Pro/Con/Judge prompts
- `references/report_template.md`: output format template
- `examples/debate_report.md`: sample output

## Optional script usage

```bash
python scripts/render_debate_report.py --topic "Is AGI achievable?" --rounds 3 --output outputs/debate_report.md
```

## Notes

This universal version intentionally excludes platform-specific UI metadata such as `agents/openai.yaml` so it remains portable.
