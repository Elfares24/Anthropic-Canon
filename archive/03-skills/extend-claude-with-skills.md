# Extend Claude with skills (Docs)

| Metadata | Nilai |
|---|---|
| Kategori | Agent Skills |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/skills> |
| File Mentah | `_raw/extend-claude-with-skills.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi **Extend Claude with skills** — membuat, mengelola, dan berbagi skills untuk memperluas kapabilitas Claude di Claude Code, termasuk custom commands & bundled skills. Buat file `SKILL.md` berisi instruksi, dan Claude menambahkannya ke toolkit; Claude memakainya saat relevan atau Anda invoke langsung dengan `/skill-name`. Buat skill saat Anda terus menempel instruksi/checklist/prosedur yang sama. Berbeda dari isi CLAUDE.md, body skill hanya dimuat saat dipakai sehingga materi referensi panjang nyaris tanpa biaya sampai dibutuhkan. Custom commands kini digabung ke skills; mengikuti standar terbuka Agent Skills.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Create, manage, and share skills to extend Claude’s capabilities in Claude Code. Includes custom commands and bundled skills.
> >
> > Skills extend what Claude can do. Create a SKILL.md file with instructions, and Claude adds it to its toolkit. Claude uses skills when relevant, or you can invoke one directly with /skill-name.
> >
> > Create a skill when you keep pasting the same instructions, checklist, or multi-step procedure into chat, or when a section of CLAUDE.md has grown into a procedure rather than a fact. Unlike CLAUDE.md content, a skill’s body loads only when it’s used, so long reference material costs almost nothing until you need it.
> >
> > For built-in commands like /help and /compact, and bundled skills like /debug and /code-review, see the commands reference.
> >
> > Custom commands have been merged into skills. A file at .claude/commands/deploy.md and a skill at .claude/skills/deploy/SKILL.md both create /deploy and work the same way. Your existing .claude/commands/ files keep working. Skills add optional features: a directory for supporting files, frontmatter to control whether you or Claude invokes them, and the ability for Claude to load them automatically when relevant.

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/claude-code/skills>*