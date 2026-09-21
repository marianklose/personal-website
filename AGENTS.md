# Working on Marian Klose's personal website

## Purpose and scope

This is Marian Klose's personal academic website: introduction, publications, CV, and a blog about pharmacometrics, statistical modelling, and LLM-assisted workflows. The main purpose of these instructions is to help writing assistants turn Marian's notes, examples, and source material into posts that sound like his existing writing.

At initialization (September 2026), Marian describes himself as a PhD student at Freie Universität Berlin in the PharMetrX program. Treat the current site and the user's updates as the source for biographical facts; do not infer new qualifications, affiliations, achievements, or completion dates.

These instructions apply throughout the repository. Follow the user's current brief over default editorial choices here. Work directly on authorized local drafts and edits; an outline does not require a separate approval round unless requested. Writing a post does not itself authorize deployment.

## Where things live

| Path | Role |
| --- | --- |
| `_quarto.yml` | Quarto website configuration, navigation, Cosmo theme, global bibliography, analytics, cookie consent, and Giscus comments. |
| `index.qmd` | Introduction and profile/social links. |
| `posts.qmd` | Blog listing: grid, newest first, category filters. |
| `posts/_metadata.yml` | Shared post settings: `freeze: auto` and banner title blocks; individual posts can override them. |
| `posts/<snake_case_slug>/index.qmd` | Article source, with local preview image and optional `media/`, `data/`, and `models/` directories. |
| `cv/cv.qmd` | CV, using Quarto grid markup. |
| `publications/publications.json` | Editable publication records, including papers, abstracts/posters, and presentations. |
| `publications/constructor.py` | Generates `publications/publications.qmd` from the JSON. Change the JSON or generator rather than hand-editing the generated page. |
| `literature/bibliography.bib` | Repository bibliography. Global configuration currently resolves the bibliography through the `BIBFILE` environment variable. |
| `styles.css`, `publications/styles.css` | Small styling customizations. |
| `img/`, `_extensions/mcanouil/iconify/` | Profile images and bundled icon extension. |
| `_freeze/`, `_site/`, `.quarto/`, `.firebase/` | Execution cache, rendered site, and tool state. Some generated files are tracked; do not hand-edit them or include unrelated generated changes. |
| `firebase.json` | Firebase hosting configuration; serves `_site`. |
| `tmp/` | Working material, potentially including notes and transcripts. Read relevant files when the task calls for them; do not treat them as published prose or copy them wholesale into the site. |

## Read these for voice

Before drafting, read `posts/about_this_blog/index.qmd` and the closest relevant article. There is no need to crawl the entire repository again for every task.

- `posts/about_this_blog/index.qmd`: the editorial intent. These are explanations Marian writes to understand things himself and shares to help others, with credit to sources and transparency about writing assistance.
- `posts/expressing_ruv_as_theta/index.qmd`: a focused tutorial starting from a concrete confusion, breaking it into smaller questions, and using simulations, units, and short takeaway callouts.
- `posts/bayes_map_estimation_in_r/index.qmd`: everyday intuition first, then terminology, equations, an R implementation, and comparison with NONMEM. Good reference for a substantial statistical tutorial.
- `posts/understanding_nlme_estimation/index.qmd`: a long worked derivation, explicit scope, labelled sections, visualizations, and validation against NONMEM outputs.
- `posts/command_line_chatgpt/index.qmd`: conversational introduction to Python/API workflows, progressive examples, and a pharmacometric use case.
- `posts/hitl_llm_agentic_pmx_workflow/index.qmd`: the more recent LLM writing voice, motivation and tradeoffs, diagrams, file-by-file explanations, and an explicit note about LLM assistance. It is Part 1: a two-node example; actual HITL interactions are deferred.

`posts/sampling_importance_resampling/index.qmmmd` is an unfinished, bullet-heavy draft with `draft: true` and a nonstandard extension. It is not the model for finished prose. Preserve its status and filename unless working on that article; its citation URL currently points to the RUV article and needs attention if completed.

## Writing in Marian's voice

- Write in English unless asked otherwise. Use first-person singular for Marian's motivation and perspective, and inclusive "we" when working through an example with the reader.
- Sound like a curious pharmacometrician explaining something to peers while learning it. The audience is comfortable with pharmacometric applications but may need help with the underlying statistics, mathematics, Python, or LLM tooling.
- Start with the specific question, confusion, or practical task that motivates the post. Explain what the reader will build or understand. Only describe a personal experience if Marian supplied it or it is documented in the existing material.
- Use plain language, contractions, and connected paragraphs. Explain the intuition before formal notation; define new symbols, acronyms, and units as they appear.
- Walk through manageable steps: explain the purpose, show the code or equation, interpret the result, then connect it to the next step. A code dump is not a tutorial.
- Occasional questions such as "Why does this work?" and transitions such as "Let's find out" fit the existing voice. Light humor, an aside, or a footnote can help. Use them naturally rather than repeating a catchphrase in every section.
- Preserve the modest, personal tone. Be specific about uncertainty and limitations without filling every paragraph with apologies or hedging established facts.
- Use headings to guide longer explanations, prose for the argument, and lists for genuinely parallel items or steps. "Motivation", "Structure", "Prologue", "Conclusion", and "Epilogue" occur in existing posts but are not a mandatory template.
- End with what the example showed, its practical limits, and optionally an invitation for corrections or comments. Do not promise a sequel or claim a result that the material does not support.
- Improve grammar and remove repetition while keeping the informal voice. Do not reproduce old typos, scientific mistakes, exaggerated claims, or dated software advice as stylistic features. Avoid corporate copy, generic AI introductions, and turning a blog post into a journal manuscript.

