# Style guide

This guide defines how to write documentation for thdocs projects: what to write, and how to mark it up. It is written for human authors and coding agents.

## Philosophy

- **One idea per page.** Pages are navigation targets. If a page covers too much, split it.
- **Self-contained pages.** Any page might be the entry point (via search or index). It should make sense in isolation.
- **Flat hierarchy.** Use `{toctree}` to group pages by topic. Prefer two levels of depth; nest deeper only when it truly helps. See {ref}`structure-and-navigation`.

## Page types

Before you write, decide which type the page is. The type decides the title, the shape and what to leave out. The four types come from [Diátaxis](https://diataxis.fr/).

| Type        | The reader asks          | Shape                                                    | Title              | Leave out                       |
| ----------- | ------------------------ | -------------------------------------------------------- | ------------------ | ------------------------------- |
| Tutorial    | "Teach me. I am new."    | One path, numbered steps, a working result at the end    | "Build your first site" | Choices, options, background |
| How-to      | "How do I do X?"         | The goal, then numbered steps                            | "Pair a second device"  | Teaching, history, every option |
| Reference   | "What exactly is X?"     | Mirrors the thing: one entry per command, setting, route | "Environment variables" | Opinions, steps, stories     |
| Explanation | "Why is it like this?"   | Prose that connects ideas                                | "Why configurations, not models" | Steps, full option lists |

- **Do not mix two types on one page.** When a page needs another type, write one sentence and link to it.
    - A how-to that needs a "why" → link to the explanation.
    - A reference that needs steps → link to the how-to.
- **Home pages and section pages** are landing pages. They say what the project or section is, and where to go next. See {ref}`structure-and-navigation`.
- **Decision records** (ADRs) are dated explanations. Do not rewrite old ones.
- **A reference page must match the thing it describes.** When the code changes, the reference changes in the same commit.

## The first paragraph

Readers arrive from search, the index or a link. The first paragraph is often all they read, and it is what search results show.

- One or two sentences, under 50 words.
- Say what the reader gets from the page. Do not repeat the title.
- Do not start with "Welcome", "This page" or "This guide".
- What to say depends on the type:
    - **How-to:** what the reader gets done, and when they need it.
    - **Reference:** what the items are and what they control.
    - **Explanation:** the main point, as a claim.
    - **Landing page:** what the project does for you.

```markdown
<!-- Before -->
Welcome to thdocs. This guide covers installation, basic project setup, and your first build.

<!-- After -->
Install thdocs, make a new project and build it into a website. You need `uv`.
```

## Sentences

Write simple English, in the spirit of [ASD-STE100](https://en.wikipedia.org/wiki/Simplified_Technical_English) (Simplified Technical English). Many readers do not speak English as a first language, and many readers are coding agents.

- **Length.**
    - A step: 20 words or fewer.
    - Any other sentence: 25 words or fewer.
    - A paragraph: 3 sentences or fewer.
- **One instruction per step.** If a step says "and then", make two steps.
- **Condition first, then the action.** "If the server cannot be reached, tap **Retry**."
- **Active voice, present tense.** "The server deletes the message after 24 hours", not "The message will be deleted".
    - ※ Use the passive only when nobody knows or cares who does the action.
- **Talk to the reader as "you".**
    - Use "I" only for the author's own story, such as why the project exists.
    - Use "we" only when a real team exists.
- **One name for each thing.** Do not call it "server" on one page, "backend" on the next and "instance" on a third. Put the chosen names in the glossary.
- **No noun stacks longer than three words.** "API key exchange endpoint URL" → "the URL where clients exchange an API key".
- **Keep the small words.** Do not drop "the", "a" or the verb to save space. Tables and UI labels are the only exceptions.
- **Plain words.** Write "use", not "utilize". Write "start", not "initiate". Write "so", not "therefore".
- **Delete these words:** simply, just, easy, obviously, please, "note that", "it is important to".
- **Exact values, not adjectives.** "Valid for two minutes", not "valid for a short time".
- **Inside sentences:**
    - What the reader types or reads in code → `code`.
    - UI labels → **bold**, spelled exactly as on the screen.
    - No em dashes in prose. Write two sentences instead.

## Layout for scanning

Readers look before they read. They scan the left edge and the first words of each line. Lay out the page for that.

- **One thing per line.** If a line joins two facts with "and", "but", a semicolon or a dash, break it into two lines. Do not pack lines to save space.
- **Indent for detail.** An indented line gives detail about the line above. Use two levels at most, with one fact per indented line.
- **Bold the words the eye hunts for.** The term being defined, the key value or the UI label. Use 1 to 3 words per line. Never bold a whole sentence.
- **Put the informative word first** in every title, heading and list item. "Pair a device", not "Pairing a device" or "Information about pairing".

Some marks have one fixed meaning, in every project:

→
: Leads to. A result, a next page, or a UI path: **Settings** → **Pair with a link**.

※
: A side note about the line above. Use it in place of "(Note: …)" and other asides in parentheses.

◆
: A key item among equals, such as options or findings. Use it where a plain list does not show which items are the main ones.

■
: A label for a block where a heading is too big, such as inside a callout or a table cell.

①②③
: A number inside a line, a table cell or a diagram, or a step that the text points back to ("repeat ②"). For a normal list of steps, use a Markdown numbered list.

Rules for the marks:

- **Use few.** If every line has a mark, the eye has nothing to find.
- **Marks add to structure. They do not replace it.** A heading stays a heading. Steps stay a numbered list. A warning stays a `{warning}`.
- **Say the meaning in words too.** A screen reader reads ※ as "reference mark".
- **No emoji as markers.** Write "open **Settings**", not "open Settings (⚙️)".

```markdown
<!-- Before -->
- Tap a transcript to copy it.
- Swipe a transcript left to delete it.
- Swipe it right to beam it to your integrations.

<!-- After -->
- **Tap** a transcript → it is copied.
- **Swipe left** → it is deleted.
- **Swipe right** → it is beamed to your {term}`integrations <integration>`.
```

## Voice

- **Two voices, kept apart.**
    - **The author's voice** tells the story: why the project exists, and what it is like to use. Write it in the first person, plainly and candidly.
    - **The docs voice** covers everything else. It is friendly and neutral. It does not joke inside a step.
    - Do not switch voices inside one paragraph.
- **Benefit before mechanism.** On a landing page, say what the project does for the reader before how it works.
- **Show, then tell.** Give the real example or command before the rule that explains it.
- **Say limits once, plainly.** "I built this for my own use. It does not try to fit every setup." Do not hedge or apologize.
- **Document what exists today.** No "coming soon".
- **Use callouts rarely,** one per screen at most. Use `{warning}` only for loss of data, money or security. A small aside goes on a ※ line.

## Page structure

Every page starts with an `h1` title. Use `h2` for sections and `h3` for subsections. Do not go deeper than `h3`. A short page may have no `h2` at all if the content is focused enough.

Write titles and headings in sentence case. Capitalize only the first word and proper names, such as product names.

- "Before you start", not "Before You Start".
- "Using vxbeamer" keeps the product name as the project writes it.

```markdown
# Page title

Introductory paragraph that stands on its own.

## A section

Content here.

### A subsection

More content.
```

(structure-and-navigation)=
## Structure and navigation

`{toctree}` directives build the page tree. Where you put them decides how the sidebar, the PDF and the previous / next links look. Follow these rules so all three show the same tree.

### How the tree works

1. **Every file is a page.** The first heading is the page title.
2. **A toctree links a parent page to its child pages.** Each page has one parent. All the links together make one tree, with `index.md` at the root.
3. **Options change how a toctree prints, not the tree.** `:hidden:`, `:caption:` and `:maxdepth:` only change what shows on the page and in the sidebar.
4. **Child pages attach under the heading that holds the toctree.** Put a toctree under `## Where to start`, and the child pages become sub-sections of "Where to start".
    - **PDF:** The LaTeX builder puts each child page where its toctree is. A toctree under a `##` heading moves every child page down one level, for example to 3.1 instead of 3.
    - **Printed toctree:** `:maxdepth:` counts page titles and headings the same. Child pages that sit under a heading can be cut off.
    - ※ The thdocs Contents tab follows toctrees only, so it does not show this problem. Check the PDF.

### Recommended layout

Use section pages to group pages, and put each toctree before the first `##` heading of its page.

**Home page** (`index.md`)

- A title, then one short paragraph that says what the project is.
- A "where to start" list that you write by hand, with one sentence for each link.
- One `:hidden:` toctree with no caption. It lists the sections in reading order.
- No `##` headings. Move overview content to its own page, such as `about.md`, and list it first.

````markdown
# vxbeamer

vxbeamer turns speech into text on your own server.

- [Using vxbeamer](use/index.md) shows how to record and read transcripts.
- [Running a server](run/index.md) shows how to install and set it up.

```{toctree}
:hidden:

about
use/index
run/index
```
````

**Section page** (`use/index.md`)

- A title and a short introduction.
- A `:hidden:` toctree right after the introduction, before the first `##` heading.
- If readers need a list of the pages, write it by hand, with one sentence for each page.

````markdown
# Using vxbeamer

This section shows how to record speech and read the results.

```{toctree}
:hidden:

web-app-settings
transcripts
```

- [Web app settings](web-app-settings.md) explains each setting.
- [Transcripts](transcripts.md) shows where your text goes.

## Before you start

You need a running server. See {doc}`../run/index`.
````

**What you get**

- **Sidebar:** two levels, pages only. About, Using vxbeamer → Web app settings, Running a server → …
- **PDF:** chapters numbered like a book. 1 About, 2 Using vxbeamer, 2.1 Web app settings, …
- **Previous / next:** the same order as the PDF.

※ In the PDF, the `##` headings of a section page come after its child pages. In the example, "Before you start" prints after "Transcripts". Keep section pages short. Move long content to a child page.

### Group with section pages or captions, not both

A `:caption:` adds a group label to the sidebar. A section page is a group too. If you use both, the group shows two times: **Use** → **Using vxbeamer** → pages.

- **Recommended:** section pages, no captions. A section page has a URL, an introduction and a chapter in the PDF.
- **Captions:** the PDF does not show them. The first caption replaces the "Contents" title of the PDF.
- A small site with only a few pages can use captions with no section pages. Do not mix the two.

### Small habits

- **One toctree for each page.** If a page is in two toctrees, Sphinx picks one parent. The other entry is only a link.
- **Pages left out on purpose:** add `orphan: true` front matter. Every other page must be in a toctree. If it is not, the build shows the warning "document isn't included in any toctree".

    ```markdown
    ---
    orphan: true
    ---

    # Release checklist
    ```

- **Printed toctrees:** keep `:maxdepth:` at `1` or `2`. Add `:titlesonly:` when only page titles should show, not their headings.

## Index entries

Use the inline `{index}` role to mark key concepts **at the point where they appear in the text**. The role anchors the index entry to that exact location, so the Index tab jumps the reader to the right paragraph.

Only index **nouns, commands, features, and domain concepts**. Do not index structural headings like "Summary" or "See also".

````markdown
## Installation

Install thdocs with {index}`uv`:

```bash
uv tool install thdocs
```

## Configuration

Edit {index}`thdocs.toml` to set the site title.
````

## Cross-references

Pick the link form by its link text:

- **The sentence needs its own link text** → a Markdown link to the `.md` file.
- **The page title is the link text** → the `{doc}` role. The link text changes by itself when the title changes.

A Markdown link, when the sentence needs its own words:

```markdown
Please [configure](configuration.md) it before continuing.
```

The `{doc}` role, when the page title is the link text:

```markdown
For more information, see {doc}`configuration`.
```

### Linking to headings

Before referencing a heading from another page, give it an explicit target with `(target)=`:

```markdown
(installation-steps)=
## Installation steps

1. Run the installer.
```

Then reference it with `{ref}`:

```markdown
See {ref}`installation-steps` for details.
```

Explicit targets are stable. Implicit heading anchors are available as a fallback, but prefer explicit ones.

## Glossary

Create a glossary page only when the project has enough domain-specific terms to justify one.

````markdown
```{glossary}
toctree
    A Sphinx directive that generates a table of contents tree.
```
````

Reference glossary terms with `{term}`:

```markdown
The {term}`toctree` directive controls navigation.
```

## Admonitions and callouts

Use `{note}` for extra context and `{warning}` for cautions:

````markdown
```{note}
This is supplementary information.
```

```{warning}
This is a caution.
```
````

### Custom titles

Use the `{admonition}` directive when you need a custom title:

````markdown
```{admonition} Pro tip
:class: tip
You can customize the title of any admonition.
```
````

### Collapsible admonitions

Add `:collapsible:` to let readers expand or collapse the block. Use `closed` to hide the content by default, or `open` to show it:

````markdown
```{admonition} Advanced configuration
:class: note
:collapsible: closed

This section is hidden until the reader expands it. Use collapsible admonitions for optional or advanced details that should not clutter the main flow.
```
````

## See also

Use the `{seealso}` directive for all related reading sections:

````markdown
```{seealso}
- {doc}`configuration`
- {doc}`cli`
```
````

## Definition lists

Use definition lists for options, parameters, or term explanations: any list of names, each with its meaning, such as the values of a setting. The `deflist` extension is enabled.

```markdown
term
: The definition of the term.

another-term
: Another definition.
```

## Anti-patterns

- Do not skip heading levels (e.g., `h1` directly to `h3`).
- Do not write walls of text without structural breaks. Use headings, lists, and code blocks.
- Do not write a Markdown link whose text only repeats the page title. Use `{doc}` instead.
- Do not link to a heading on another page with a bare `#anchor`. Give the heading an explicit target and use `{ref}`.
- Do not index every heading. The index is a curated keyword list, not a mechanical dump.

## Before you publish

Check each page. Each "no" is a fix.

1. Does the page have one type: tutorial, how-to, reference, explanation or landing page?
2. Does the title start with the informative word, in sentence case?
3. Does the first paragraph say what the reader gets, in under 50 words?
4. Does the page make sense to a reader who lands on it from search?
5. Are steps 20 words or fewer, with one instruction each and the condition first?
6. Is the reader "you", with "I" only for the author's story?
7. Does each thing keep one name across the project?
8. Does each line hold one thing?
9. Does each mark (→ ※ ◆ ■ ①) mean what this guide says, and nothing more?
10. Does a reference page match the code today?
