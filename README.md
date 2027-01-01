![Necat Budak — Web security and digital forensics, Istanbul](./bosphorus.png)

**Writing code since 2009** · Istanbul, Türkiye · [Türkçe](./TR.md)

I’m interested in what web applications leave behind in their logs. A question I like to start with is **what can we actually prove from these records?**

### Open source

**[Trust Wallet · TrustConnect #28](https://github.com/trustwallet/trust-connect-sdk/issues/28)** — Reported a missing installation detail for Solana and Bitcoin developers. Both React integrations depend on React Query v5.

**Bitcoin Core · Independent study** — How has the functional test directory changed across releases?

![Python file counts across eight Bitcoin Core releases](./core.png)

[Reproduce the count](./core_files.py) · [Inspect v32.0](https://github.com/bitcoin/bitcoin/tree/v32.0/test/functional)

The count grew from 103 to 284 top-level Python files, including helpers. File counts do not measure test coverage.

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
