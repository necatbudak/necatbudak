![Necat Budak — Web security and digital forensics, Istanbul](./bosphorus.png)

[On GitHub since 28 September 2019](https://github.com/necatbudak?tab=overview&from=2019-09-28&to=2019-12-31) · [Türkçe](./TR.md)

I’m interested in what web applications leave behind in their logs. A question I like to start with is **what can we actually prove from these records?**

### Did the download happen after revocation?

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
