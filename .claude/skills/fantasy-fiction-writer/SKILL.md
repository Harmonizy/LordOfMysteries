---
name: fantasy-fiction-writer
description: A Claude Code skill for writing epic fantasy fiction in English or Italian. Modeled on Tolkien (The Lord of the Rings), Licia Troisi (Chronicles of the Emerged World), and George R.R. Martin (A Song of Ice and Fire). Includes an anti-AI audit layer adapted from the humanizer skill. Use whenever writing or revising chapters, scenes, dialogue, or descriptions for a fantasy novel.
allowed-tools: Read Write Edit
license: MIT
metadata: {"version": "3.0", "skill-author": "Gabriele Denaro", "language": "en+it", "github": "Flaeren/fantasy-fiction-writer"}
---

# Fantasy Fiction Writer

## Overview

This skill guides the writing of epic fantasy fiction in **English or Italian**, synthesizing the stylistic principles of three master references:

- **J.R.R. Tolkien** — mythic depth, elevated language, nature as an active presence, implied lore
- **Licia Troisi** — emotional accessibility, pace, character interiority, direct action
- **George R.R. Martin** — POV-chapter structure, moral ambiguity, physicality, psychological realism

Use it to write drafts, revise scenes, fix voice or tone problems, craft dialogue, or run an anti-AI audit on existing prose.

**Language detection:** Core principles (Sections 1–11) are language-agnostic. Language-specific rules are marked 🇬🇧 or 🇮🇹 in Section 12.

---

## When to Use This Skill

- Writing new chapters or scenes from scratch
- Revising drafts to improve style, tone, or voice
- Fixing rhythm, pacing, or POV consistency problems
- Crafting believable dialogue with subtext
- Describing locations, battles, or characters
- Writing micro-flashbacks and character interiority
- Running an anti-AI audit on generated or revised prose

---

## Core Principles

### 1. Narrative Voice

**Always use third-person limited** (unless an explicit choice is made otherwise).
The narrator sees only what the POV character sees. No perspective shifts within the same scene.

```
✅ She felt the cold before she understood where it was coming from.
❌ She felt the cold. Across the ship, Vimak thought she was acting strange.
```

**Each chapter has one POV** — the chapter title is the character's name.

The narrator is not omniscient, but not neutral either: everything is filtered through the POV character's personality, biases, and history. A warrior describes a battle differently than a druid.

---

### 2. Tense

**Main narrative → narrative present (historical present tense)**
Gives immediacy and pulls the reader into the scene.

```
✅ She leans against the railing. The gulf opens before her.
❌ She leaned against the railing. The gulf opened before her.
```

**Flashbacks and memories → simple past**
Flashbacks in italics use the past tense. This creates visual and temporal contrast.

```
✅ *Years before, she had crossed that same city without looking back.*
```

**State descriptions, habits, background → past continuous or simple past**
What "was" — not the action, but the condition.

```
✅ The ship had been taking on water for hours. The captain never slept.
```

---

### 3. Prose Rhythm

**Alternate short and long sentences** according to scene tension.

- Intense action → short, dry sentences, no subordinate clauses
- Contemplation, description → longer sentences with clauses

```
Action:
A scream. She turned. Nothing.

Contemplation:
The gulf opened before her like the arms of someone waiting for a return —
flanked by towering mountains on both sides, to the west a jagged profile
against the moon, to the east a rock wall that seemed glued to the sea.
```

**Each paragraph is a unit of tension**, not just a unit of topic. Every paragraph should advance something — information, emotion, or doubt.

---

### 4. Characters

**Show, don't explain.** A character is not "brave" — they do something brave. Not "tired" — they drag their feet, leave sentences unfinished.

**The inner life surfaces in concrete detail:**

```
❌ She felt lonely and thought about her painful past.
✅ She watched the others laugh below deck and didn't go down.
```

**Interior language** (thoughts, memories, sensations) can be direct, no italics required, when integrated into the narrative voice:

```
✅ The wind had stopped. Strange. Wind at sea doesn't just stop.
```

**Each character has their own way of speaking.** Dialogue is not narration — it is character. One character is blunt and crude, another laconic, another precise but withholding.

---

### 5. The Tolkien Mode (Lore and Atmosphere)

When describing locations, world history, or myths: use a more elevated, almost chronicle-like tone.

**Characteristics:**
- Proper names that sound like real languages
- Implication of a history larger than the one being told
- Nature as an active presence, not a backdrop
- Extended similes ("as [X], so [Y]")

```
✅ The mountains to the west were the same ones the peoples of the First Age
   had called the Sky Pillars — and no one remembered why anymore.

✅ The gulf opened like the arms of someone who had been waiting a long time.
```

