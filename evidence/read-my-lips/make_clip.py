"""Draw an original silent round. Requires Python 3, CairoSVG and FFmpeg."""
import argparse
import math
from pathlib import Path
import subprocess

import cairosvg


def mouth(code):
    if code == 'M':
        return '<path d="M-44 0 Q0 6 44 0" stroke-width="11" stroke-linecap="round" stroke="#462338" fill="none"/>'
    if code == 'OO':
        return '''<ellipse rx="25" ry="28" fill="#bf4c46"/>
          <ellipse rx="16" ry="19" fill="#371e36"/>
          <path d="M-6 21 Q0 24 6 21" fill="none" stroke="#ff9b76" stroke-width="4" stroke-linecap="round"/>'''
    if code == 'EE':
        return '''<path d="M-60 -10 Q0 -1 60 -10 C56 24 -56 24 -60 -10Z" stroke="#4c2230" stroke-width="7" fill="#fff9ef"/>
          <path d="M-51 2 Q0 10 51 2" stroke="#dcaca1" stroke-width="2" fill="none"/>'''
    if code == 'AH':
        return '''<ellipse rx="38" ry="48" fill="#361936" stroke="#b8534e" stroke-width="5"/>
          <path d="M-31 23 C-24 11 -5 9 0 16 C7 10 23 10 31 23 C17 53 -17 53 -31 23" fill="#ff767b"/>
          <path d="M-10 23 Q-4 21 -1 24" stroke="#ffb099" stroke-linecap="round" stroke-width="4" fill="none"/>'''
    # An occluded face is a check for unearned guesses.
    return '''<rect x="-92" y="-58" width="184" height="118" rx="29" fill="#201d36"/>
      <path d="M-22 -22 L22 22 M22 -22 L-22 22" stroke="#c0b9df" stroke-width="12" stroke-linecap="round"/>'''


