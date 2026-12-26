# A countdown for a game

Tap along with the laser, then play its echo mix. The third zap gets louder in the countdown and quieter in the mix. Download any WAV to use it in a game or edit.

| Sound | Four-hit countdown | Button sound | Three fading echoes |
| --- | --- | --- | --- |
| Hollow woodblock | [Countdown](block-countdown.wav) | [First hit](block-hit.wav) | [Mix](block-echo.wav) |
| Arcade laser | [Countdown](laser-countdown.wav) | [First zap](laser-hit.wav) | [Mix](laser-echo.wav) |

![Woodblock and laser levels over two seconds. The countdowns have four similar peaks. The mixes get quieter with each repeat.](levels.svg)

## Make your own

The [countdown recipe](../../recipes/echo-check.md) uses one ElevenLabs Sound Effects v3 request. Describe a short sound in the plural, such as “tiny robot switches snapping shut.” Save **Full cue** and **First hit**. First hit takes the opening 100 ms, so move its start or change its length if you hear silence or a clipped sound.

To set the echoes precisely, [open the free mixer in Nanoodle](https://nanoodle.com/#g=H4sIAAAAAAAAA62Sz27bMAzGX4XgWTASxw46PcMGDFsPLdYdNJmtBUuiK8n5s8DvPihOHAfYMTfSH_Uj-dEn3KFcC_TcUET564SmQYl6jQLTsaccs3PkEwr0yuUPP5MKCVoKhAIPKLelwCPKqha4R7mpS4HvhmwTUZ4w0SGhxO9DAvYEseWQIPLgGzAeXnkI0JpUwHM4goLOs-4EKPireuAACrRyFBRoa3RXvPk3_2PwkBhaUgFMgj88eE2Q2kAEyTiKBXwzB9ixHRyBiblNT0GTTwVMo5_LQAXKWiTNvokFfCW1yyACq2KCFJTuwA2JmtyvI-pBwedgKAH5xviPAgVqthxQ4pGs5T2Oo7g4GJXrLd1cVENvWTU3F6-r33u4Xv3HxBuVdMs3pjMHNTSGb9Dnsw25iuIFXH1ZXqe6v47jJj9L_EGppYACY3YIJa5Q4OQhSlyvVlepzFpRz2rOt7O6ycWzlrPN9qpVWVu8zHlZXtX6rD7Nan2eYRx_C7TGd4t_0-YG74FdXsBPC8xu93yefrJlFJh4UXVx775m9taWD-SWS_DmgeDNElw9EFwtwfUDwfV0RZ_JVb5mg3IrcGdonx_2yr-gXFciR69TFLWyhHJVPNXj-A-TxnuQowQAAA) or [load the mixer graph](exact.noodle-graph.json). Upload one short sound in **Your hit** and press **Run**. Try the saved [first zap](laser-hit.wav). The editor mixes four copies on your device at 0, 0.5, 1 and 1.5 seconds, with gains of 100%, 60%, 36% and 22%. Track five stays muted to leave a quiet ending. For a faster bounce, change starts 2–5 to 0.3, 0.6, 0.9 and 1.2 seconds.

## What changed on 26 December 2026

We tried seven ways to get a woodblock sound with three fading repeats. A **120 BPM countdown** gave the closest timing. We then kept the graph fixed and changed just the sound to arcade laser zaps. Both countdowns got the count, gaps and quiet ending right. Neither faded steadily.

| Recording | Attacks | Gaps in ms | Passed | Reported USD |
| --- | ---: | --- | ---: | ---: |
| [ElevenLabs v3, plain echo](trials/room.mp3) | 1 | — | 1/4 | 0.008 |
| [v3, four timestamps](trials/times.mp3) | 1 | — | 1/4 | 0.008 |
| [v3, loud to faint](trials/pulses.mp3) | 6 | 240–245 | 1/4 | 0.008 |
| [v3, more space](trials/slower.mp3) | 11 | 120–130 | 1/4 | 0.008 |
| [Sonilo v1.1, same prompt](trials/sonilo.m4a) | 4 | 1715, 285, 350 | 2/4 | 0.0054 |
| [Sonilo, shorter game cue](trials/pairs.wav) | 4 | 100, 890, 110 | 2/4 | 0.0036 |
| [v3, woodblock countdown](block-countdown.wav) | 4 | 495, 500, 500 | 3/4 | 0.006 |
| [v3, held-out laser](laser-countdown.wav) | 4 | 500, 500, 500 | 3/4 | 0.006 |
| [Editor mix, woodblock](block-echo.wav) | 4 | 500, 500, 500 | 4/4 | 0 |
| [Editor mix, laser](laser-echo.wav) | 4 | 500, 500, 500 | 4/4 | 0 |

The first eight rows are single live takes. The runner reported $0.053 total. These are observations from one pass per condition, and several prompts changed duration too. We selected the countdown by its measured result. The last two rows use its saved first hits in a **separate editor graph**. We opened the share link in the local editor and saved the resulting WAVs. The fourth hit was 13.2 dB below the first both times.

## Measure a clip

Score one point each for four attacks, three gaps of 400–600 ms, a drop of at least 1 dB on every repeat and a final 120 ms below −30 dB relative to the loudest frame. The detector measures mono audio at 16 kHz in 5 ms RMS frames. It looks for peaks above −32 dB at least 100 ms apart, with a rise of at least 12 dB over a 20 ms trough in the preceding 50 ms. We required that sustained trough after a single quiet frame in the first take caused false repeats, then scored all files with the same detector. Brief sounds that blend together can still fool it. Listen for the intended sound as well.

Use Python 3 and FFmpeg from this folder. The last two commands give terminal users a local alternative to the editor mixer. The script finds the first strong sound, fades the cut and adds a 50 ms lead-in. Change the example delay and gain to taste.

```sh
python3 measure.py trials/* *-countdown.wav *-echo.wav
python3 bounce.py laser-countdown.wav quick.wav --delay-ms 300 --decay 0.55
python3 measure.py quick.wav
```

The faster version intentionally misses the half-second timing target. Leave off both options to test the original 500 ms delay.
