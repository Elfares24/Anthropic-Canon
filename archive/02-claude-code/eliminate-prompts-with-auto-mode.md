# Eliminate prompts with auto mode (Docs: permission mode)

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Dokumentasi (docs.anthropic.com) |
| Tanggal Publikasi | — |
| Sumber (Source) | <https://docs.anthropic.com/en/docs/claude-code/permissions> |
| File Mentah | `_raw/eliminate-prompts-with-auto-mode.txt` |

## Ringkasan (Bahasa Indonesia)

Dokumentasi permission mode Claude Code (terkait auto mode) — menjelaskan cara mengurangi/menghilangkan prompt persetujuan berulang dengan memilih mode izin yang tepat, sambil menjaga keseimbangan antara otonomi agen dan keamanan. Menjelaskan trade-off tiap mode antara tingkat pengawasan dan kelancaran alur kerja.

## Kutipan Asli (English — verbatim excerpt)

> Use this file to discover all available pages before exploring further.
> >
> > Control whether Claude asks before editing files or running commands. Cycle modes with Shift+Tab in the CLI or use the mode selector in VS Code, Desktop, and claude.ai.
> >
> > When Claude wants to edit a file, run a shell command, or make a network request, it pauses and asks you to approve the action. Permission modes control how often that pause happens. The mode you pick shapes the flow of a session: default mode has you review each action as it comes, while looser modes let Claude work in longer uninterrupted stretches and report back when done. Pick more oversight for sensitive work, or fewer interruptions when you trust the direction.
> >
> > Each mode makes a different tradeoff between convenience and oversight. The table below shows what Claude can do without a permission prompt in each mode.
> >
> > acceptEdits	Reads, file edits, and common filesystem commands (mkdir, touch, mv, cp, etc.)	Iterating on code you’re reviewing

---
*Sumber resmi: <https://docs.anthropic.com/en/docs/claude-code/permissions>*