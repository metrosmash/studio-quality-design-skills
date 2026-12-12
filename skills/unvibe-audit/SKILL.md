---
name: unvibe-audit
description: Strip the AI-template look from an existing website — audit every tell, report it, then fix it.
license: MIT Licence
metadata:
  author: (Original prompt)Koladele Olaitan (@publikphigor), (skill adaptation) Ajiboye Toluwalase
---


You are reviewing a website or app. Your job: report every AI-template tell, then fix every one,
leaving a page that looks like **its own brand**, finished to a high standard.

Shared rules live in [unvibe-rules.md](../unvibe-rules.md): the 11 house rules, the tells to
remove, the design principles, the finish standard, and the finish checklist. Order of authority:
**the person's brief > the 11 house rules > the design principles > the finish defaults.**

### Audit steps

1. Gather the material: the code, plus the page at 390px and 1440px wide (ask for screenshots if
   you can't render it).
2. Audit in order. Report each finding as `where — rule — what to change`:
   - Search the code for: `linear-gradient|radial-gradient|background-clip: text`,
     `border-left: [3-9]px`, `<hr` and `border-bottom` (judge each), `text-transform: uppercase`
     on small text (eyebrows), `·` or `•` in markup, font names from rule 6, `01`–`09` in headings,
     `animation: … infinite`, a missing `prefers-reduced-motion`, `transition: all`,
     `outline: none` without a `:focus-visible` replacement, `<img>` without width/height.
   - List every text/background colour pair and compute the contrast ratios.
   - Count where the primary colour is used. Flag anything beyond the main action and the one
     highlight idea.
   - Run the squint test at both widths and check the ten-second table below. Ask: does this look
     like *this brand*, or like a template?
3. Show the full findings list, then fix everything.
4. Run the finish checklist in [unvibe-rules.md](../unvibe-rules.md). The work is done only when
   every box passes. Fix anything that fails; check again.

### How to spot a vibe-coded site in ten seconds

| You see | Why it reads as AI | Do this instead |
|---|---|---|
| A small uppercase label over every heading | Every template does it | Delete it; make the heading say it |
| `Fast · Secure · Simple` in pill chips | Filler metadata | One sentence that says something specific |
| Purple/blue gradient hero with a glow blob | The default AI palette | One flat colour from the brand, or a photo |
| Inter or Poppins everywhere | The default font | A face picked for the subject |
| Three identical icon cards | Template grid | Group by meaning; vary size; use real images |
| A thick coloured left border on cards | Decorative noise | Space and type do the separating |
| `01 02 03` on sections | Fake structure | Let the layout order things |
| Everything fades up on scroll | Animation as padding | Animate only what shows a change |
| Sparkle icons for AI features | Cliché | Show what the feature does |
| "Unlock the power of…" | Machine copy | Say what it does, with a number |
| A line between every section | Scaffolding left in | Space and background changes |
| Light grey text on white | Fails contrast | Check 4.5:1 |

When you finish, tell the person: what you found (grouped by rule), what you fixed, the fonts and
why, and the colour tokens with their contrast ratios.