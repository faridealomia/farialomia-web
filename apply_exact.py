def process_file(path):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Replace big dark top header in #sec-acerca
    target_header = '''                <!-- ENCABEZADO ELEGANTE DE SECCIÓN -->
                <div class="text-center space-y-3 bg-[#2B0A45] text-white p-8 md:p-10 rounded-3xl shadow-xl relative overflow-hidden">
                    <div class="absolute -top-12 -right-12 w-48 h-48 bg-[#FFB800]/10 rounded-full blur-2xl"></div>
                    <span class="inline-block bg-[#FFB800] text-[#17121C] text-xs font-black px-4 py-1 rounded-full uppercase tracking-widest" data-es="CONÓCEME • FARI ALOMIA" data-en="ABOUT ME • FARI ALOMIA" data-nl="OVER MIJ • FARI ALOMIA">
                        CONÓCEME • FARI ALOMIA
                    </span>
                    <h2 class="text-3xl sm:text-5xl font-serif font-black" data-es="Cantautora • Administradora • Fotógrafa" data-en="Singer-Songwriter • Business Admin • Photographer" data-nl="Singer-Songwriter • Bedrijfskundige • Fotograaf">
                        Cantautora • Administradora • Fotógrafa
                    </h2>
                    <p class="text-xl sm:text-2xl font-script text-[#FFB800]" data-es="&quot;Uniendo el arte, la administración y la fe para crecer con propósito.&quot;" data-en="&quot;Uniting art, management, and faith to grow with purpose.&quot;" data-nl="&quot;Kunst, management en geloof verenigen om doelgericht te groeien.&quot;">
                        "Uniendo el arte, la administración y la fe para crecer con propósito."
                    </p>
                </div>'''

    replacement_header = '''                <!-- ENCABEZADO LIMPIO DE SECCIÓN -->
                <div class="text-center space-y-2 pb-2">
                    <span class="inline-block bg-[#FFB800] text-[#17121C] text-xs font-black px-4 py-1 rounded-full uppercase tracking-widest" data-es="CONÓCEME • FARI ALOMIA" data-en="ABOUT ME • FARI ALOMIA" data-nl="OVER MIJ • FARI ALOMIA">
                        CONÓCEME • FARI ALOMIA
                    </span>
                    <h2 class="text-3xl sm:text-4xl font-serif font-black text-[#2B0A45]" data-es="Acerca de Mí" data-en="About Me" data-nl="Over Mij">
                        Acerca de Mí
                    </h2>
                </div>'''

    if target_header in content:
        content = content.replace(target_header, replacement_header)
        print(f"Header replaced in {path}")
    else:
        print(f"Header target not found in {path}")

    # 2. Add section color wrappers to #sec-inicio
    # Wrap Teaser
    old_teaser = '''            <!-- TARJETA CÁLIDA TEASER CONÓCEME EN EL INICIO -->
            <div class="py-6 px-4 max-w-7xl mx-auto">'''
    new_teaser = '''            <!-- TARJETA CÁLIDA TEASER CONÓCEME EN EL INICIO (BLOQUE LAVANDA) -->
            <div class="bg-[#F3EEF8] border-y border-[#2B0A45]/10 py-8 px-4 w-full">
                <div class="max-w-7xl mx-auto">'''
    
    old_teaser_close = '''                    <button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span>Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>
                </div>
            </div>

            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER -->'''
    new_teaser_close = '''                    <button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span>Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>
                </div>
            </div>
            </div>

            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER (BLOQUE MARFIL / BLANCO) -->'''

    # Wrap Música
    old_musica = '''            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER -->
            <div class="pt-1 pb-4 md:pt-2 md:pb-5 px-4 max-w-7xl mx-auto space-y-3">'''
    new_musica = '''            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER (BLOQUE MARFIL / BLANCO) -->
            <div class="bg-white py-8 border-b border-[#2B0A45]/10 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-3">'''

    old_musica_close = '''                </div>
            </div>

            <!-- CANAL APLICA BIEN -->'''
    new_musica_close = '''                </div>
            </div>
            </div>

            <!-- CANAL APLICA BIEN (BLOQUE OSCURO MORADO PROFUNDO) -->'''

    # Wrap Aplica Bien
    old_aplica = '''            <!-- CANAL APLICA BIEN -->
            <div class="py-4 px-4 max-w-7xl mx-auto space-y-3">'''
    new_aplica = '''            <!-- CANAL APLICA BIEN (BLOQUE OSCURO MORADO PROFUNDO) -->
            <div class="bg-[#2B0A45] text-white py-12 border-y border-[#FFB800]/30 px-4 w-full shadow-inner">
                <div class="max-w-7xl mx-auto space-y-5">'''

    old_aplica_close = '''                </div>
            </div>

            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO -->'''
    new_aplica_close = '''                </div>
            </div>
            </div>

            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO (BLOQUE ARENA CÁLIDA) -->'''

    # Wrap Fotografía
    old_foto = '''            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO -->
            <div class="py-4 px-4 max-w-7xl mx-auto space-y-3">'''
    new_foto = '''            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO (BLOQUE ARENA CÁLIDA) -->
            <div class="bg-[#F7F3ED] py-12 border-b border-[#2B0A45]/10 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-4">'''

    old_foto_close = '''                </div>
            </div>

            <!-- RESUMEN DE SERVICIOS -->'''
    new_foto_close = '''                </div>
            </div>
            </div>

            <!-- RESUMEN DE SERVICIOS (BLOQUE SERVICIOS Y RECURSOS) -->'''

    # Wrap Servicios
    old_servicios = '''            <!-- RESUMEN DE SERVICIOS -->
            <div class="pt-4 pb-12 px-4 max-w-7xl mx-auto space-y-8">'''
    new_servicios = '''            <!-- RESUMEN DE SERVICIOS (BLOQUE SERVICIOS Y RECURSOS) -->
            <div class="bg-[#FAF8F5] py-12 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-8">'''

    content = content.replace(old_teaser, new_teaser)
    content = content.replace(old_teaser_close, new_teaser_close)
    content = content.replace(old_musica, new_musica)
    content = content.replace(old_musica_close, new_musica_close)
    content = content.replace(old_aplica, new_aplica)
    content = content.replace(old_aplica_close, new_aplica_close)
    content = content.replace(old_foto, new_foto)
    content = content.replace(old_foto_close, new_foto_close)
    content = content.replace(old_servicios, new_servicios)

    # Adjust Aplica Bien contrast buttons / badges
    old_aplica_badge = '''<span class="inline-flex items-center gap-2 bg-[#E8E2EE] text-[#2B0A45] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-sm border border-[#2B0A45]/10">
                            <i class="fa-solid fa-seedling text-xs text-[#FFB800]"></i>
                            <span data-es="Aplica Bien - Vida en orden" data-en="Aplica Bien - Life in Order" data-nl="Aplica Bien - Leven in Orde">Aplica Bien - Vida en orden</span>
                        </span>'''
    new_aplica_badge = '''<span class="inline-flex items-center gap-2 bg-[#FFB800] text-[#17121C] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-md">
                            <i class="fa-solid fa-seedling text-xs text-[#2B0A45]"></i>
                            <span data-es="Aplica Bien - Vida en orden" data-en="Aplica Bien - Life in Order" data-nl="Aplica Bien - Leven in Orde">Aplica Bien - Vida en orden</span>
                        </span>'''
    content = content.replace(old_aplica_badge, new_aplica_badge)

    old_aplica_link = '''<button onclick="showSection('mentoria')" class="text-xs font-bold text-[#2B0A45] hover:underline hidden md:inline-block" data-es="Ver Mentorías →" data-en="Go to Mentorship →" data-nl="Naar Mentorschap →">Ver Mentorías →</button>'''
    new_aplica_link = '''<button onclick="showSection('mentoria')" class="text-xs font-bold text-[#FFB800] hover:underline hidden md:inline-block" data-es="Ver Mentorías →" data-en="Go to Mentorship →" data-nl="Naar Mentorschap →">Ver Mentorías →</button>'''
    content = content.replace(old_aplica_link, new_aplica_link)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

for filepath in ['/Users/fari/.gemini/antigravity/scratch/website_dist/index.html', '/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html']:
    process_file(filepath)
