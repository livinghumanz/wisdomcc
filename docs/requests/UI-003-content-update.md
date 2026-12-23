# UI-003 — Website content update ("ebi-newreq.pdf")

**Received:** 2026-12-03 · **Status:** built locally, not deployed

The client sent replacement copy for Home, Tuition, Preschool (+ Daycare), About Us and a new
Speech Therapy page. Client wording is used verbatim, except "witing" → "writing" (Senior KG).

## Where each part went

| Client section | Lives in |
|---|---|
| Home Page | `templates/home/index.html` (about block, chooser card, course cards, meta) |
| Tuition PAGE (Tuition, Tutorial, Spoken English, Executive/VIP, Abacus, Hindi Pracharak, Music, Handwriting, Wisdom Foundation, Phoneme) | `templates/home/Wcourses_service.html` — rebuilt on the new design; anchors `#academics`, `#vac` and one per course |
| Preschool PAGE (intro, 4 programmes, closing paragraphs) | DB, via `institutions/migrations/0009_ui003_content_update.py` |
| Daycare | DB — new preschool section `daycare`, new `prose` layout (migration 0008) |
| ABOUT US PAGE | `templates/home/Wabout.html`; the two leadership bios/roles via migration 0009 |
| Speech Therapy PAGE | new `templates/home/WSpeech_therapy.html` at `/Speech-Therapy/`, SEO title as supplied |

Also: NEET removed site-wide (it is not in the new copy), navbar/footer link Speech Therapy,
Apply-Online course list now matches the new course list (plus "Preschool"/"Adult" in Class).

## Judgment calls

- **Preschool brand name** is now *London Kids International Preschool* — this copy settles
  UI-001 open question 1. Brand, welcome heading and branch name updated.
- **"Spoken English – For VIPs & Businessmen"** repeats *Executive / VIP Spoken English*; only
  the latter is shown. Its one distinct phrase ("Executive Communication Specialist") is dropped.
- Preschool sections not mentioned in the new copy (Speech Curriculum, Why Choose, Learning
  Approach, Facilities, Vision/Mission) are **kept**.
- Migration 0009 **overwrites** the preschool intro/about/programmes and the two bios — any admin
  edits to those fields on production are replaced by the new copy.

## Client answers (2026-12-03)

1. Play Group is **2–3 years** → age badge, About paragraph and site-wide "ages 2 to 6" updated.
2. "at WCC" on the London Kids page — **keep as is**.
3. Spelling — **"Centre"** everywhere (all "Center"/"center" in the new copy changed).
4. Online fee payment / feedback copy — **leave as is, don't build**.
5. "Wisdom @ Kanathur" in the Apply form — **don't change**.

Also fixed on request: London Kids header — the menu overflowed under the Admissions Open button
after Day Care was added, and a `.preschool a` rule turned button text blue on pink (pre-existing).

## Preschool logos (2026-12-03)

Client supplied two "Wisdom Kids International Preschool" logos. Decision: **brand name stays
"London Kids International Preschool"**; only the logo images change. The Wisdom Coaching Centre
logo is unchanged everywhere.

- `static/img/brand/preschool-logo-round.png` (circle-cropped, transparent) — preschool hero
- `static/img/brand/preschool-logo-round-96.png` — preschool header, home-page brand card, cross-promo panels
- `static/img/brand/preschool-logo-wide.jpg` (black background, as supplied) — preschool footer
- `static/img/brand/preschool-favicon.png` — preschool browser tab icon

These are static fallbacks; a logo uploaded to the Brand in admin still takes precedence.

## Rename to Wisdom Kids (2026-12-23)

Client asked for every "London Kids" on the site to read "Wisdom Kids" — now matches the logos.
Migration `0010_rename_wisdom_kids` renames the brand, heading, about/intro, admissions note,
"Why Choose" section, branch name and Dency's bio. The two "in collaboration with London Kids
Preschool" sentences were reworded/removed rather than renamed. Email
info.londonkidsredhills@gmail.com and the Instagram URL are real accounts and were left as is.
