# Multi-agent coordination patterns: Five approaches and when to use them

| Metadata | Nilai |
|---|---|
| Kategori | Fundamental Agen AI & Pola Arsitektur |
| Jenis Sumber | Blog (claude.com / anthropic.com/news) |
| Tanggal Publikasi | 2026-04-10 |
| Sumber (Source) | <https://claude.com/blog/multi-agent-coordination-patterns> |
| File Mentah | `_raw/multi-agent-coordination-patterns.txt` |

## Ringkasan (Bahasa Indonesia)

Lanjutan artikel sebelumnya — untuk tim yang sudah memutuskan memakai multi-agen dan perlu memilih **pola koordinasi**. Membahas lima pola: (1) **Generator-verifier** — output kritis dengan kriteria evaluasi eksplisit (generator membuat, verifier menilai & memberi feedback dalam loop); (2) **Orchestrator-subagent** — dekomposisi tugas yang jelas dengan subtask terbatas; (3) **Agent teams** — subtask paralel, independen, berjalan lama; (4) **Message bus** — pipeline event-driven dengan ekosistem agen yang tumbuh; (5) **Shared-state** — kerja kolaboratif di mana agen membangun di atas temuan satu sama lain. Rekomendasi: mulai dari pola paling sederhana, amati di mana ia kesulitan, lalu berevolusi. Setiap pola dijelaskan mekanisme, kelebihan, dan keterbatasannya.

## Kutipan Asli (English — verbatim excerpt)

> Multi-agent coordination patterns: Five approaches and when to use them
> >
> > Multi-agent coordination patterns: Five approaches and when to use them
> >
> > Five multi-agent coordination patterns, their trade-offs, and when to evolve from one to another.
> >
> > In an earlier post, we explored when multi-agent systems provide value and when a single agent is the better choice. This post is for teams that have made that call and now need to decide which coordination pattern fits their problem.
> >
> > We've seen teams choose patterns based on what sounds sophisticated rather than what fits the problem at hand. We recommend starting with the simplest pattern that could work, watching where it struggles, and evolving from there. This post examines the mechanics and limitations of five patterns:
> >
> > Generator-verifier, for quality-critical output with explicit evaluation criteria
> >
> > Orchestrator-subagent, for clear task decomposition with bounded subtasks

---
*Sumber resmi: <https://claude.com/blog/multi-agent-coordination-patterns>*

<!-- Link diperbarui 2026-06-18: migrasi www.anthropic.com → claude.com (URL lama 404, diganti ke URL resmi hidup). -->
