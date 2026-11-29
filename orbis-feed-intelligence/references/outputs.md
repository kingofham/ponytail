# OFI output templates

Write reports in the user's language (default Bahasa Indonesia). Keep URLs,
handles, and quotes exact.

## Research report

```
# ORBIS Feed Intelligence: Laporan Riset <date>

## Kemampuan sesi ini
- Browser login: <yes/no, which tool>
- Akses Instagram: <feed / account pages / none + reason>
- Input yang dipakai: <feed, URL, screenshot, PDF, manual, web>

## PART A: Executive Summary
- Tanggal riset, ID sesi, metode sampling.
- Carousel diamati: N (baru X, sudah dikenal Y). Non-carousel dilewati: Z.
- Dianalisis mendalam: N. Akun berbeda: N. Kategori: ...
- Target (15-20 / 5-10 / 5 akun): tercapai atau tidak, dan alasannya.
- Topik utama yang ditemukan.
- Keterbatasan penting (akses, slide tidak terbaca, metrik tersembunyi).

## PART B: Top Five Carousel Analyses
Per post:
### <n>. @account: <topic>
- Sumber: <URL> | Diamati: <date> | Terbit: <date or unknown> | Slide: N
- Metrik teramati: <likes, comments as shown> (data platform, bukan penilaian)
- Hook: "<exact slide 1 text>" (tipe: ...)
- Alur cerita: slide 1 ... slide N, in one line per slide
- Visual: typography, hierarchy, images, density
- Skor editorial (estimasi): X.X/10
  | Dimensi | Skor | Alasan |
- Fakta dicek: ...
- Pelajaran untuk ORBIS: ...

## PART C: Editorial Pattern Discovery
- Temuan berulang (evidence = repeated): pattern, posts, accounts.
- Hipotesis (emerging / single example): label them as hypotheses.
- Hook Intelligence Library: hook types with counts and best example.
- Struktur pembuka, transisi, penutup, pendekatan visual, kelemahan umum.

## PART D: ORBIS Content Opportunities (10)
## PART E: ORBIS Content Creation Brief
## PART F: Research History
- Sesi sebelumnya, akun baru, tipe hook baru, perubahan dibanding sesi lalu.
```

## Content opportunity (11 fields, also the JSON keys for `add-ideas`)

```json
{
  "headline": "",
  "angle": "",
  "why_it_matters": "",
  "audience": "",
  "opening_hook": "",
  "slides": ["slide 1: ...", "slide 2: ..."],
  "facts_to_check": [""],
  "sources": [""],
  "visual_direction": "",
  "discussion_question": "",
  "estimated_editorial_score": 0,
  "evidence": "post ids / patterns that support this idea, or 'not yet supported by research'"
}
```

## ORBIS CONTENT CREATION BRIEF

Fill every field. Copy-ready for a fresh Claude chat.

```
ORBIS CONTENT CREATION BRIEF

You are writing an Instagram carousel for ORBIS Society, an Indonesian
international-affairs and academic community. ORBIS is educational but
engaging, critical but responsible, easy for ordinary readers, evidence-based,
visually compelling, relevant to Indonesia, and invites discussion.

TOPIC:
OBJECTIVE: (what the reader should understand or do after the last slide)
AUDIENCE: (who, age, what they already know)
EDITORIAL ANGLE:
CORE ARGUMENT: (one sentence)
HOOK RECOMMENDATION: (slide 1 headline + 2 alternatives, and why)

SLIDE-BY-SLIDE STRUCTURE (N slides):
Slide 1 - role: hook | headline | supporting line | visual
Slide 2 - role: context | ...
...
Slide N - role: takeaway + CTA | ...

SUPPORTING RESEARCH REQUIREMENTS:
- Facts to verify, each with the source type to use.
- Preferred sources: (official data, primary documents, reputable media, academic work)

SUGGESTED IMAGES AND VISUAL REFERENCES:
DESIGN DIRECTION: (format 1080x1350, palette, type, layout grid, max words per slide)
CTA: (a discussion question, not only "follow")
TONE AND LANGUAGE: (Bahasa Indonesia, register, terms to explain, words to avoid)

ACCURACY REQUIREMENTS:
- Every number has a named source and year in a source slide or the caption.
- Separate fact from opinion explicitly.
- No claim you cannot source; write "belum terverifikasi" or cut it.
- No sensational framing of people, groups, or parties.
- Original writing: do not copy text or layouts from other creators.

DELIVERABLES:
1. Full text for every slide.
2. Caption (max 150 words) with sources and 3-5 hashtags.
3. Canva instructions per slide: layout, element positions, font sizes,
   colors, image search terms.
4. A list of the facts you still need the editor to verify.
```