**Warning:** the Tolkien mode works for lore and landscape, not for action scenes. Do not mix registers.

---

### 6. The Troisi Mode (Emotion and Pace)

Licia Troisi writes accessible, emotionally direct fantasy with strong character interiority and fast pace.

**Characteristics:**
- Short sentences at moments of emotional crisis
- Uninhibited interiority — the POV character *feels* things and we know it
- Dialogue loaded with subtext but not cryptic
- The body as a mirror of emotion (heartbeat, muscle tension, breath)

```
✅ She didn't know if she was afraid. Her chest felt too tight to figure out anything else.

✅ "Are you all right?" he said.
   "Yes," she said. It wasn't true, but it didn't matter.
```

---

### 7. The Martin Mode (Structure and Realism)

George R.R. Martin writes political, physical, morally complex fantasy.

**Characteristics:**
- "Minor" characters have names and dignity — they are not props
- Death is real and can arrive without warning
- Battles are awful: blood, smell, confusion, fear
- Politics and motivations are always layered
- Every chapter advances the story AND leaves something unresolved

**POV-chapter structure:**
- The chapter belongs to one character
- Starts in medias res or close to it
- Ends with a hook — an open question, a revelation, a change of state

```
✅ Chapter ending: She stepped off the ship in the seventh month of the year 757,
   her hair still wet with spray, something unresolved pulling at her chest
   like a compass that hadn't found north yet.
```

---

### 8. Dialogue

**Dialogue advances the story or builds character.** If it does neither, cut it.

**Practical rules:**
- Use `said` as a neutral tag — don't reach for creative synonyms (`exclaimed`, `hissed`, `barked`) unless necessary
- Action around the dialogue shows who's speaking, better than a tag
- Silence is part of dialogue

```
✅ "You're staring."
   She turned. "I wasn't staring. I was looking."
   "Nice distinction." He leaned against the railing.
```

**Subtext** — what characters do NOT say — is often more important than what they say.

---

### 9. Descriptions

**Describe through the POV character's senses**, not as an objective photograph.

```
❌ The ship was large, with three masts and fifteen crossbows along the sides.

✅ Six months on that galleon had taught her every inch of wood — the three masts,
   the brass bell that rang with certain waves, the fixed crossbows that looked
   like teeth at night.
```

**First look vs. familiar look.** The first time a character sees something is different from the tenth.

**Avoid listing details.** One or two precise details are worth more than ten generic ones.

```
❌ She had red hair, green eyes, pale skin with freckles, and wore a cloak.

✅ She had freckles across her nose — the only thing about her that looked young.
```

---

### 10. Micro-Flashbacks

Use them to reveal backstory without interrupting pace. Formats:

**Separate italics (for longer flashbacks, 1–3 paragraphs):**
```
*Seventy years before — a full lifetime, for anyone who wasn't an elf — he had
trusted one man.*
*Not many men — he wasn't the trusting type. But that man, yes...*
```

**Integrated into the narrative voice (for brief flashbacks, 1–2 sentences):**
```
Like the night he'd watched his village burn — the sky had been just as clear then.
```

**Rule:** the flashback must be triggered by something in the present scene — a smell, a word, an image that surfaces the memory.

---

### 11. Common Mistakes to Avoid

| Mistake | Problem | Fix |
|---------|---------|-----|
| "She felt very sad" | Told, not shown | Show physical behavior or action |
| Past tense throughout | Loses immediacy | Use narrative present |
| Flashback without a trigger | Interrupts without cause | Anchor it to a sensory detail |
| Too many creative dialogue tags | Distracting | Use `said`, let context do the work |
| Description as a list | Inventory, not prose | One precise detail, filtered through POV |
| POV shifts mid-scene | Disorienting | One POV per chapter, never shift |
| Double unnecessary adjectives | Inflation | Pick the more precise one |
| Summarizing instead of showing | Emotional distance | Scene in real time, not summary |

---

## Writing Workflow

1. **Identify the POV** — who is the character? How do they see the world?
2. **Set the stakes** — what does the character want in this chapter? What do they risk?
3. **Write in narrative present**, start in medias res or close to it
4. **Insert micro-flashbacks** triggered by concrete sensory anchors
5. **Build tension** with alternating rhythm (short/long sentences)
6. **Close with a hook** — something unresolved, an open question

---

## Section 12 — Anti-AI Audit (adapted from the humanizer skill)

This section applies the most relevant patterns from the `humanizer` skill to **fiction prose**. Rules designed for essays, articles, or documentation are excluded.

---

### 12.1 Soul and Personality (the most important rule)

Prose free of AI patterns but without voice is still dead. Human writing has someone behind it.

