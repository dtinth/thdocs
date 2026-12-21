# Style Guide

This guide defines how to write documentation for thdocs projects. It is written for human authors and coding agents.

## Philosophy

- **One idea per page.** Pages are navigation targets. If a page covers too much, split it.
- **Self-contained pages.** Any page might be the entry point (via search or index). It should make sense in isolation.
- **Flat hierarchy.** Use `{toctree}` to group pages by topic. Prefer two levels of depth; nest deeper only when it truly helps. See {ref}`structure-and-navigation`.

## Page Structure

Every page starts with an `h1` title. Use `h2` for sections and `h3` for subsections. Do not go deeper than `h3`. A short page may have no `h2` at all if the content is focused enough.

```markdown
# Page Title

Introductory paragraph that stands on its own.

## A Section

Content here.

### A Subsection

More content.
```

(structure-and-navigation)=
## Structure and Navigation

`{toctree}` directives build the page tree. Where you put them decides how the sidebar, the PDF and the previous / next links look. Follow these rules so all three show the same tree.

### How the Tree Works

1. **Every file is a page.** The first heading is the page title.
2. **A toctree links a parent page to its child pages.** Each page has one parent. All the links together make one tree, with `index.md` at the root.
3. **Options change how a toctree prints, not the tree.** `:hidden:`, `:caption:` and `:maxdepth:` only change what shows on the page and in the sidebar.
4. **Child pages attach under the heading that holds the toctree.** Put a toctree under `## Where to start`, and the child pages become sub-sections of "Where to start".
    - **PDF:** The LaTeX builder puts each child page where its toctree is. A toctree under a `##` heading moves every child page down one level, for example to 3.1 instead of 3.
    - **Printed toctree:** `:maxdepth:` counts page titles and headings the same. Child pages that sit under a heading can be cut off.
    - ※ The thdocs Contents tab follows toctrees only, so it does not show this problem. Check the PDF.

### Recommended Layout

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

## Before You Start

You need a running server. See {doc}`../run/index`.
````

**What you get**

- **Sidebar:** two levels, pages only. About, Using vxbeamer → Web app settings, Running a server → …
- **PDF:** chapters numbered like a book. 1 About, 2 Using vxbeamer, 2.1 Web app settings, …
- **Previous / next:** the same order as the PDF.

※ In the PDF, the `##` headings of a section page come after its child pages. In the example, "Before You Start" prints after "Transcripts". Keep section pages short. Move long content to a child page.

### Group with Section Pages or Captions, Not Both

A `:caption:` adds a group label to the sidebar. A section page is a group too. If you use both, the group shows two times: **Use** → **Using vxbeamer** → pages.

- **Recommended:** section pages, no captions. A section page has a URL, an introduction and a chapter in the PDF.
- **Captions:** the PDF does not show them. The first caption replaces the "Contents" title of the PDF.
- A small site with only a few pages can use captions with no section pages. Do not mix the two.

### Small Habits

- **One toctree for each page.** If a page is in two toctrees, Sphinx picks one parent. The other entry is only a link.
- **Pages left out on purpose:** add `orphan: true` front matter. Every other page must be in a toctree. If it is not, the build shows the warning "document isn't included in any toctree".

    ```markdown
    ---
    orphan: true
    ---

    # Release Checklist
    ```

- **Printed toctrees:** keep `:maxdepth:` at `1` or `2`. Add `:titlesonly:` when only page titles should show, not their headings.

## Index Entries

Use the inline `{index}` role to mark key concepts **at the point where they appear in the text**. The role anchors the index entry to that exact location, so the Index tab jumps the reader to the right paragraph.

Only index **nouns, commands, features, and domain concepts**. Do not index structural headings like "Summary" or "See Also".

````markdown
## Installation

Install thdocs with {index}`uv`:

```bash
uv tool install thdocs
```

## Configuration

Edit {index}`thdocs.toml` to set the site title.
````

## Cross-References

Prefer Markdown link syntax when you want custom link text:

```markdown
Please [configure](configuration.md) it before continuing.
```

Use the `{doc}` role when you want the target page title to appear as the link text:

```markdown
For more information, see {doc}`configuration`.
```

### Linking to Headings

Before referencing a heading from another page, give it an explicit target with `(target)=`:

```markdown
(installation-steps)=
## Installation Steps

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

## Admonitions and Callouts

Use `{note}` for extra context and `{warning}` for cautions:

````markdown
```{note}
This is supplementary information.
```

```{warning}
This is a caution.
```
````

### Custom Titles

Use the `{admonition}` directive when you need a custom title:

````markdown
```{admonition} Pro tip
:class: tip
You can customize the title of any admonition.
```
````

### Collapsible Admonitions

Add `:collapsible:` to let readers expand or collapse the block. Use `closed` to hide the content by default, or `open` to show it:

````markdown
```{admonition} Advanced configuration
:class: note
:collapsible: closed

This section is hidden until the reader expands it. Use collapsible admonitions for optional or advanced details that should not clutter the main flow.
```
````

## See Also

Use the `{seealso}` directive for all related reading sections:

````markdown
```{seealso}
- {doc}`configuration`
- {doc}`cli`
```
````

## Definition Lists

Use definition lists for options, parameters, or term explanations: any list of names, each with its meaning, such as the values of a setting. The `deflist` extension is enabled.

```markdown
term
: The definition of the term.

another-term
: Another definition.
```

## Anti-Patterns

- Do not skip heading levels (e.g., `h1` directly to `h3`).
- Do not write walls of text without structural breaks. Use headings, lists, and code blocks.
- Do not use bare Markdown links to internal pages when `{doc}` or explicit anchors are more robust.
- Do not index every heading. The index is a curated keyword list, not a mechanical dump.
