# Introducing routines in Claude Code

| Metadata | Nilai |
|---|---|
| Kategori | Claude Code (Agentic Coding) |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-04-14 |
| Sumber (Source) | <https://claude.com/blog/introducing-routines-in-claude-code> |
| File Mentah | `_raw/introducing-routines-in-claude-code.txt` |

## Ringkasan (Bahasa Indonesia)

Memperkenalkan **routines** di Claude Code (research preview) — otomasi yang dikonfigurasi sekali (prompt, repo, connectors) lalu dijalankan terjadwal, via API call, atau sebagai respons event. Routines berjalan di infrastruktur web Claude Code, jadi tidak bergantung pada laptop Anda menyala. Developer sebelumnya harus mengelola sendiri cron job, infrastruktur, dan tooling tambahan (mis. MCP server); routines hadir dengan akses ke repo & connectors sehingga otomasi bisa dipaketkan dan dijadwalkan.

## Kutipan Asli (English — verbatim excerpt)

> Define repeatable routines that work your backlog, review your PRs, and respond to events in the cloud.
> >
> > Today, we're introducing routines in Claude Code in research preview. A routine is a Claude Code automation you configure once — including a prompt, repo, and connectors — and then run on a schedule, from an API call, or in response to an event. Routines run on Claude Code’s web infrastructure, so nothing depends on your laptop being open.
> >
> > Developers already use Claude Code to automate the software development cycle, but until now, they've managed cron jobs, infrastructure, and additional tooling like MCP servers themselves. Routines ship with access to your repos and your connectors, so you can package up automations and set them to run on a schedule or trigger.
> >
> > Give Claude Code a prompt and a cadence (hourly, nightly, or weekly) and it runs on that schedule:
> >
> > Every night at 2am: pull the top bug from Linear, attempt a fix, and open a draft PR.

---
*Sumber resmi: <https://claude.com/blog/introducing-routines-in-claude-code>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
