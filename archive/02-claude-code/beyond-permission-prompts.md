# Beyond permission prompts: making Claude Code more secure and autonomous

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2025-10-08 |
| Sumber (Source) | <https://claude.com/blog/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous> |
| File Mentah | `_raw/beyond-permission-prompts.txt` |

## Ringkasan (Bahasa Indonesia)

Memperkenalkan dua fitur baru di Claude Code yang dibangun di atas **sandboxing** untuk membuat Claude lebih aman sekaligus lebih otonom. Latar masalah: memberi Claude akses luas ke codebase berisiko (terutama *prompt injection*, mis. Claude menghapus file yang tidak diinginkan). Solusi: isolasi filesystem & network yang ditegakkan OS, sehingga Claude bisa menjalankan banyak perintah tanpa berhenti minta izin, tapi tetap dalam batas yang Anda definisikan.

## Kutipan Asli (English — verbatim excerpt)

> Beyond permission prompts: making Claude Code more secure and autonomous
> >
> > See Claude Code in action—from concept to commit in one seamless workflow.
> >
> > Beyond permission prompts: making Claude Code more secure and autonomous
> >
> > In Claude Code, Claude writes, tests, and debugs code alongside you, navigating your codebase, editing multiple files, and running commands to verify its work. Giving Claude this much access to your codebase and files can introduce risks, especially in the case of prompt injection, such as Claude deleting files you didn't intend.
> >
> > To help address this, we’ve introduced two new features in Claude Code built on top of sandboxing, both of which are designed to provide a more secure place for developers to work, while also allowing Claude to run more autonomously and with fewer permission prompts. ByThese features are examples of native sandboxing: defining set boundaries within which Claude can work freely, they increase security and agency..

---
*Sumber resmi: <https://claude.com/blog/beyond-permission-prompts-making-claude-code-more-secure-and-autonomous>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