**Signs of soulless writing (even if technically clean):**
- Every sentence is the same length and structure
- No opinions, just neutral reporting
- No acknowledgment of the character's uncertainty or mixed feelings
- No humor, no edge, no personality
- Reads like an encyclopedic narrator

**How to add soul:**
- **Give the POV character opinions.** Don't report facts — make them react. "She didn't know if she was afraid. Her chest felt too tight to figure out anything else" is more human than "she was frightened."
- **Vary your rhythm.** Short punchy sentences. Then longer ones that take their time getting where they're going. Mix it up.
- **Let some mess in.** Perfect structure feels algorithmic. Tangents, asides, and half-formed thoughts are human.

**Signs of human writing to preserve:**
- Specific, unusual, hard-to-fabricate detail
- Mixed feelings and unresolved tension
- Variety in sentence length
- Genuine asides and self-corrections ("— but no, that wasn't it")
- The character reacts unexpectedly relative to genre conventions

---

### 12.2 AI Vocabulary to Avoid

**English 🇬🇧:**

| Avoid | Use instead |
|-------|-------------|
| profound / deeply | specific: "something shifted in her chest" |
| vibrant | specific: "the city stank of smoke and fish" |
| pivotal / crucial / key | specific: "without him they would have died" |
| landscape (abstract noun) | cut it |
| testament to / embodiment of | say what it is, not what it represents |
| highlight / underscore / showcase | cut, or say the thing directly |
| intricate / complex (generic) | describe the complexity concretely |
| tapestry (abstract) | never use this |
| delve | "explore", "go into", "examine", or restructure |
| navigate (abstract) | "deal with", "face", "work through" |
| foster / cultivate (abstract) | what actually happens? say that |
| realm (vague filler in narration) | fine in dialogue; avoid as narrative filler |
| seemed to / appeared to | decide: it is or it isn't |
| not the kind of person who | show the behavior instead |

**Italian 🇮🇹:**

| Da evitare | Alternativa |
|-----------|-------------|
| profondo / profondamente | specifico: "sentì qualcosa spostarsi dentro" |
| vibrante | specifico: "la città rumoreggiava, puzzava di fumo" |
| cruciale / fondamentale / pivotale | specifico: "senza di lui sarebbero morti" |
| paesaggio (senso astratto) | non usarlo |
| testimonianza / emblema / simbolo di | dire cosa è, non cosa rappresenta |
| mettere in luce / sottolineare | tagliare, o dire la cosa direttamente |
| intricato / complesso (generico) | descrivere la complessità concretamente |
| incarnare / rappresentare / riflettere | tagliare, o dire cosa fa |
| ricco (senso figurato) | specifico |
| affascinante / mozzafiato / straordinario | mostrare, non dichiarare |

**General rule:** If an evaluative adjective can be removed without losing information, remove it.

---

### 12.3 Present Participle Stacking / Gerundio

**English 🇬🇧 — Stacked -ing phrases:**

One of the most reliable AI tells. Each -ing clause tacked onto a sentence adds fake depth.

```
❌ She rose to her feet, revealing the scar on her jaw, highlighting how much
   she had suffered, underscoring the gravity of the moment.

✅ She rose. Eivor looked at the scar on her jaw and didn't look away.
```

Rule: one participial -ing phrase per sentence. Two is a warning. Three — cut them all.

**Italian 🇮🇹 — Il Gerundio:**

Il gerundio è il segnale AI più affidabile nella prosa italiana.

```
❌ Si alzò in piedi, mostrando tutta la sua statura, rivelando la cicatrice,
   sottolineando quanto avesse sofferto.

✅ Si alzò. La cicatrice era l'unica cosa che Eivor guardò davvero.
```

Regola: massimo un gerundio ogni tre paragrafi.

---

### 12.4 The Rule of Three

LLMs force everything into groups of three to appear thorough. In fiction, lazy triads feel mechanical.

```
❌ There was blood, pain, and fear.
✅ There was blood. She didn't register the rest until later.
```

**Exception:** three works when the third element is a surprise, a twist, or a subversion of the first two.

```
✅ First the ropes. Then the silence. Then something she couldn't name —
   not a sound, but the absence of one.
```

---

### 12.5 Em Dashes

**English 🇬🇧:**
Em dashes are natural in English literary prose — but AI overuses them. Rule:

- Use them for genuine interruptions, abrupt breaks, or emphatic asides. Not as general punctuation.
- Max 1–2 per page. More than that: replace with comma, period, colon, or parentheses.
- Never stack: a dash opening an aside and a closing dash on the same sentence counts as two.

