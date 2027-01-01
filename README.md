![Necat Budak — header](https://capsule-render.vercel.app/api?type=waving&color=0:0b1220,100:0f766e&height=200&section=header&text=NECAT%20BUDAK&fontColor=e6edf7&fontSize=52&desc=Web%20Security%20%C2%B7%20Digital%20Forensics%20%C2%B7%20Python%20%C2%B7%20Blockchain&descAlignY=68&descSize=16)

<p align="center">
  <a href="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=16&pause=1400&color=22D3EE&center=true&vCenter=true&width=700&lines=Writing+code+since+2009;What+can+we+actually+prove+from+these+records%3F;Istanbul+%C2%B7+T%C3%BCrkiye">
    <img alt="Typing banner" src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&size=16&pause=1400&color=22D3EE&center=true&vCenter=true&width=700&lines=Writing+code+since+2009;What+can+we+actually+prove+from+these+records%3F;Istanbul+%C2%B7+T%C3%BCrkiye">
  </a>
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Web security" src="https://img.shields.io/badge/Web%20Security-0f172a?style=for-the-badge&logo=owasp&logoColor=22d3ee">
  <img alt="Digital forensics" src="https://img.shields.io/badge/Digital%20Forensics-0f172a?style=for-the-badge&logo=gnometerminal&logoColor=34d399">
  <img alt="Bitcoin" src="https://img.shields.io/badge/Bitcoin-F7931A?style=for-the-badge&logo=bitcoin&logoColor=white">
  <img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=for-the-badge&logo=linux&logoColor=0f172a">
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white">
  <img alt="Solidity" src="https://img.shields.io/badge/Solidity-363636?style=for-the-badge&logo=solidity&logoColor=white">
  <img alt="Twitter" src="https://img.shields.io/badge/@nejatbudak-0f172a?style=for-the-badge&logo=x&logoColor=white">
</p>

**Writing code since 2009** · Istanbul, Türkiye · [Türkçe](./TR.md)

I’m interested in what web applications leave behind in their logs. A question I like to start with is **what can we actually prove from these records?**

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg">
    <img alt="GitHub stats" src="./assets/stats-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/heatmap-dark.svg">
    <img alt="Contribution calendar: every day of the last year" src="./assets/heatmap-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/activity-dark.svg">
    <img alt="Monthly contributions" src="./assets/activity-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/languages-dark.svg">
    <img alt="Language spectrum" src="./assets/languages-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/necatbudak/necatbudak/output/snake-dark.svg">
    <img alt="Contribution snake" src="https://raw.githubusercontent.com/necatbudak/necatbudak/output/snake.svg" width="100%">
  </picture>
</p>

### Tools you can run

- [core-test-inventory](https://github.com/necatbudak/core-test-inventory) — Compare Bitcoin Core functional test files across releases.
- [audit-timeline-lab](https://github.com/necatbudak/audit-timeline-lab) — Reconstruct a timeline from audit records with different UTC offsets.
- [contribution-calendar-csv](https://github.com/necatbudak/contribution-calendar-csv) — Export daily GitHub activity levels for your own heatmap.

### GitHub contribution history

[![GitHub contribution history](./activity.png)](https://github.com/necatbudak?tab=overview)

[![Daily GitHub activity in 2026](./calendar-2026.svg)](https://github.com/necatbudak/calendar-csv-to-svg)


### Open source

**[Trust Wallet · TrustConnect](https://github.com/trustwallet/trust-connect-sdk)** — Reported a missing installation detail for Solana and Bitcoin developers ([issue #28](https://github.com/trustwallet/trust-connect-sdk/issues/28)) and opened a documentation fix so the shared React Query v5 requirement is visible to every network. Both React integrations depend on React Query v5 at runtime.

**Bitcoin Core · Independent study** — How has the functional test directory changed across releases?

![Python file counts across eight Bitcoin Core releases](./core.png)

[Reproduce the count](./core_files.py) · [Inspect v32.0](https://github.com/bitcoin/bitcoin/tree/v32.0/test/functional)

The count grew from 103 to 284 top-level Python files, including helpers. File counts do not measure test coverage.

### Engineering journal

I keep a public [engineering journal](https://github.com/necatbudak/engineering-journal): one short note and several small, runnable drills every day across Python, TypeScript, JavaScript, Go, Rust, C, Solidity, Shell and SQL. The contribution matrix above is built from that work.

### Did the download happen after revocation?

[![New York · Reykjavik · Istanbul](./atlantic.png)](./clocks.geojson)

Synthetic events · Local times · [Natural Earth](https://www.naturalearthdata.com/)

The web server recorded a download at `12:00:02 +03:00`. The identity service logged a session revocation at `09:00:04 UTC`. At a glance, the download looks almost three hours late.

Here’s what happens when [a small Python script](./timeline.py) puts all three synthetic records on the same clock.

```text
2026-04-12 08:59:58Z  auth  session opened
2026-04-12 09:00:02Z  web   report downloaded
2026-04-12 09:00:04Z  auth  session revoked
```

The download appears **two seconds before** revocation. To establish the actual order, I’d check clock drift and whether each service timestamps the request or its completion. I’d also need a shared session ID to tie these events together.

### How often do local clocks get the order wrong?

![Offset matrix and UTC timeline. 351 reversed pairs before normalization, zero after.](./offsets.png)

Each square pairs two whole-hour offsets from UTC−12 to UTC+14. Orange marks pairs that reverse the order if we strip the offsets. The grid covers simulated combinations, so the ratio doesn’t estimate real-world error rates.

[Run the experiment](./clocks.py) · [Explore the three example cities](./clocks.geojson) · [Inspect the tests](./test_timeline.py)

<details>
<summary>Reproduce locally with Python 3.9+ · Standard library only</summary>

```sh
git clone https://github.com/necatbudak/necatbudak.git
cd necatbudak
python timeline.py
python clocks.py
python -m unittest
```

</details>

---

<p align="center">
  <sub>Profile graphics are rendered from the GitHub API by <a href="./scripts/generate_profile.py">scripts/generate_profile.py</a> and refreshed daily.</sub>
</p>
