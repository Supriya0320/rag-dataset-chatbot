"""Step 10: runs the test questions and writes test_report.md.
Usage: python evaluate.py
'expect' = text that must appear in a retrieved source question, or None for fallback.
"""
from src.chatbot import RAGChatbot
from src.llm import FALLBACK

TESTS = [
    ("Factual", "What courses are available?", "courses are available"),
    ("Factual", "What is the admission process?", "admission process"),
    ("Factual", "Does the college provide hostel facilities?", "hostel facilities"),
    ("Paraphrased", "Which programs can students study?", "courses are available"),
    ("Factual", "What is the placement support?", "placement support"),
    ("Paraphrased", "Does the institution help students find jobs?", "placement support"),
    ("Paraphrased", "Explain the admission procedure.", "admission process"),
    ("Factual", "What facilities does the college offer?", "facilities does the college"),
    ("Factual", "What is the B.Tech tuition fee?", "B.Tech tuition fee"),
    ("Out-of-dataset", "What is the weather today?", None),
    ("Out-of-dataset", "What is the hostel fee for international students?", None),
    ("Out-of-dataset", "Who is the principal of the college?", None),
]

bot = RAGChatbot("data/college_faq.csv")
rows = []
for kind, q, expect in TESTS:
    r = bot.ask(q)
    ans = r["answer"].replace("\n", " ").replace("|", "/")
    if expect is None:
        ok = FALLBACK in r["answer"]
        exp_txt = f'Fallback: "{FALLBACK}"'
    else:
        ok = any(expect.lower() in s["question"].lower() for s in r["sources"]) and FALLBACK not in r["answer"]
        exp_txt = f"Answer from record matching '{expect}'"
    top = ", ".join(f"#{s['id']} ({s['score']:.2f})" for s in r["retrieved"][:3])
    rows.append((len(rows) + 1, kind, q, exp_txt, ans, top, "Pass" if ok else "Fail"))

with open("test_report.md", "w", encoding="utf-8") as f:
    f.write("# Test Report\n\n")
    f.write("| # | Type | Question | Expected | Actual answer | Top retrieved (id, score) | Grounded / Status |\n")
    f.write("|---|------|----------|----------|---------------|---------------------------|-------------------|\n")
    for r in rows:
        f.write("| " + " | ".join(str(x) for x in r) + " |\n")
    passed = sum(1 for r in rows if r[-1] == "Pass")
    f.write(f"\n**Result: {passed}/{len(rows)} passed.**\n")
print(open("test_report.md", encoding="utf-8").read())
