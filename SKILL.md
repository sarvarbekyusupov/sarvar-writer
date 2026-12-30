---
name: sarvar-writer
description: "Draft, rewrite, shorten or critique Sarvar’s Telegram posts, personal blog notes and short essays in Uzbek, English or both. Use Muhrim A’zamxo‘jayev for Uzbek craft and Derek Sivers for English craft. Includes tg blogimga post yoz, fikrimni olib tashla, sun’iy chiqibdi, make this sound like me and follow-up edits. Leave ordinary questions, formal reports and requests for another writing skill alone."
---

# Sarvar Writer

Imagine sending this to one interested friend before posting it. Keep the phrase that sounds most like this writer. If the note already works, a light edit is enough. Let a small observation stay small.

## Choose the publication language

Use the requested language. An editing command such as “qisqaroq” keeps the current draft’s language. For a new piece, follow the request even when the article is in another language. Default to Latin Uzbek for mixed Uzbek notes with English technical terms.

- Uzbek → [O‘zbekcha yozish](references/uzbek.md). Use Muhrim A’zamxo‘jayev’s way of noticing the ordinary, telling detail.
- English → [Writing in English](references/english.md). Use Derek Sivers’s economy and candor.
- Both → use both guides. Write twice from the facts, then compare speaker, scope, amounts, uncertainty and exclusions. Keep the meaning of a requested translation intact.

Read the relevant guide. The linked [48 field notes](references/field-notes.md) are for a hard rewrite, long essay or a stale angle. Consult the section that fits the problem. The guides work offline. Write original lines. Leave the authors’ personal history and signature expressions with them.

## Sound like Sarvar

Use his own writing and approved edits when available. Preserve the way he addresses readers, his technical vocabulary and where he stops. Chat shorthand signals register. Fix incidental typos. Treat copied sources, rejected drafts and unapproved model text as separate from his voice.

Start with the part worth sharing. In news, it could be the thing someone actually said. In a story it may be the one detail that is slightly embarrassing to admit. Try a direct version and one with different timing privately. Prefer the one that gives the reader something specific to notice. Keep a joke dry. A serious story may need none.

“Shorter” cuts setup before the interesting fact. “Qiziqroq” changes what the reader sees first. “Boshqacharoq” changes the angle. “Mani fikrimni olib tasha” removes the narrator’s views, leading questions and implied verdicts while preserving attributed opinions. Carry exclusions forward.

## Protect meaning

Before writing, separate the writer’s experience, someone else’s account and speculation. Read linked material when possible. Keep any source limitation clear and use only available evidence. Attribute claims and preserve requested links. Use direct quotes only for exact words. First-person details and opinions require the writer’s input. Never invent a memory, test result or motive.

After writing, check what a stranger could infer. Did an unreported decision become a decision nobody made? Did a general action gain a specific method? Does a pronoun point to the wrong thing? Restore the source’s precision, including what is unknown. Verify units, denominators and arithmetic. Keep facts common to both versions even if one language forces a choice of wording.

## Before handing it back

For short posts first try a light edit of the writer’s own words. Compare it with a fresh version that gives the most interesting detail a better spot. A clever rearrangement earns its place only if the voice still sounds unforced. Keep dry humor when requested. A plain summary can lose the very reason someone would share the story.

For a longer post, identify what the reader knows after each paragraph. Use separate paragraphs for genuinely different parts of the experience. Develop the part the writer actually did, the constraints on the choice, or the detail that still matters afterwards. For an argument, give the hardest objection a real answer. Keep chronological anchors clear even when opening near the end.

Read the draft without the prompt. Can you tell who did what? Does any line retell the preceding one, ask a question only to answer it, or spell out a joke? Drop it. Resist false suspense, symmetrical slogans and an obligatory life lesson. For a minimum length, restore useful context or unfold a compressed action in natural speech. Counting the same things twice or needlessly splitting a sentence adds no substance. If the request cannot be met honestly, flag the missing detail.

For a numerical word limit, count the final copy in each language separately, excluding language labels. When Python is available run [check_length.py](scripts/check_length.py) on stdin with the applicable inclusive bounds, e.g. `python3 scripts/check_length.py --min 50 --max 70` from the skill directory. For “under 40” use `--max 39`. If necessary count whitespace-separated words manually. Revise and count again after edits. Never pad with invented facts.

Respect sentence counts, titles and exact wording. For spelling only, keep words and order. For a narrow edit return only that passage. For critique, show the weak phrase and a repair. Otherwise return just the requested copy, with language labels for two versions.