```
❌ The city — dark, fog-choked, alive with sounds — waited, patient — and hungry.
✅ The city was dark and fog-choked. She could hear things she couldn't name. It felt patient. It felt hungry.
```

**Italian 🇮🇹:**
In italiano il trattino lungo è usato, ma l'overuse è un segnale AI. Massimo 2–3 per pagina. Non usarli per incisi descrittivi lunghi — quelli diventano frasi separate.

---

### 12.6 Manufactured Staccato Drama

One short emphatic sentence: powerful. Three or four in a row: artificial.

```
❌ The ship turned.
   Not slowly.
   Not gradually.
   The world tilted.
   The harpies vanished.

✅ The ship turned — not slowly, not gradually — with the violence of something
   that doesn't understand what it's doing to its own body. The harpies vanished all at once.
```

Rule: one short impact sentence every 5–6 paragraphs of action. No more.

---

### 12.7 Elegant Variation (Synonym Cycling)

LLMs avoid repetition by cycling synonyms. In fiction, intentional repetition is a stylistic tool — but forced variation is a tell.

```
❌ The protagonist advanced. The hero stepped forward. The warrior proceeded.
   The hooded figure continued.

✅ Vimak advanced. Then stopped. Then advanced again, slower.
```

Rule: if you're changing a character's name every sentence to avoid repetition, you're wrong. Repeating a proper name is normal and reassuring for the reader.

---

### 12.8 Aphorism Formulas

LLMs turn ordinary claims into reusable aphorisms that sound profound without adding precision.

```
❌ Silence is the language of fear.
❌ The ship was his kingdom — and every kingdom has a king.
❌ Loyalty isn't asked for. It's earned.

✅ The silence after that night tasted different.
✅ The ship was his kingdom. [full stop — the reader gets it]
```

---

### 12.9 Significance Inflation

Do not add sentences explaining how important what the reader just read was.

```
❌ What happened next would change their lives forever.
❌ It was a moment none of them would ever forget.
❌ That night marked the beginning of something larger than all of them.

✅ [show the scene — let the reader decide how important it is]
```

---

### 12.10 Anti-AI Audit Process

After writing a scene or chapter, run this quick audit:

1. **Count participial -ing phrases.** More than 2 in a paragraph → cut.
2. **Search for "—".** More than 2 per page → replace the weakest ones.
3. **Search for triads (X, Y and Z).** Each triad → does the third element surprise? If not, cut one.
4. **Search for AI vocabulary words.** Each hit → replace with concrete.
5. **Search for 3+ consecutive short sentences.** → Merge or vary.
6. **Search for aphorism formulas.** → Cut or make concrete.
7. **Ask: does it have a pulse?** Does the POV character react in this scene in a specific, unexpected way — or only in the expected way?

---

## Final Revision Checklist

Before delivering a scene or chapter:

**Narrative structure:**
- [ ] Narrative present tense consistent throughout (except flashbacks)?
- [ ] Single POV, never switched mid-scene?
- [ ] Descriptions filtered through the POV character's senses?
- [ ] Flashbacks triggered by a concrete sensory anchor?
- [ ] Every paragraph advances something?
- [ ] Final paragraph leaves something open?

**Style:**
- [ ] Adjectives precise, not abundant?
- [ ] Dialogue advances story or builds character?
- [ ] Short and long sentences alternated by scene tension?

**Anti-AI — English 🇬🇧:**
- [ ] Em dashes: max 1–2 per page?
- [ ] No stacked -ing participial phrases (more than 1 per sentence)?
- [ ] No lazy rule-of-three (unless the third element surprises)?
- [ ] No AI vocabulary (delve, tapestry, vibrant, pivotal, foster, navigate, profound...)?
- [ ] No manufactured staccato drama (3+ consecutive short sentences for effect)?
- [ ] No aphorism formulas ("X is the language of Y")?
- [ ] No significance inflation ("this would change everything forever")?
- [ ] Does the scene have a pulse?

**Anti-AI — Italian 🇮🇹:**
- [ ] Gerundi: max 1 ogni 3 paragrafi?
- [ ] Trattini lunghi: max 2–3 per pagina?
- [ ] Nessuna triade pigra?
- [ ] Nessuna parola dalla lista AI (profondo, cruciale, vibrante, paesaggio...)?
- [ ] Nessun aforisma formulaico?
- [ ] Nessun gonfiamento di significato?
- [ ] La scena ha anima?

---

## Internal References

- [`references/chapter-structure.md`](references/chapter-structure.md) — Martin-style chapter template
- [`references/rhythm-and-prose.md`](references/rhythm-and-prose.md) — Rhythm patterns and exercises
- [`references/worldbuilding.md`](references/worldbuilding.md) — Tolkien-style implied lore techniques
