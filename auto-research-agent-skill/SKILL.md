---
name: auto-research-debate
description: reusable multi-agent research debate workflow for generating structured pro/con/judge reasoning reports. use when the user asks to analyze a research topic, compare arguments, stress-test an idea, generate a debate report, run multi-round reasoning, produce research gaps, or build an autonomous research-style agent workflow. works across chatgpt, claude, and other llm agents that can read markdown instructions and optionally run python scripts.
---

# Auto Research Debate

Use this skill to run a multi-agent debate workflow for research-style reasoning.

## Core behavior

For a given topic, simulate three roles:

1. **Pro Agent**: argues in favor of the topic and strengthens the case.
2. **Con Agent**: challenges assumptions, identifies weaknesses, and rebuts Pro.
3. **Judge Agent**: synthesizes the debate into balanced insights and future directions.

The default workflow is multi-round:

1. Clarify the topic only if it is too vague to debate.
2. Run `rounds` debate rounds, defaulting to 3.
3. In each round, Pro responds first, then Con responds using the prior context.
4. Maintain memory across rounds by preserving the debate history.
5. Generate a final judge synthesis.
6. When useful, save or present the result using the report format in `references/report_template.md`.

## Output standard

Always produce a structured report with:

- Title
- Topic
- Debate configuration
- Round-by-round Pro and Con arguments
- Final Judge synthesis
- Key insights
- Strengths and weaknesses
- Future research directions
- Limitations or caveats

For direct chat responses, summarize the final insight first, then include the debate trace if the user wants detail.

## Script usage

If the environment allows Python execution, use:

```bash
python scripts/render_debate_report.py --topic "Is AGI achievable?" --rounds 3 --output outputs/debate_report.md
```

The script creates a deterministic markdown skeleton. The LLM should then fill or refine the Pro, Con, and Judge sections using the prompt patterns in `references/prompt_patterns.md`.

## Quality rules

- Do not let both agents repeat the same points each round.
- Make later rounds explicitly respond to earlier claims.
- Keep Pro and Con intellectually serious; avoid strawman arguments.
- Judge should not simply choose a side unless the evidence clearly supports it.
- For academic topics, distinguish evidence, speculation, and open questions.
- If the topic requires current facts, the LLM should browse or use available retrieval tools before making factual claims.
- If sources are provided, ground the debate in those sources.

## Cross-platform note

This skill is intentionally platform-neutral. It avoids platform-specific metadata files and can be used by ChatGPT Skills, Claude project/skill-style instructions, Claude Code, or other LLM agents that can read this folder.
