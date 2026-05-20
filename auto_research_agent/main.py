import argparse
import os
from core.memory import Memory
from agents.debate import ProAgent, ConAgent, JudgeAgent


def save_output(topic, memory, judge):
    os.makedirs("outputs", exist_ok=True)

    with open("outputs/debate_report.md", "w", encoding="utf-8") as f:
        f.write(f"# Multi-Round Debate Report: {topic}\n\n")

        for item in memory.history:
            f.write(f"## {item['role']}\n")
            f.write(item["content"] + "\n\n")

        f.write("# Final Insight\n")
        f.write(judge)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--task", type=str, required=True)
    parser.add_argument("--rounds", type=int, default=3)

    args = parser.parse_args()

    topic = args.task
    rounds = args.rounds

    memory = Memory()

    pro = ProAgent(memory)
    con = ConAgent(memory)
    judge = JudgeAgent(memory)

    print("🧠 Running multi-round debate...\n")

    for r in range(1, rounds + 1):
        print(f"⚡ Round {r}")
        pro.act(topic, r)
        con.act(topic, r)

    final = judge.act(topic)

    save_output(topic, memory, final)

    print("\n✅ Report generated: outputs/debate_report.md")


if __name__ == "__main__":
    main()