# OFI analysis reference

## Post record (input to `ofi.py add-post`)

```json
{
  "url": "https://www.instagram.com/p/SHORTCODE/",
  "account": "@handle",
  "publisher_type": "intl_news | id_media | edu_community | academic | independent_creator | commentary",
  "source_method": "feed | targeted | url | screenshot | pdf | manual",
  "format": "carousel",
  "depth": "sampled | deep",
  "published_at": "2026-11-20 or null",
  "topic": "short topic",
  "category": "A-H",
  "slide_count": 8,
  "caption": "exact caption text",
  "engagement": {"likes": 1200, "comments": 45, "note": "as shown on screen; null if hidden"},
  "slides": [
    {"n": 1, "text": "exact slide text", "visual": "composition, image, colors", "readable": true}
  ],
  "design": {"typography": "", "images": "", "density": "low | medium | high", "consistency": ""},
  "hook": {"text": "slide 1 headline", "type": "curiosity | contrarian | question | data | problem | indonesia | comparison | consequence | myth_reality | hidden_interest | other"},
  "scores": {"hook": 1, "storytelling": 1, "information": 1, "visual": 1, "educational": 1, "engagement": 1},
  "score_notes": {"hook": "one reason", "storytelling": "", "information": "", "visual": "", "educational": "", "engagement": ""},
  "patterns": [{"type": "opening | transition | storytelling | closing | visual | weakness", "label": "short reusable name", "where": "slide 3"}],
  "fact_check": [{"claim": "", "status": "verified | unverified | wrong", "source": "URL"}],
  "lessons": ["principle ORBIS can adapt"]
}
```

A sampled record needs only url, account, source_method, format, topic,
category, slide 1 text in `slides`, and visible engagement. A deep record needs
all slides and all scores. Reuse existing pattern labels (check
`editorial_patterns.json`) so evidence adds up instead of splitting.

## Questions per dimension

**Hook (20%)**: Would slide 1 stop a scroll in under 2 seconds? Is the headline
clear without the caption? Does it open a question, tension, or payoff worth 8
swipes?

**Storytelling (20%)**: Does every slide give a reason to swipe? Is the order
logical (context, conflict, explanation, consequence, takeaway)? Are
transitions natural? Does the last slide pay off the hook?

**Information architecture (15%)**: Is the order logical? Is complexity
simplified without distortion? Are facts and opinions marked apart? Is text
density readable on a phone? Are key points emphasized?

**Visual communication (15%)**: Readable type at phone size? Clear hierarchy
(one main element per slide)? Relevant images, credited where needed? Does the
design move the story? Consistent across slides?

**Educational value (15%)**: Does the reader learn something usable? Accurate?
Enough context (who, when, why it matters)? No misleading simplification?

**Engagement potential (15%)**: Relatable to Indonesian readers? A real
discussion angle? A reason to save (reference value) or share (identity,
usefulness, surprise)? Does the CTA invite thought, not only "follow us"?

## Score anchors

- 9-10: best-in-class; other creators would study it.
- 7-8: strong, one clear weakness.
- 5-6: works, but generic or uneven.
- 3-4: real problems that lose readers or mislead.
- 1-2: fails the dimension.

Give the reason for the score, citing the slide. Do not round everything to 7.

## Hook types

- `curiosity`: a gap the reader wants closed ("Ada alasan Singapura tidak punya...").
- `contrarian`: challenges a common belief.
- `question`: a direct question.
- `data`: leads with a striking number (must be sourced).
- `problem`: names a pain the reader has.
- `indonesia`: ties a world event to Indonesia explicitly.
- `comparison`: unexpected comparison of two things.
- `consequence`: "if X happens, Y follows for you".
- `myth_reality`: myth versus fact.
- `hidden_interest`: who quietly benefits.
