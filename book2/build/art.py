# Original line-art vignettes (hand-written SVG paths)
S='fill="none" stroke="#3a3a3a" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"'
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><g {S}>{body}</g></svg>'
ICONS={
'paw': '<path d="M32 33c-7 0-13 7-13 12 0 5 5 6 8 5 3-1 7-1 10 0 3 1 8 0 8-5 0-5-6-12-13-12z"/><ellipse cx="17.5" cy="29" rx="4" ry="5" transform="rotate(-20 17.5 29)"/><ellipse cx="26.5" cy="20" rx="4" ry="5.5" transform="rotate(-8 26.5 20)"/><ellipse cx="37.5" cy="20" rx="4" ry="5.5" transform="rotate(8 37.5 20)"/><ellipse cx="46.5" cy="29" rx="4" ry="5" transform="rotate(20 46.5 29)"/>',
'bone': '<g transform="rotate(-35 32 32)"><path d="M23.66 28H40.34A6 6 0 1 1 46 32A6 6 0 1 1 40.34 36H23.66A6 6 0 1 1 18 32A6 6 0 1 1 23.66 28Z"/></g>',
'leash': '<path d="M16 30C8 22 14 10 24 12C34 14 32 30 24 34"/><path d="M24 34C34 40 40 46 46 50"/><circle cx="50" cy="52" r="4.5"/><path d="M14 28L24 34"/>',
'tag': '<circle cx="32" cy="38" r="17"/><circle cx="32" cy="14" r="4"/><path d="M32 18V21"/><path d="M32 47C22 40 24 31 29 31C31 31 32 33 32 34C32 33 33 31 35 31C40 31 42 40 32 47Z"/>',
'leaf': '<path d="M14 50C12 28 28 12 52 12C52 36 38 52 14 50Z"/><path d="M14 50L40 24"/><path d="M26 38L26 28M32 32L40 32"/>',
'heart': '<path d="M32 52C8 36 14 14 26 14C30 14 32 17 32 21C32 17 34 14 38 14C50 14 56 36 32 52Z"/>',
'cloud': '<path d="M20 46H46A9 9 0 0 0 46 28A13 13 0 0 0 22 26A10 10 0 0 0 20 46Z"/>',
'star': '<path d="M32 10L38 25L54 26L42 37L46 53L32 44L18 53L22 37L10 26L26 25Z"/>',
'bowl': '<path d="M10 30H54C54 44 45 52 32 52C19 52 10 44 10 30Z"/><path d="M22 58H42"/><path d="M20 24C22 20 26 20 28 24M34 22C36 18 40 18 42 22"/>',
'moon': '<path d="M40 10A22 22 0 1 0 54 42A17 17 0 0 1 40 10Z"/><path d="M50 14V20M47 17H53"/>',
'sun': '<circle cx="32" cy="32" r="10"/><path d="M32 8V16M32 48V56M8 32H16M48 32H56M15 15L21 21M43 43L49 49M49 15L43 21M21 43L15 49"/>',
'ball': '<circle cx="32" cy="32" r="19"/><path d="M16 20C28 26 28 38 16 44M48 20C36 26 36 38 48 44"/>',
'door': '<path d="M16 56V10H44V56"/><path d="M10 56H54"/><path d="M44 10L54 14V52L44 56"/><circle cx="38" cy="34" r="1.6"/>',
'feather': '<path d="M16 52C10 30 28 10 52 10C54 34 36 54 16 52Z"/><path d="M12 56L40 26"/><path d="M26 44L22 36M34 36L30 28M42 28L40 20"/>',
}
ORDER=['paw','bone','leaf','heart','cloud','star','bowl','moon','sun','ball','door','feather','tag','leash']
SPECIAL={1:'door',2:'paw',5:'tag',7:'leash',8:'door',9:'leaf',12:'sun',44:'bone',54:'heart',64:'leash',66:'bowl',68:'paw',72:'feather',80:'heart',47:'ball',67:'sun',71:'heart'}
def icon_for(n):
    if n in SPECIAL: return SPECIAL[n]
    i=(n*5)%len(ORDER)
    return ORDER[i]
def write_all(d):
    for k,v in ICONS.items(): open(f'{d}/{k}.svg','w').write(svg(v))
