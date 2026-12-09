import re

def update_sec_acerca(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # Replace bottom buttons in #sec-acerca
    button_replacements = [
        (
            r'<button\s+onclick="showSection\(\'mentoring\'\)"\s+class="bg-\[#FFB800\][^"]*">\s*💬\s*Agendar Mentoría\s*</button>',
            '<button onclick="showSection(\'mentoring\')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="💬 Agendar Mentoría" data-en="💬 Book Mentorship" data-nl="💬 Boek Mentorschap">💬 Agendar Mentoría</button>'
        ),
        (
            r'<button\s+onclick="showSection\(\'portafolio\'\)"\s+class="bg-white/20[^"]*">\s*📷\s*Ver Portafolio Fotográfico\s*</button>',
            '<button onclick="showSection(\'portafolio\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="📷 Ver Portafolio Fotográfico" data-en="📷 View Photo Portfolio" data-nl="📷 Bekijk Fotoportfolio">📷 Ver Portafolio Fotográfico</button>'
        ),
        (
            r'<button\s+onclick="showSection\(\'musica\'\)"\s+class="bg-white/20[^"]*">\s*🎵\s*Escuchar Música\s*</button>',
            '<button onclick="showSection(\'musica\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="🎵 Escuchar Música" data-en="🎵 Listen to Music" data-nl="🎵 Beluister Muziek">🎵 Escuchar Música</button>'
        ),
        (
            r'<button\s+onclick="showSection\(\'recursos\'\)"\s+class="bg-white/20[^"]*">\s*📥\s*Recursos Gratis\s*</button>',
            '<button onclick="showSection(\'recursos\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="📥 Recursos Gratis" data-en="📥 Free Resources" data-nl="📥 Gratis Materialen">📥 Recursos Gratis</button>'
        )
    ]

    for pattern, replacement in button_replacements:
        html = re.sub(pattern, replacement, html)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated buttons in {filepath}")

update_sec_acerca('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
update_sec_acerca('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