## From source material to a post

1. Read the user's brief, relevant notes/code/transcript, and the closest style reference. Identify the central question, intended takeaway, and available evidence.
2. Build a coherent explanation around that question. Reorder and condense raw notes rather than merely transcribing them. Attribute ideas from a talk, paper, or another author; do not turn the speaker's experiences into Marian's first-person claims.
3. Draft in Quarto, with a simple worked example where useful. Prefer R for statistical/PK explanations and Python for LLM workflows when that matches the supplied material; do not translate code merely to enforce a preference.
4. Separate supplied results, independently reproduced results, and illustrative or expected output. Never invent experimental findings, successful executions, timings, model performance, references, or screenshots.
5. Check the scientific reasoning and prose together. Verify units, parameter meanings, assumptions, variance versus standard deviation, likelihood versus probability, and MAP estimates versus a full posterior where relevant. Existing posts establish voice, not unquestionable technical authority.
6. Credit sources with direct links or existing bibliography keys (`[@key]` / `@key`). Check that keys exist in the bibliography used for rendering. Verify changing SDK APIs, model identifiers, package behavior, and pricing against current primary documentation when writing new technical guidance; historical posts are not current API documentation.
7. Preserve relevant acknowledgments and LLM-assistance disclosures. The blog already discusses using ChatGPT, DeepL, and Claude; keep any new disclosure brief and truthful to the actual work.

## Quarto conventions

- New posts normally belong in `posts/<descriptive_snake_case_slug>/index.qmd`. Keep supporting assets beside the post and use relative paths. Preserve existing public slugs and anchors during edits.
- Front matter normally includes `title`, a short `description`, author metadata, `date`, `categories`, `image` when an asset exists, and `draft`. Use ISO dates (`YYYY-MM-DD`) for new posts. Author metadata uses Marian Klose, `https://github.com/marianklose`, and ORCID `0009-0005-1706-6289`.
- Keep new articles as `draft: true` while being prepared unless the user requests a publication-ready state. Do not change an existing article's draft status incidentally. Never point `image` at a nonexistent file.
- Add `citation.url` only when the intended public URL is known. Existing posts use `https://marian-klose.com/posts/<slug>/index.html`; confirm against the user's intended URL for new work.
- Follow the nearest post for table of contents, section numbering, code folding, and code tools. Settings differ across articles; do not normalize the whole blog.
- Preserve Quarto section/figure labels, cross-references, LaTeX math, footnotes, and fenced callouts. Give figures readable captions, units, and credit where appropriate.
- Distinguish executable chunks (such as `{r}` or `{python}`) from display-only examples (such as `{.python}` or a plain `python` fence). Shell instructions, pseudocode, and illustrative outputs must not accidentally execute during rendering.
- Match the article's existing path handling; some posts use paths relative to the document, while the NLME post uses `here::here()` plus its post directory. Avoid introducing machine-specific absolute paths.
- Keep code educational and reproducible, with meaningful names, comments explaining reasoning, and fixed random seeds for simulations when appropriate. Do not add real API keys or confidential patient/research data to a post.

## Preview and maintenance

Inspect execution settings before rendering. Most older computational posts set `execute.freeze: true`; the HITL article sets it to `false` and mainly uses display-only code. A direct render of an individual document can execute code despite project freeze settings. Rendering an API example can incur costs; cached output is not evidence of a fresh successful run.

Common commands from the repository root, when the relevant runtimes and dependencies are available:

```powershell
# Local site preview or full render; review execution implications first.
quarto preview
quarto render

# Regenerate the publication page after editing its JSON or generator.
python publications/constructor.py
```

Before rendering, check that `BIBFILE` resolves to an accessible bibliography. If it is unset, the repository copy can be selected for the current PowerShell session with `$env:BIBFILE = (Resolve-Path 'literature/bibliography.bib').Path`. Do not overwrite an existing bibliography setting without understanding it. R dependencies vary by post; there is no repository-wide dependency lockfile or test suite in the initial inventory. Install only what the task needs.

For article changes, inspect the rendered page when feasible: title, listing preview, headings, figures, math, code blocks, citations, cross-references, and relative links. Check numeric claims against supplied or reproduced output. For documentation-only changes, review paths, wording, and the diff; a full site render is unnecessary. Report what was actually checked and any unavailable validation.

Preserve unrelated user changes and working material. Keep edits scoped to the requested article or maintenance task. Do not rewrite old posts, change analytics/comments/hosting settings, run expensive model fits or paid API examples, or deploy merely as a side effect of drafting. Before any requested deployment, inspect `_site` for unintended working material and instruction files as well as the rendered content. End by identifying the changed files and any substantive unresolved questions.
