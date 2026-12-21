# AI Product Builder Portfolio

**Turn a project repository into a compelling, defensible portfolio case study — with real product screenshots, a demo video, architecture visuals, and a portable content bundle.**

A reusable Agent Skill for Codex, designed for AI product managers, technical PMs, AI agent deployment specialists, applied AI builders, and startup founders who need to show both product judgment and technical execution.

Unlike a generic case study prompt, it examines the project, separates actual evidence from hypotheses, finds the strongest story for your target role, and packages the results so you can import them into your portfolio website.

## What it does

- Inspect source code, README, manifests, architecture, relevant Git history, tests, demos, and authorized metrics.
- Find the product problem, individual contribution, consequential decisions, trade-offs, implementation, outcomes, limitations, and lessons.
- Distinguish prototypes, shipped features, pilots, production usage, measured outcomes, and credible causal evidence.
- Capture real product screenshots and workflow recordings **when a safe demo and appropriate tools are available**; produce an honest capture plan when blocked.
- Generate portfolio-ready Markdown, structured JSON metadata, accessible visual captions, suggested architecture visuals, and a portable public asset folder.
- Evaluate the case study using a 100-point editorial rubric, with review questions and prioritized improvements.
- Keep private evidence, interview notes, and unresolved issues outside the public package.
- Integrate approved export packages into an existing portfolio project without automatically publishing.

## Install in Codex

For all your projects, clone this repository and copy the complete skill folder into the Codex user-level skills directory:

```bash
git clone https://github.com/Gaurav890/ai-product-builder-portfolio.git
mkdir -p ~/.agents/skills
cp -R ai-product-builder-portfolio/skills/ai-product-builder-portfolio ~/.agents/skills/
```

For a **project-local** installation, copy the skill folder into that project's `.agents/skills/` instead. If you already have a skill with the same name, review and replace/update that folder deliberately rather than nesting or overwriting files unexpectedly.

Alternatively, ask Codex's built-in skill installer:

```text
$skill-installer install https://github.com/Gaurav890/ai-product-builder-portfolio/tree/main/skills/ai-product-builder-portfolio
```

Open the project in Codex, run `/skills`, and choose `ai-product-builder-portfolio`, or mention it directly with `$`. See [OpenAI's skill documentation](https://developers.openai.com/codex/skills/) for current platform behavior.

## Quick start

### 1. Open your source project in Codex

```text
$ai-product-builder-portfolio export

Analyze this repository and create a portfolio-ready case study for an
AI Product Builder role. Inspect the codebase and supporting evidence.
Capture authentic screenshots and a 45–90 second demo video where safe
and feasible. Export the complete public package and private review.
Ask me only for material missing information.
```

### 2. Review the portable export

```text
portfolio-export/my-project/
├── public/
│   ├── project.json
│   ├── case-study.md
│   └── assets/
│       ├── hero.png
│       ├── 01-workflow.png
│       ├── architecture.svg
│       ├── demo.mp4
│       └── demo-poster.png
└── private/
    ├── review.md
    ├── media-notes.md
    └── interview.md
```

Media filenames above are illustrative. Actual files depend on the project and capture capabilities. Missing media are represented honestly in the metadata rather than generated as fake product evidence.

### 3. Open your portfolio project in Codex

Supply the reviewed **public/** export folder, then run:

```text
$ai-product-builder-portfolio import

Import this public project export into my portfolio. Respect the
existing design and content schema, use the real images and demo
video, add a project card and case study page, and verify the result.
Do not copy private notes or publish automatically.
```

## Modes

| Mode | What it produces |
| --- | --- |
| `export` / `build` | Complete repository-to-portfolio bundle |
| `write` | Case study copy from notes or evidence |
| `media` | Refresh or capture authentic product media |
| `import` | Add a reviewed public export to an existing portfolio |
| `select` | Prioritize complementary portfolio projects |
| `audit` | Score a case study and fix weak or unsupported claims |
| `tailor` | Adapt verified content to a specific role |
| `interview` | Prepare an interview narrative and hard questions |
| `capture` | Plan evidence collection during development |

## 100-point editorial score

| Dimension | Points |
| --- | ---: |
| Evidence and attribution | 22 |
| Product judgment | 18 |
| Technical and AI fluency | 16 |
| Ownership and execution | 14 |
| Audience fit and problem | 12 |
| Business/user value | 8 |
| Presentation | 6 |
| Reflection and readiness | 4 |

Insufficient evidence, misleading claims, or unresolved publication permissions prevent a case study from being classified as publication-ready. The score is an editorial review aid, not an empirical prediction of hiring outcomes.

## Validate an exported package

The optional validator uses Python 3.9+ and only the standard library:

```bash
python3 skills/ai-product-builder-portfolio/scripts/validate_export.py path/to/export/public
```

It verifies the metadata structure, referenced files, relative paths, supported file types and missing or empty assets. It does not verify factual truth, media quality, permissions, or successful playback; those require a separate review.

Run the validator unit tests:

```bash
python3 -m unittest discover -s tests -v
```

## Media and privacy

This skill is instruction-based, **not a standalone video recorder or screenshot service**. Actual capture requires access to a safe runnable application, approved demo environment or existing media, and the appropriate browser or recording tools. It does not require a paid API or a specific browser automation dependency. It does not fabricate missing screenshots, video, metrics, or user testimonials.

Use synthetic test data or approved recordings. Do not expose secrets, real patient/customer information or proprietary material. Do not publish the private review folder. The skill requires authorization before unsafe runs, paid/external side effects or publication.

## Repository structure

- [SKILL.md](skills/ai-product-builder-portfolio/SKILL.md): core workflow
- [Export and media](skills/ai-product-builder-portfolio/references/export-and-media.md): recording, screenshots, packaging and import
- [Evidence](skills/ai-product-builder-portfolio/references/evidence.md): claim-level evidence and attribution
- [AI product lenses](skills/ai-product-builder-portfolio/references/ai-product-lenses.md): voice, agents, retrieval, developer tools, enterprise and research
- [Portfolio selection](skills/ai-product-builder-portfolio/references/portfolio-selection.md): ranking and positioning
- [Deliverables](skills/ai-product-builder-portfolio/references/deliverables.md): public story and private assets
- [Review and score](skills/ai-product-builder-portfolio/references/review-and-score.md): rubric and interview challenge
- [Validator](skills/ai-product-builder-portfolio/scripts/validate_export.py): portable package checks

## Attribution and license

This skill is an original synthesis for AI product builders, inspired by [Design Case Study Skills](https://github.com/jpoindexter/design-case-study-skills) (Jason Poindexter) and [Case Study Forge](https://github.com/zkblk/case-study-forge) (Alexander Zakabluk). Both upstream projects use the MIT license. See [third-party notices](THIRD_PARTY_NOTICES.md).

Released under the [MIT License](LICENSE). Feedback and contributions are welcome.
