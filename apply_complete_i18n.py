import re

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Update switchLanguage function
    old_func_pattern = r'function switchLanguage\(lang\)\s*\{[\s\S]*?\n\s*\}'
    new_func = """function switchLanguage(lang) {
            if (lang !== 'en' && lang !== 'es' && lang !== 'nl') lang = 'es';
            try {
                localStorage.setItem('preferredLang', lang);
            } catch (e) {}

            const elements = document.querySelectorAll('[data-es]');
            elements.forEach(el => {
                const text = el.getAttribute('data-' + lang) || el.getAttribute('data-es');
                if (text !== null && text !== undefined) {
                    if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
                        el.placeholder = text;
                    } else if (text.includes('<') || text.includes('&') || text.includes('♡') || text.includes('💬') || text.includes('📷') || text.includes('🎵') || text.includes('📥')) {
                        el.innerHTML = text;
                    } else {
                        el.textContent = text;
                    }
                }
            });

            ['es', 'en', 'nl'].forEach(l => {
                const btn = document.getElementById('btn-' + l);
                if (btn) {
                    if (l === lang) {
                        btn.className = "px-2.5 py-0.5 rounded-full font-extrabold bg-[#2B0A45] text-white flex items-center gap-1 transition shadow-sm cursor-pointer";
                    } else {
                        btn.className = "px-2.5 py-0.5 rounded-full font-extrabold text-[#17121C] hover:text-[#2B0A45] flex items-center gap-1 transition cursor-pointer";
                    }
                }
            });
        }"""

    html = re.sub(r'function switchLanguage\(lang\)\s*\{[\s\S]*?\}\s*\}', new_func, html)

    # 2. Add attributes for Badges in #sec-acerca
    replacements = [
        # Badge 1
        ('<h4 class="text-sm font-bold text-[#2B0A45]">Administración &amp; Gestión</h4>',
         '<h4 class="text-sm font-bold text-[#2B0A45]" data-es="Administración &amp; Gestión" data-en="Administration &amp; Management" data-nl="Administratie &amp; Management">Administración &amp; Gestión</h4>'),
        ('<h4 class="text-sm font-bold text-[#2B0A45]">Administración & Gestión</h4>',
         '<h4 class="text-sm font-bold text-[#2B0A45]" data-es="Administración &amp; Gestión" data-en="Administration &amp; Management" data-nl="Administratie &amp; Management">Administración &amp; Gestión</h4>'),
        ('<p class="text-xs text-[#17121C]/80 leading-relaxed">Administradora de Empresas y Tecnóloga en Gestión Administrativa.</p>',
         '<p class="text-xs text-[#17121C]/80 leading-relaxed" data-es="Administradora de Empresas y Tecnóloga en Gestión Administrativa." data-en="Business Administrator and Specialist in Administrative Management." data-nl="Bedrijfskundige en Specialist in Administratief Management.">Administradora de Empresas y Tecnóloga en Gestión Administrativa.</p>'),

        # Badge 2
        ('<h4 class="text-sm font-bold text-[#2B0A45]">+5 Años en Fotografía</h4>',
         '<h4 class="text-sm font-bold text-[#2B0A45]" data-es="+5 Años en Fotografía" data-en="+5 Years in Photography" data-nl="+5 Jaar in Fotografie">+5 Años en Fotografía</h4>'),
        ('<p class="text-xs text-[#17121C]/80 leading-relaxed">Ganadora de premio fotográfico y destacada en medios y revistas en Colombia.</p>',
         '<p class="text-xs text-[#17121C]/80 leading-relaxed" data-es="Ganadora de premio fotográfico y destacada en medios y revistas en Colombia." data-en="Photography award winner featured in Colombian media and magazines." data-nl="Fotografiewinnaar uitgelicht in Colombiaanse media en tijdschriften.">Ganadora de premio fotográfico y destacada en medios y revistas en Colombia.</p>'),

        # Badge 3
        ('<h4 class="text-sm font-bold text-[#2B0A45]">Música &amp; Composición</h4>',
         '<h4 class="text-sm font-bold text-[#2B0A45]" data-es="Música &amp; Composición" data-en="Music &amp; Composition" data-nl="Muziek &amp; Compositie">Música &amp; Composición</h4>'),
        ('<h4 class="text-sm font-bold text-[#2B0A45]">Música & Composición</h4>',
         '<h4 class="text-sm font-bold text-[#2B0A45]" data-es="Música &amp; Composición" data-en="Music &amp; Composition" data-nl="Muziek &amp; Compositie">Música &amp; Composición</h4>'),
        ('<p class="text-xs text-[#17121C]/80 leading-relaxed">Cantautora con composiciones inspiradas en la fe, historias reales y propósito.</p>',
         '<p class="text-xs text-[#17121C]/80 leading-relaxed" data-es="Cantautora con composiciones inspiradas en la fe, historias reales y propósito." data-en="Singer-songwriter with compositions inspired by faith, real stories, and purpose." data-nl="Singer-songwriter met composities geïnspireerd door geloof, echte verhalen en doel.">Cantautora con composiciones inspiradas en la fe, historias reales y propósito.</p>'),

        # Inspirational Quote
        ('<p class="text-base sm:text-lg font-serif italic text-[#2B0A45] font-semibold leading-relaxed">\n                                "Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse."\n                            </p>',
         '<p class="text-base sm:text-lg font-serif italic text-[#2B0A45] font-semibold leading-relaxed" data-es="&quot;Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse.&quot;" data-en="&quot;I believe faith, art, and good management are not separate: when we put Jesus at the center and apply order, wisdom, and consistency, our daily life transforms.&quot;" data-nl="&quot;Ik geloof dat geloof, kunst en goed beheer niet gescheiden zijn: wanneer we Jezus in het middelpunt plaatsen en orde, wijsheid en consistentie toepassen, transformeert ons dagelijks leven.&quot;">\n                                "Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse."\n                            </p>'),

        # Bio Paragraphs
        ('<p>\n                                Soy <strong>Faride</strong>, administradora de empresas y tecnóloga en gestión administrativa, con formación complementaria en gerencia del talento humano, estados financieros, mercadeo, emprendimiento y promoción social de la comunidad. A lo largo de mi camino he unido la formación práctica con el acompañamiento humano, el arte y la vida espiritual.\n                            </p>',
         '<p data-es="Soy <strong>Faride</strong>, administradora de empresas y tecnóloga en gestión administrativa, con formación complementaria en gerencia del talento humano, estados financieros, mercadeo, emprendimiento y promoción social de la comunidad. A lo largo de mi camino he unido la formación práctica con el acompañamiento humano, el arte y la vida espiritual." data-en="I am <strong>Faride</strong>, a business administrator and administrative management technologist, with complementary training in human talent management, financial statements, marketing, entrepreneurship, and community social development. Throughout my journey, I have combined practical training with human support, art, and spiritual life." data-nl="Ik ben <strong>Faride</strong>, bedrijfskundige en technoloog in administratief beheer, met aanvullende training in human talent management, financiële overzichten, marketing, ondernemerschap en sociale ontwikkeling. Gedurende mijn reis heb ik praktische training gecombineerd met menselijke ondersteuning, kunst en spiritueel leven.">\n                                Soy <strong>Faride</strong>, administradora de empresas y tecnóloga en gestión administrativa, con formación complementaria en gerencia del talento humano, estados financieros, mercadeo, emprendimiento y promoción social de la comunidad. A lo largo de mi camino he unido la formación práctica con el acompañamiento humano, el arte y la vida espiritual.\n                            </p>'),

        ('<p>\n                                En la <strong>fotografía</strong> cuento con más de 5 años de experiencia. Tuve el honor de ser galardonada por una fundación fotográfica y de salir en varios medios de comunicación y revistas en mi país. Sin embargo, desde que conocí a Jesús, le di a mi arte un propósito más profundo, humano y familiar: capturar la esencia de la vida, disfrutar los momentos en comunidad y atesorar recuerdos reales con sentido.\n                            </p>',
         '<p data-es="En la <strong>fotografía</strong> cuento con más de 5 años de experiencia. Tuve el honor de ser galardonada por una fundación fotográfica y de salir en varios medios de comunicación y revistas en mi país. Sin embargo, desde que conocí a Jesús, le di a mi arte un propósito más profundo, humano y familiar: capturar la esencia de la vida, disfrutar los momentos en comunidad y atesorar recuerdos reales con sentido." data-en="In <strong>photography</strong>, I have over 5 years of experience. I had the honor of receiving an award from a photography foundation and being featured in various media and magazines in my country. However, since I met Jesus, I gave my art a deeper, more human, and family-centered purpose: capturing the essence of life, enjoying moments in community, and treasuring meaningful real memories." data-nl="In <strong>fotografie</strong> heb ik meer dan 5 jaar ervaring. Ik had de eer om een prijs te ontvangen van een fotografiestichting en uitgelicht te worden in verschillende media. Sinds ik Jezus heb leren kennen, heeft mijn kunst unieke, diepere menselijke en familiaire betekenis gekregen: de essentie van het leven vastleggen, genieten van momenten in gemeenschap en waardevolle herinneringen koesteren.">\n                                En la <strong>fotografía</strong> cuento con más de 5 años de experiencia. Tuve el honor de ser galardonada por una fundación fotográfica y de salir en varios medios de comunicación y revistas en mi país. Sin embargo, desde que conocí a Jesús, le di a mi arte un propósito más profundo, humano y familiar: capturar la esencia de la vida, disfrutar los momentos en comunidad y atesorar recuerdos reales con sentido.\n                            </p>'),

        ('<p>\n                                La <strong>música</strong> siempre ha hecho parte de mi vida. Como cantautora, encuentro en cada canción un espacio cercano para compartir reflexiones, fe y vivencias reales que abrazan el corazón.\n                            </p>',
         '<p data-es="La <strong>música</strong> siempre ha hecho parte de mi vida. Como cantautora, encuentro en cada canción un espacio cercano para compartir reflexiones, fe y vivencias reales que abrazan el corazón." data-en="<strong>Music</strong> has always been part of my life. As a singer-songwriter, I find in every song a close space to share reflections, faith, and real experiences that embrace the heart." data-nl="<strong>Muziek</strong> is altijd onderdeel van mijn leven geweest. Als singer-songwriter vind ik in elk nummer een vertrouwde plek om reflecties, geloof en echte ervaringen te delen.">\n                                La <strong>música</strong> siempre ha hecho parte de mi vida. Como cantautora, encuentro en cada canción un espacio cercano para compartir reflexiones, fe y vivencias reales que abrazan el corazón.\n                            </p>'),

        # Box Header & Bullets
        ('<h3 class="text-lg font-bold text-[#2B0A45] flex items-center gap-2">\n                                <i class="fa-solid fa-heart text-[#FFB800]"></i>\n                                En este espacio compartimos herramientas aplicables para ayudarte a:\n                            </h3>',
         '<h3 class="text-lg font-bold text-[#2B0A45] flex items-center gap-2" data-es="<i class=&quot;fa-solid fa-heart text-[#FFB800]&quot;></i> En este espacio compartimos herramientas aplicables para ayudarte a:" data-en="<i class=&quot;fa-solid fa-heart text-[#FFB800]&quot;></i> In this space, we share practical tools to help you:" data-nl="<i class=&quot;fa-solid fa-heart text-[#FFB800]&quot;></i> In deze ruimte delen we praktische hulpmiddelen om je te helpen:">\n                                <i class="fa-solid fa-heart text-[#FFB800]"></i>\n                                En este espacio compartimos herramientas aplicables para ayudarte a:\n                            </h3>'),

        ('<span>Renovar tus hábitos y cultivar crecimiento personal y espiritual.</span>',
         '<span data-es="Renovar tus hábitos y cultivar crecimiento personal y espiritual." data-en="Renew your habits and cultivate personal and spiritual growth." data-nl="Vernieuw je gewoonten en kweek persoonlijke en spirituele groei.">Renovar tus hábitos y cultivar crecimiento personal y espiritual.</span>'),

        ('<span>Organizar mejor tu tiempo y tus prioridades.</span>',
         '<span data-es="Organizar mejor tu tiempo y tus prioridades." data-en="Organize your time and priorities better." data-nl="Organiseer je tijd en prioriteiten beter.">Organizar mejor tu tiempo y tus prioridades.</span>'),

        ('<span>Fortalecer y ordenar tus finanzas.</span>',
         '<span data-es="Fortalecer y ordenar tus finanzas." data-en="Strengthen and organize your finances." data-nl="Versterk en organiseer je financiën.">Fortalecer y ordenar tus finanzas.</span>'),

        ('<span>Dar forma y hacer crecer tus proyectos o emprendimientos con propósito.</span>',
         '<span data-es="Dar forma y hacer crecer tus proyectos o emprendimientos con propósito." data-en="Shape and grow your projects or business ventures with purpose." data-nl="Geef vorm aan en laat je projecten of ondernemingen groeien met unieke doelen.">Dar forma y hacer crecer tus proyectos o emprendimientos con propósito.</span>'),

        # Final Message & Buttons
        ('<p class="text-base sm:text-lg font-script text-[#FFB800] leading-relaxed">\n                                "Si buscas un lugar cercano, real y práctico para crecer paso a paso de la mano de Dios, este espacio es para ti. 🫂💗"\n                            </p>',
         '<p class="text-base sm:text-lg font-script text-[#FFB800] leading-relaxed" data-es="&quot;Si buscas un lugar cercano, real y práctico para crecer paso a paso de la mano de Dios, este espacio es para ti. 🫂💗&quot;" data-en="&quot;If you are looking for a welcoming, real, and practical place to grow step by step with God, this space is for you. 🫂💗&quot;" data-nl="&quot;Als je op zoek bent naar een warme, echte en praktische plek om stap voor stap te groeien met God, is deze ruimte voor jou. 🫂💗&quot;">\n                                "Si buscas un lugar cercano, real y práctico para crecer paso a paso de la mano de Dios, este espacio es para ti. 🫂💗"\n                            </p>'),

        ('<button onclick="showSection(\'mentoring\')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-5 py-2.5 rounded-full text-xs transition">\n                                💬 Agendar Mentoría\n                            </button>',
         '<button onclick="showSection(\'mentoring\')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="💬 Agendar Mentoría" data-en="💬 Book Mentorship" data-nl="💬 Boek Mentorschap">\n                                💬 Agendar Mentoría\n                            </button>'),

        ('<button onclick="showSection(\'portafolio\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition">\n                                📷 Ver Portafolio Fotográfico\n                            </button>',
         '<button onclick="showSection(\'portafolio\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="📷 Ver Portafolio Fotográfico" data-en="📷 View Photo Portfolio" data-nl="📷 Bekijk Fotoportfolio">\n                                📷 Ver Portafolio Fotográfico\n                            </button>'),

        ('<button onclick="showSection(\'musica\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition">\n                                🎵 Escuchar Música\n                            </button>',
         '<button onclick="showSection(\'musica\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="🎵 Escuchar Música" data-en="🎵 Listen to Music" data-nl="🎵 Beluister Muziek">\n                                🎵 Escuchar Música\n                            </button>'),

        ('<button onclick="showSection(\'recursos\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition">\n                                📥 Recursos Gratis\n                            </button>',
         '<button onclick="showSection(\'recursos\')" class="bg-white/20 hover:bg-white/30 text-white font-extrabold px-5 py-2.5 rounded-full text-xs transition" data-es="📥 Recursos Gratis" data-en="📥 Free Resources" data-nl="📥 Gratis Materialen">\n                                📥 Recursos Gratis\n                            </button>')
    ]

    for target, replacement in replacements:
        if target in html:
            html = html.replace(target, replacement)
        else:
            print(f"Target not found in {filepath}: {target[:40]}...")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Successfully updated {filepath}")

update_file('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
update_file('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
