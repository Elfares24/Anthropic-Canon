# Auto mode for Claude Code

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-03-24 |
| Sumber (Source) | <https://claude.com/blog/auto-mode> |
| File Mentah | `_raw/auto-mode-for-claude-code.txt` |

## Ringkasan (Bahasa Indonesia)

Memperkenalkan **auto mode** — permission mode baru di Claude Code di mana Claude membuat keputusan izin atas nama Anda, dengan *safeguard* yang memonitor aksi sebelum dijalankan. Ini jalan tengah antara default yang konservatif (minta persetujuan tiap file write & bash command) dan `--dangerously-skip-permissions` yang berisiko. Sebelum tiap tool call dijalankan, sebuah *classifier* memeriksa aksi berpotensi destruktif (hapus massal file, eksfiltrasi data sensitif, eksekusi kode berbahaya). Tersedia sebagai research preview di Team plan, menyusul ke Enterprise & API.

## Kutipan Asli (English — verbatim excerpt)

> Auto mode provides a safer long-running alternative to --dangerously-skip-permissions.
> >
> > Today, we're introducing auto mode, a new permissions mode in Claude Code where Claude makes permission decisions on your behalf, with safeguards monitoring actions before they run. It's available now as a research preview on the Team plan, and coming to the Enterprise plan and API users in the coming days.
> >
> > Claude Code's default permissions are purposefully conservative: every file write and bash command asks for approval. It’s a safe default, but it means you can't kick off a large task and walk away, since Claude will request frequent human approvals along the way. While some developers choose to bypass permission checks with --dangerously-skip-permissions, skipping permissions can result in dangerous and destructive outcomes and should not be used outside of isolated environments.
> >
> > Auto mode is a middle path that lets you run longer tasks with fewer interruptions while introducing less risk than skipping all permissions. Before each tool call runs, a classifier reviews it to check for potentially destructive actions like mass deleting files, sensitive data exfiltration, or malicious code execution.

---
*Sumber resmi: <https://claude.com/blog/auto-mode>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
