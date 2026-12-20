"""Draw the opening spread, rings and printer's stars for the jacket in SVG."""
import math
from pathlib import Path

def engraving(light=False):
    ink, gold, copper, page = '#102e33', '#e6b977', '#bd754e', '#fff4d8'
    if light:
        ink, gold, copper, page = '#ffffff', '#99542b', '#be8a57', '#175559'
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="800" height="416" viewBox="0 0 800 416">']
    def stroke(data, width=1.6, colour=gold, fill="none", extra=""):
        lines.append(f'<path d="{data}" fill="{fill}" stroke="{colour}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')
    def star(x,y,r,colour=gold):
        p='M'+' L'.join(f'{x+rad*math.cos(i*math.pi/4):.2f} {y+rad*math.sin(i*math.pi/4):.2f}' for i,rad in enumerate([r*.73,r*.24,r,r*.24]*2))
        stroke(p+'Z',0,colour,colour)
    # The five expansions in Pesachim, seen in section above the page.
    for i,rad in enumerate((230,220,193,157,117)):
        d=f'M{400-rad} 252 A{rad} {rad} 0 0 1 {400+rad} 252'
        stroke(d, 2.4 if i==0 else 1.4, gold if i!=3 else copper, extra='stroke-dasharray="1 6"' if i==2 else '')
    for i in range(-42,43):
        a=math.pi*i/90
        r0=222 if i%5 else 212
        x,y=math.sin(a),-math.cos(a)
        stroke(f'M{400+r0*x:.3f} {252+r0*y:.3f} L{400+229*x:.3f} {252+229*y:.3f}',1.4)
    # Sun, its hatched lower half, and the meridian.
    stroke('M400 15 V337',1.6,copper)
    for i in range(-12,13):
        a=i*math.pi/24
        r1=84
        r2=133 if i%3==0 else 109
        x,y=math.sin(a),-math.cos(a)
        stroke(f'M{400+r1*x:.2f} {247+r1*y:.2f} L{400+r2*x:.2f} {247+r2*y:.2f}',1.4,copper)
    stroke('M328 246 A72 72 0 0 1 472 246 Z',2,gold,gold)
    for i in range(1,12):
        w=(72**2-(i*5)**2)**.5
        stroke(f'M{400-w:.2f} {247-i*5} H{400+w:.2f}',3.8-i*.31,ink)
    for sign in (1,-1):
        lines.append('<g'+(' transform="translate(800,0) scale(-1,1)"' if sign<0 else '')+'>')
        for x,y,r in [(110,165,12),(151,102,6),(212,67,4),(260,138,8),(333,112,5),(307,33,4),(77,202,4)]:
            star(x,y,r,page)
        for i in range(11):
            stroke(f'M{49+i*4} {246+i*6} H400',1.2 if i else 2,gold if not i%3 else copper)
        # Boards and a turned leaf, repeated around a shared gutter.
        stroke('M400 345 C305 276 213 319 112 277 L38 350 Q203 379 356 379 Q378 406 400 405Z',3,gold,ink)
        stroke('M400 355 C306 308 194 360 57 335 L126 256 C222 298 307 239 400 315Z',1.8,gold,ink)
        for i in range(7):
            stroke(f'M{66+i*10} {336-i*7} C{203+i*9} {357-i*7} {314-i*2} {301-i*5} 400 {358-i*4}',1.35,copper if i%2==0 else gold)
        stroke('M400 333 C312 256 224 346 82 314 L145 218 C240 256 322 188 400 299Z',2.4,page,ink)
        for i in range(10):
            u=i/9
            stroke(f'M{93+54*u:.2f} {308-82*u:.2f} C{220+17*u:.2f} {336-87*u:.2f} 319 {248-47*u:.2f} 400 {332-29*u:.2f}',1.55,gold if i%3==0 else page)
        stroke('M400 324 C322 234 195 314 121 274 L202 175 C281 207 350 195 400 298Z',2.4,page,ink)
        for i in range(11):
            u=i/10
            stroke(f'M{129+74*u:.2f} {270-88*u:.2f} C{208+76*u:.2f} {306-95*u:.2f} {324+27*u:.2f} {232-32*u:.2f} 400 {323-18*u:.2f}',1.7,gold if i%3==0 else page)
        stroke('M400 370 Q375 368 364 361 Q320 354 262 360',1.8,gold)
        lines.append('</g>')
    star(400,83,24,page)
    star(400,382,13,gold)
    lines.append('</svg>')
    return '\n'.join(lines)+'\n'

if __name__=="__main__":
    path=Path(__file__).resolve().parents[1]/'cover'
    path.mkdir(exist_ok=True)
    (path/'folio.svg').write_text(engraving())
    (path/'folio-light.svg').write_text(engraving(light=True))