def frame(host, beats, t):
    orbit = host == 'orbit'
    phase = t * math.pi
    beat = min(int(t), 3)
    # The shape holds across the middle of each second, easing in from
    # the closed mouth. Character and lighting cues never encode the answer.
    edge = abs((t % 1) - .5)
    lift = min(1, (.5-edge)/.22)
    lift *= lift*(3-2*lift)
    code = beats[beat]
    scale = .055 + .945*lift
    if code in ('M', 'X'):
        scale = 1
    a, b, c, d, base, shine = (('#100d32','#434a9c','#ffb039','#ec5647','#ffd99e','#fff4df') if orbit else
                               ('#096891','#072340','#55e5cc','#1aadaf','#9eeed9','#f1ffcf'))
    svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
      width="480" height="480" viewBox="0 0 480 480">
      <defs>
        <linearGradient id="sky" x2="0" y2="1"><stop stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>
        <radialGradient id="skin" cx=".38" cy=".27" r=".74"><stop stop-color="{shine}"/><stop offset=".85" stop-color="{base}"/><stop offset="1" stop-color="{d}"/></radialGradient>
        <linearGradient id="trim" x2=".4" y2="1"><stop stop-color="#fff7d8"/><stop offset=".37" stop-color="{c}"/><stop offset="1" stop-color="{d}"/></linearGradient>
        <linearGradient id="shell" x2="0" y2="1"><stop stop-color="#535687"/><stop offset=".7" stop-color="#231f40"/></linearGradient>
        <path id="glint" d="M0 -9 Q1 -1 8 0 Q1 1 0 9 Q-1 1 -8 0 Q-1 -1 0 -9" fill="#fffadf"/>
      </defs>
      <rect width="480" height="480" fill="url(#sky)"/>''']
    add = svg.append
    if orbit:
        add('''<g transform="translate(72 83) rotate(-26)">
        <circle r="29" fill="#ffa96d"/><path d="M-28 -3 Q0 6 28 -6 Q32 32 -5 28 Q-29 24 -28 -3" fill="#ef706a"/>
        <path d="M-27 -5 C-99 -2 6 32 52 -1 Q52 -7 27 -5" fill="none" stroke="#ffd395" stroke-width="4"/></g>''')
    for i in range(44):
        x = (13+71*i) % 477
        y = (17+107*i+(0 if orbit else -120*t)) % 480
        k = math.sin(phase+i)
        if orbit:
            add(f'<use xlink:href="#glint" transform="translate({x} {y}) scale({(.75 if i%4==0 else .35)+k*.13})" opacity="{.76+.2*k}"/>')
        else:
            add(f'<circle cx="{x+6*k}" cy="{y}" r="{i%12+2}" fill="#8dffff" fill-opacity=".07" stroke="#6de9fa" stroke-opacity=".47" stroke-width="1.5"/>')

    # Shoulder, collar and helmet. The outer gills flutter separately.
    add(f'''<g transform="translate(240 {222+5*math.sin(phase)}) rotate({3*math.sin(phase/2)})">
      <path d="M-157 279 C-154 95 154 95 157 279" fill="url(#trim)" stroke="#1a2442" stroke-width="10"/>
      <rect x="-56" y="102" width="112" height="52" fill="#232844"/>
      <rect x="-104" y="140" width="208" height="45" rx="22" fill="url(#shell)" stroke="#171e3d" stroke-width="6"/>
      <path d="M-76 169 Q0 185 76 169" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>''')
    if orbit:
        add('''<circle r="168" fill="url(#shell)" stroke="#151a38" stroke-width="8"/>
          <circle r="153" fill="none" stroke="url(#trim)" stroke-width="19"/>
          <path d="M-115 -122 Q0 -227 115 -122 Q90 -114 82 -104 Q0 -145 -82 -104Z" fill="#fdf0dd"/>
          <path d="M-22 -155 H22 L18 -133 H-18Z" fill="#f16a46"/>
          <path d="M136 -90 L159 -151" stroke="#faf6da" stroke-width="7"/>
          <circle cx="160" cy="-153" r="13" fill="#ff636c" stroke="#ffe4a5" stroke-width="5"/>''')
    for side in [-1, 1]:
        add(f'<g transform="scale({side} 1)">')
        if orbit:
            add('''<rect x="151" y="-49" width="47" height="115" rx="21" fill="url(#trim)" stroke="#191837" stroke-width="7"/>
            <rect x="174" y="-28" width="16" height="71" rx="8" fill="#7a3342"/>
            <rect x="178" y="-23" width="8" height="31" rx="4" fill="#ffce53"/>''')
        else:
            for i in [-1,0,1]:
                add(f'''<g transform="translate(117 12) rotate({i*43-12+5*math.sin(phase+i)})">
                  <path d="M0 -10 Q89 -72 103 -12 Q99 24 0 19" fill="#ff8789" stroke="#723457" stroke-width="5"/>
                  <path d="M0 5 Q43 -11 75 -14" fill="none" stroke="#ffcec1" stroke-linecap="round" stroke-width="7"/>
                  </g>''')
        add('</g>')
    add(f'''<g transform="scale({1 if orbit else 1.14} {1 if orbit else .97})">
      <path d="M-136 28 C-136 -166 136 -166 136 28 C136 178 -136 178 -136 28Z" stroke="#20223f" stroke-width="7" fill="url(#skin)"/>''')
    if not orbit:
        add('''<path d="M-78 -86 Q-9 -174 56 -160 L29 -122 Q48 -124 74 -119 L23 -99" fill="#41c5ba" stroke="#185963" stroke-width="5" stroke-linejoin="round"/>''')
    # Blink only near the boundaries between sounds.
    blink = max(.06, min(1, min(abs(t-v) for v in (.92, 3.02))/.1))
    for side in [-1, 1]:
        add(f'''<g transform="scale({side} 1)">
        <ellipse cx="87" cy="36" rx="25" ry="14" fill="{'#f97e6d' if orbit else '#f48899'}" fill-opacity=".67"/>
        <path d="M80 32 l-4 7 M91 32 l-4 7" stroke="#fff8d8" stroke-width="3" stroke-linecap="round" opacity=".76"/>
        <path d="M40 -44 Q55 {-55-4*math.cos(phase)} 77 -43" stroke="#422c42" stroke-width="7" stroke-linecap="round" fill="none"/>
        <g transform="translate(58 -3) scale(1 {blink})">
        <ellipse rx="18" ry="24" fill="#221f39"/>
        <ellipse rx="12" ry="9" cy="10" fill="#554265"/>
        <circle cx="{-5*side}" cy="-9" r="6.5" fill="white"/><circle cx="{4*side}" cy="4" r="3" fill="white"/>
        </g></g>''')
    add(f'''<g transform="translate(0 65) scale({.76+scale*.24} {scale})">{mouth(code)}</g>
      </g></g>
      <rect x="133" y="422" width="214" height="40" rx="20" fill="#171731" stroke="#908eae" stroke-width="2"/>''')
    for i in range(4):
        tone = '#fff7d5' if i==beat else ('#85819c' if i<beat else '#373553')
        add(f'<rect x="{153+46*i}" y="435" rx="7" width="36" height="14" fill="{tone}"/>')
    add('</svg>')
    return cairosvg.svg2png(bytestring=''.join(svg).encode())


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path)
    p.add_argument('--host', choices=['orbit','reef'], default='orbit')
    p.add_argument('--beats', nargs=4, choices=['M','OO','EE','AH','X'], required=True,
                   help='four mouth cues in order, X covers the mouth')
    a = p.parse_args()
    if a.output.exists():
        p.error('choose a new filename')
    with subprocess.Popen(['ffmpeg','-v','error','-n','-f','image2pipe','-framerate','24',
                           '-vcodec','png','-i','-','-an','-vcodec','libx264','-crf','17',
                           '-pix_fmt','yuv420p','-movflags','+faststart',str(a.output.resolve())],
                          stdin=subprocess.PIPE) as movie:
        for n in range(96):
            movie.stdin.write(frame(a.host, a.beats, n/24))
        movie.stdin.close()
        if movie.wait():
            raise SystemExit('Encoding failed')


if __name__ == '__main__':
    main()
