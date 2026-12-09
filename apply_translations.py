import re

def process_translations(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update switchLanguage function to support HTML string replacing if tags present
    old_switch_fn = '''            elements.forEach(el => {
                const text = el.getAttribute('data-' + lang) || el.getAttribute('data-es');
                if (text) {
                    if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
                        el.placeholder = text;
                    } else {
                        el.textContent = text;
                    }
                }
            });'''

    new_switch_fn = '''            elements.forEach(el => {
                const text = el.getAttribute('data-' + lang) || el.getAttribute('data-es');
                if (text) {
                    if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
                        el.placeholder = text;
                    } else if (text.includes('<') || text.includes('&quot;') || text.includes('♡')) {
                        el.innerHTML = text;
                    } else {
                        el.textContent = text;
                    }
                }
            });'''

    if old_switch_fn in content:
        content = content.replace(old_switch_fn, new_switch_fn)

    # 2. Add translation attributes to Teaser Card
    content = content.replace(
        '''<span class="inline-block bg-[#FFB800] text-[#17121C] text-[10px] sm:text-xs font-black px-3 py-1 rounded-full uppercase tracking-widest">
                                ✨ BIENVENIDO A MI ESPACIO
                            </span>''',
        '''<span class="inline-block bg-[#FFB800] text-[#17121C] text-[10px] sm:text-xs font-black px-3 py-1 rounded-full uppercase tracking-widest" data-es="✨ BIENVENIDO A MI ESPACIO" data-en="✨ WELCOME TO MY SPACE" data-nl="✨ WELKOM IN MIJN RUIMTE">
                                ✨ BIENVENIDO A MI ESPACIO
                            </span>'''
    )

    content = content.replace(
        '''<h3 class="text-2xl sm:text-3xl font-serif font-bold text-white">
                                Uniendo fe, orden y propósito
                            </h3>''',
        '''<h3 class="text-2xl sm:text-3xl font-serif font-bold text-white" data-es="Uniendo fe, orden y propósito" data-en="Uniting faith, order, and purpose" data-nl="Verenigen van geloof, orde en doel">
                                Uniendo fe, orden y propósito
                            </h3>'''
    )

    content = content.replace(
        '''<p class="text-xs sm:text-sm text-[#F7F3ED]/90 max-w-2xl leading-relaxed">
                                "Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría."
                            </p>''',
        '''<p class="text-xs sm:text-sm text-[#F7F3ED]/90 max-w-2xl leading-relaxed" data-es="&quot;Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría.&quot;" data-en="&quot;Accompanying you to renew your habits, structure your projects, and cherish real moments through music, photography, and mentoring.&quot;" data-nl="&quot;Je begeleiden bij het vernieuwen van je gewoonten, het structureren van je projecten en het koesteren van echte momenten.&quot;">
                                "Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría."
                            </p>'''
    )

    content = content.replace(
        '''<button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span>Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>''',
        '''<button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span data-es="Conóceme más" data-en="Learn more about me" data-nl="Lees meer over mij">Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>'''
    )

    # 3. Add translation attributes to Fotografía section header in Home
    content = content.replace(
        '''<span class="inline-flex items-center gap-2 bg-[#E8E2EE] text-[#2B0A45] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-sm border border-[#2B0A45]/10">
                            <i class="fa-solid fa-camera text-xs text-[#FFB800]"></i>
                            <span>Fotografía, Video & Marcas</span>
                        </span>''',
        '''<span class="inline-flex items-center gap-2 bg-[#E8E2EE] text-[#2B0A45] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-sm border border-[#2B0A45]/10">
                            <i class="fa-solid fa-camera text-xs text-[#FFB800]"></i>
                            <span data-es="Fotografía, Video & Marcas" data-en="Photography, Video & Brands" data-nl="Fotografie, Video & Merken">Fotografía, Video & Marcas</span>
                        </span>'''
    )

    content = content.replace(
        '''<button onclick="showSection('portafolio')" class="bg-[#2B0A45] hover:bg-[#3A1A55] text-white font-extrabold px-5 py-2 rounded-full text-xs shadow-md transition flex items-center gap-1.5">
                            <span>Ver Álbumes</span> <i class="fa-solid fa-arrow-right text-[10px]"></i>
                        </button>''',
        '''<button onclick="showSection('portafolio')" class="bg-[#2B0A45] hover:bg-[#3A1A55] text-white font-extrabold px-5 py-2 rounded-full text-xs shadow-md transition flex items-center gap-1.5">
                            <span data-es="Ver Álbumes" data-en="View Albums" data-nl="Bekijk Albums">Ver Álbumes</span> <i class="fa-solid fa-arrow-right text-[10px]"></i>
                        </button>'''
    )

    # 4. Add translations to About Me quote and bio paragraphs
    content = content.replace(
        '''"Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse."''',
        '''<span data-es="&quot;Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse.&quot;" data-en="&quot;I believe that faith, art, and good management are not separated: when we put Jesus at the center and apply order, wisdom, and perseverance, our daily life begins to transform.&quot;" data-nl="&quot;Ik geloof dat geloof, kunst en goed beheer niet gescheiden zijn: wanneer we Jezus in het middelpunt plaatsen en orde, wijsheid en volharding toepassen, begint ons dagelijks leven te veranderen.&quot;">"Creo que la fe, el arte y la buena administración no están separados: cuando ponemos a Jesús en el centro y aplicamos orden, sabiduría y constancia, nuestra vida diaria empieza a transformarse."</span>'''
    )

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

process_translations('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
process_translations('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
print("Translations added successfully!")
