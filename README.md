# Studio Quality Design Skills

Reusable AI agent skills for carousel and website creation. Each skill is a single Markdown file: paste it into any AI tool — Claude, ChatGPT, Gemini, Copilot, Cursor, Claude Code — and it designs with studio-quality rules baked in.

## Install

[![npm version](https://img.shields.io/npm/v/@metrosmash/studio-quality-design-skills.svg)](https://www.npmjs.com/package/@metrosmash/studio-quality-design-skills)

```sh
npm i @metrosmash/studio-quality-design-skills@latest
```

This downloads the `skills/` folder into `node_modules/@metrosmash/studio-quality-design-skills/skills/`. Reference the skill file from there (e.g. `node_modules/@metrosmash/studio-quality-design-skills/skills/unvibe-build/SKILL.md`), or copy it into your repo as shown below.

### Global install (available in every project)

Install once with `-g`, and the skills are copied into `~/.agents/skills/` so any agent session can use them — no per-project setup:

```sh
npm i -g @metrosmash/studio-quality-design-skills@latest
```

This runs automatically on global install. If it was skipped (e.g. `--ignore-scripts`), run it by hand:

```sh
studio-quality-skills install          # global: ~/.agents/skills/
studio-quality-skills install --project # current project: ./.agents/skills/
studio-quality-skills list              # show what's installed
studio-quality-skills uninstall         # remove them again
```

Prefer not to install globally? `npx` works too — it fetches the package and runs the installer without keeping it:

```sh
npx @metrosmash/studio-quality-design-skills@latest install
```

If the global install gives you trouble (permissions, `PATH` not updated, or blocked install scripts), install into the current project instead — no global setup needed:

```sh
npx @metrosmash/studio-quality-design-skills@latest install --project
```

## Skills

| Skill | What it does |
|---|---|
| [flyer-carousel](skills/flyer-carousel/SKILL.md) | Bold 1080×1350 swipeable carousel flyers for Instagram, X, LinkedIn and WhatsApp. Works in two gates: storyboard first, exports PNGs only after you approve. Ships a [script](skills/flyer-carousel/scripts/toapis.py) for AI image generation via ToAPIs. |
| [unvibe-build](skills/unvibe-build/SKILL.md) | Design a new website that never looks AI-built — distinctive brand styling, real type, WCAG AA polish from the first draft. |
| [unvibe-audit](skills/unvibe-audit/SKILL.md) | Audit an existing site for AI-template tells, report each as `where — rule — what to change`, then fix everything. |
| [unvibe-rules.md](skills/unvibe-rules.md) | Shared rules both unvibe skills obey: the 11 house rules, tells to remove, design principles, finish standard and checklist. |
| [grill-brief.md](skills/grill-brief.md) | Shared thin-brief interview used by carousel and build: grills only the 2–3 most uncertain business questions, defaults the rest. |

**Which one do I need?** Building a new site → `unvibe-build`. Site exists, find and fix AI tells → `unvibe-audit`. Swipeable promo carousel → `flyer-carousel`.

## How to use a skill

- **In a chat app** (Claude, ChatGPT, Gemini): paste the whole skill file as your first message, then say what you want.
- **In a project-based tool** (Claude Projects, custom GPTs, Gems): put the file in the project instructions or knowledge.
- **In a coding tool** (Cursor, Windsurf, Copilot, Claude Code): save it in your repo (e.g. `UNVIBE-BUILD.md`) and point the tool's rules file at it (`.cursor/rules`, `CLAUDE.md`, `AGENTS.md`, `.github/copilot-instructions.md`). For Claude Code you can also save a skill as `~/.claude/skills/<name>/SKILL.md` and call `/<name>`.

## Image generation for carousels (ToAPIs)

If your AI tool can't generate images itself, `flyer-carousel` can make them through [ToAPIs](https://toapis.com/login?aff=qVwz) using the bundled script (Python standard library only, no extra packages):

```sh
python skills/flyer-carousel/scripts/toapis.py --prompt "..." --out slide-1-hook.png
python skills/flyer-carousel/scripts/toapis.py --prompt "..." --out pose-1.png --ref sheet.png
```

The key comes from the `TOAPIS_API_KEY` environment variable:

```powershell
$env:TOAPIS_API_KEY = "your-key-here"   # this session only
```

Sign up and create a key at <https://toapis.com>. Never commit the key — see the skill's *Keeping the key safe* section.

## Credits and Attribution

Original prompt collection:
[Koladele Olaitan (@publikphigor)](https://x.com/intent/follow?screen_name=publikphigor)

Original work:
[AI Design Kit](https://publikphigor.com/gift)

Skill adaptation and implementation:
[Ajiboye Toluwalase](https://www.github.com/metrosmash)

This project adapts the original prompt collection
into an agent-compatible skill format (`SKILL.md` files,
a shared rules file, and a ToAPIs image script).

Please refer to the original creator's licensing
terms for permissions governing the original material.

## License

MIT — see [LICENSE](LICENSE). The original prompts were shared by their creator as free to use, share and change.