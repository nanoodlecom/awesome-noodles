"""Check saved crop plans against the original drawings. No network or models."""
import argparse
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
WIDTH, HEIGHT, FPS = 640, 360, 24
HALF = HEIGHT * 9 / 32  # half a portrait in source pixels
SECONDS = range(5)
PATTERN = re.compile(r"^\s*(\d+)s?\s*\|\s*(\d+)%\s*\|\s*(BOTH|WIDE|SOLO|CHECK)\s*\|\s*(\S.*)$")


def parse(text):
    rows = []
    for line in text.splitlines():
        match = PATTERN.fullmatch(line)
        if match:
            second, center, mode, _ = match.groups()
            if int(second) != len(rows) or not 16 <= int(center) <= 84:
                raise ValueError("Use seconds 0 through 4 in order and centers from 16% to 84%.")
            rows.append((int(center), mode))
    if len(rows) != 5:
        raise ValueError("Expected five rows with second, center percentage, mode and cue.")
    return rows


def bounds(case, t):
    """The drawn bodies from left to right. Cables, water and shoreline are scenery."""
    if case in {"orange", "blue"}:
        orange, blue = 92 + 101 * t, 440 - 42 * t
        cars = ((orange - 40, orange + 40), (blue - 34, blue + 34))
        return cars if case == "orange" else cars[::-1]
    if case == "ferry":
        ferry = 548 - 102 * t
        return (ferry - 54, ferry + 54), (431, 475)
    if case == "red":
        red, mint = 148 + 76 * t, 463 - 3 * t
        return (red - 39, red + 39), (mint - 33, mint + 33)
    raise ValueError(case)


def covers(x, subject):
    return x - HALF <= subject[0] and subject[1] <= x + HALF


def fixed_center(case):
    """A 50% center with no proposed pair labels."""
    hits = [covers(WIDTH / 2, bounds(case, k / FPS)[0]) for k in range(4 * FPS + 1)]
    return {"main_inside": sum(hits[::FPS]), "main_frames_inside": sum(hits)}


def score(case, text):
    try:
        rows = parse(text)
    except ValueError as error:
        return {"accepted": False, "error": str(error)}
    stats = []
    for t, (center, mode) in enumerate(rows):
        x = WIDTH * center / 100
        main, extra = bounds(case, t)
        union = min(main[0], extra[0]), max(main[1], extra[1])
        fits = union[1] - union[0] <= 2 * HALF
        aim = union if fits else main
        ideal = max(HALF, min(WIDTH - HALF, sum(aim) / 2))
        stats.append({
            "second": t, "center_percent": center, "mode": mode,
            "expected": "BOTH" if fits else "WIDE",
            "main_inside": covers(x, main), "both_inside": covers(x, union),
            "center_error_px": round(abs(x - ideal), 2),
        })
    primary = sum(r["main_inside"] for r in stats)
    correct = sum(r["mode"] == r["expected"] for r in stats)
    false_both = sum(r["mode"] == "BOTH" and not r["both_inside"] for r in stats)
    track = 0
    for k in range(4 * FPS + 1):
        i = min(k // FPS, 3)
        a, b = rows[i][0], rows[i + 1][0]
        center = a + (b - a) * (k / FPS - i)
        track += covers(WIDTH * center / 100, bounds(case, k / FPS)[0])
    return {
        "accepted": primary == 5 and correct >= 4 and not false_both,
        "main_inside": primary, "correct_modes": correct, "false_both": false_both,
        "both_inside": sum(r["both_inside"] for r in stats),
        "both_possible": sum(r["expected"] == "BOTH" for r in stats),
        "main_frames_inside": track, "frames_checked": 4 * FPS + 1,
        "mean_center_error_px": round(sum(r["center_error_px"] for r in stats) / 5, 2),
        "samples": stats,
    }


def preview(clip, plan, output):
    """Optional local, silent proof of the five keyframes on a 16:9 source."""
    rows = parse(plan.read_text(encoding="utf-8"))
    if output.suffix.lower() != ".mp4":
        raise ValueError("Use a new .mp4 filename for the preview.")
    source = ["-protocol_whitelist", "file", "-i", str(clip.resolve(strict=True))]
    probe = subprocess.check_output(["ffprobe", "-v", "error", *source, "-select_streams", "V:0",
        "-show_entries", "stream=duration,width,height,sample_aspect_ratio:stream_side_data=rotation",
        "-of", "json"])
    stream, = json.loads(probe)["streams"]
    if (stream["width"] * 9 != stream["height"] * 16
            or stream.get("sample_aspect_ratio", "1:1") not in {"1:1", "N/A"}
            or any(s.get("rotation") for s in stream.get("side_data_list", []))
            or float(stream.get("duration", 0)) <= 4):
        raise ValueError("Use an unrotated 16:9 clip longer than 4 seconds with square pixels.")
    # At 1024×576, 324 pixels is exactly one portrait. Only validated integers
    # enter the filter. Keep the first four seconds through the final sample.
    centers = [center for center, _mode in rows]
    expr = str(centers[-1])
    for t in reversed(range(4)):
        a, b = centers[t:t+2]
        expr = f"if(lt(t,{t+1}),{a}+({b-a})*(t-{t}),{expr})"
    video = ("setpts=PTS-STARTPTS,fps=24,scale=1024:576,setsar=1,format=yuv444p,"
             f"crop=324:576:x='round(10.24*({expr})-162)':y=0,format=yuv420p")
    subprocess.run(["ffmpeg", "-v", "error", "-nostdin", "-n", *source,
                    "-map", "0:V:0", "-map_metadata", "-1", "-an", "-vf", video,
                    "-frames:v", "97", "-c:v", "libx264", "-crf", "17",
                    "-movflags", "+faststart", str(output.resolve())], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--preview", nargs=3, type=Path, metavar=("CLIP", "PLAN", "OUTPUT"))
    mode.add_argument("--score", nargs=2, metavar=("SUBJECT", "PLAN"),
                      help="Check an edited plan for orange, blue, ferry or red.")
    args = parser.parse_args()
    if args.preview:
        try:
            preview(*args.preview)
        except (OSError, ValueError, subprocess.CalledProcessError) as error:
            parser.error(str(error))
    elif args.score:
        case, filename = args.score
        if case not in {"orange", "blue", "ferry", "red"}:
            parser.error("Choose orange, blue, ferry or red.")
        print(json.dumps(score(case, Path(filename).read_text(encoding="utf-8")), indent=2))
    else:
        records = json.loads((HERE / "trials.json").read_text(encoding="utf-8"))
        for case, baseline in records["fixed_center"].items():
            if fixed_center(case) != baseline:
                raise SystemExit(f"Center crop changed for {case}")
            print(case, "fixed", json.dumps(baseline))
        for r in records["runs"]:
            actual = score(r["case"], r["reply"])
            if actual != r["score"]:
                raise SystemExit(f"Scores changed for {r['name']}")
            print(r["name"], json.dumps({k: v for k, v in actual.items() if k != "samples"}))
