S='fill="none" stroke="#3a3a3a" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
DOGS={
'sitdog':'''<path d="M84 18C92 18 98 24 99 31L108 33C111 34 111 38 108 39L98 40C96 44 92 47 88 49C90 60 92 70 91 80L91 93L101 93C103 93 103 98 100 98L78 98C62 98 40 98 36 84C32 70 40 52 58 44C66 40 72 30 76 22C78 19 81 18 84 18Z"/>
<path d="M80 22C72 24 70 36 76 42C80 38 82 30 80 22Z"/><circle cx="91" cy="28" r="1.4" fill="#3a3a3a"/><circle cx="108" cy="35" r="1.6" fill="#3a3a3a"/>
<path d="M36 88C24 90 18 80 22 70"/><path d="M45 92C44 74 56 66 66 76"/><path d="M62 52C70 56 74 66 74 80"/>''',
'headdog':'''<path d="M42 38C42 22 54 14 60 14C66 14 78 22 78 38C78 52 70 66 60 66C50 66 42 52 42 38Z"/>
<path d="M44 26C30 24 24 40 28 56C36 54 44 46 44 36"/><path d="M76 26C90 24 96 40 92 56C84 54 76 46 76 36"/>
<circle cx="52" cy="36" r="1.8" fill="#3a3a3a"/><circle cx="68" cy="36" r="1.8" fill="#3a3a3a"/>
<path d="M54 46C54 42 66 42 66 46C66 50 60 52 60 52C60 52 54 50 54 46Z" fill="#3a3a3a"/><path d="M60 52V56M60 56C56 60 52 58 52 56M60 56C64 60 68 58 68 56"/>
<path d="M56 62C56 70 64 70 64 62"/><path d="M56 62C56 68 64 68 64 62" fill="none"/>''',
'liedog':'''<path d="M20 70C20 58 28 54 38 54L82 54C96 54 104 60 104 70L104 76L20 76Z"/>
<path d="M82 54C82 42 88 36 96 36C104 36 108 42 108 48L108 54"/><path d="M96 36C90 34 86 40 88 48C92 46 96 42 96 36Z"/>
<circle cx="103" cy="44" r="1.3" fill="#3a3a3a"/><circle cx="109" cy="49" r="1.6" fill="#3a3a3a"/>
<path d="M20 70C10 70 8 60 14 54"/><path d="M40 76V80H56V76"/><path d="M84 76V80H100V76"/>''',
}
def svg(k): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 100" width="120" height="100"><g {S}>{DOGS[k]}</g></svg>'
def write_all(d):
    for k in DOGS: open(f'{d}/{k}.svg','w').write(svg(k))
