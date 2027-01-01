# Prompt: correct a passage

Read `CLAUDE.md`. Then look again at <book chapter:verse>. My doubt is: <what seems wrong>.

1. Load the chapter with `tools/load.py` and look at the printed page with `tools/scan.py`.
2. Tell me what the Armenian says, word by word, what Zohrab's notes add, and what the Greek and Syriac have. Say how sure you are.
3. Propose a wording, or say why the present one should stay. Wait for my answer.
4. Then correct the verse and its note in `translation/`, and search the other books for the same word or name, so that the whole stays consistent. List the other places; do not change them without asking.
5. Run `tools/check.py` and `tools/distil.py`, and show me the difference in `scriptures/`.
