"""Sample N synthetic viewers from segment probabilities and print the funnel.

Usage: python simulasi.py segmen.json [--n 500] [--seed 1]
       python simulasi.py --selftest
"""
import json
import random
import sys

AKSI = ["like", "save", "share", "comment", "follow"]


def validasi(data):
    slides = data["slides"]
    assert isinstance(slides, int) and slides >= 1, "slides harus bilangan >= 1"
    segs = data["segmen"]
    assert segs, "segmen kosong"
    total = sum(s["porsi"] for s in segs)
    assert abs(total - 1) < 0.01, f"total porsi harus 1, sekarang {total}"
    for s in segs:
        assert len(s["lanjut"]) == slides - 1, f"{s['nama']}: lanjut harus {slides - 1} angka"
        for k in ["berhenti", *s["lanjut"], *(s[a] for a in AKSI)]:
            p = s[k] if isinstance(k, str) else k
            assert 0 <= p <= 1, f"{s['nama']}: peluang di luar 0..1"


def simulasi(data, n=500, seed=1):
    validasi(data)
    rng = random.Random(seed)
    slides, segs = data["slides"], data["segmen"]
    hasil = {s["nama"]: {"orang": 0, "baca": [0] * slides, **{a: 0 for a in AKSI}} for s in segs}
    for seg in rng.choices(segs, weights=[s["porsi"] for s in segs], k=n):
        h = hasil[seg["nama"]]
        h["orang"] += 1
        if rng.random() >= seg["berhenti"]:
            continue
        dibaca = 1
        while dibaca < slides and rng.random() < seg["lanjut"][dibaca - 1]:
            dibaca += 1
        for i in range(dibaca):
            h["baca"][i] += 1
        # Aksi makin mungkin kalau makin banyak slide yang dibaca.
        for a in AKSI:
            if rng.random() < seg[a] * dibaca / slides:
                h[a] += 1
    return hasil


def cetak(hasil, slides, n):
    tot = {k: sum(h[k] for h in hasil.values()) for k in AKSI}
    baca = [sum(h["baca"][i] for h in hasil.values()) for i in range(slides)]
    print(f"Penonton: {n}")
    print("Retensi per slide:")
    for i, b in enumerate(baca, 1):
        print(f"  slide {i}: {b} orang ({b / n:.0%})")
    print("Aksi: " + ", ".join(f"{a} {tot[a]} ({tot[a] / n:.1%})" for a in AKSI))
    print("Per segmen:")
    for nama, h in hasil.items():
        aksi = ", ".join(f"{a} {h[a]}" for a in AKSI)
        print(f"  {nama}: {h['orang']} orang, stop {h['baca'][0]}, selesai {h['baca'][-1]}, {aksi}")


def selftest():
    seg = {"nama": "x", "porsi": 1, "berhenti": 1, "lanjut": [1, 0], "like": 1,
           "save": 0, "share": 0, "comment": 0, "follow": 0}
    h = simulasi({"slides": 3, "segmen": [seg]}, n=100)["x"]
    assert h["baca"] == [100, 100, 0] and h["save"] == 0 and 0 < h["like"] < 100
    try:
        simulasi({"slides": 3, "segmen": [{**seg, "porsi": 0.5}]})
        raise SystemExit("validasi porsi gagal")
    except AssertionError:
        pass
    print("selftest ok")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--selftest"]:
        selftest()
        sys.exit()
    opt = {args[i]: int(args[i + 1]) for i in range(1, len(args), 2)}
    with open(args[0]) as f:
        data = json.load(f)
    n = opt.get("--n", 500)
    cetak(simulasi(data, n, opt.get("--seed", 1)), data["slides"], n)
