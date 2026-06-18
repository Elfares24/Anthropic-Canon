# Using Claude Code: session management and 1M context

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-04-15 |
| Sumber (Source) | <https://claude.com/blog/using-claude-code-session-management-and-1m-context> |
| File Mentah | `_raw/claude-code-session-management-1m-context.txt` |

## Ringkasan (Bahasa Indonesia)

Panduan praktis mengelola **sesi, konteks, dan compaction** di Claude Code, terutama setelah update **konteks 1 juta token**. Dilatari peluncuran `/usage` (slash command untuk memahami penggunaan). Membahas variasi cara pengguna mengelola sesi: satu/dua sesi terbuka di terminal vs sesi baru tiap prompt; kapan memakai compact, rewind, atau subagent; apa yang menyebabkan compact/sesi buruk. Memberi panduan membuat keputusan yang tepat di tiap titik.

## Kutipan Asli (English — verbatim excerpt)

> How you manage sessions, context, and compaction in Claude Code shapes your results more than you might expect. Here's a practical guide to making the right call at every turn.
> >
> > We released /usage, a new slash command to help you understand your usage with Claude Code. This feature was informed by a number of conversations with customers.
> >
> > What came up again and again in these calls is that there is a lot of variance in how users manage their sessions, especially with our new update to 1 million context in Claude Code.
> >
> > Do you only use one session or two sessions that you keep open in a terminal? Do you start a new session with every prompt? When do you use compact, rewind or subagents? What causes a bad compact or bad session?
> >
> > There’s a surprising amount of detail here that can really shape your experience with Claude Code and almost all of it comes from managing your context window.
> >
> > The context window is everything the model can "see" at once when generating its next response. It includes your system prompt, the conversation so far, every tool call and its output, and every file that's been read. Claude Code has a context window of one million tokens.

---
*Sumber resmi: <https://claude.com/blog/using-claude-code-session-management-and-1m-context>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
