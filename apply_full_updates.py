import re

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Clean #sec-acerca top header block
    old_acerca_header = r'''                <!-- ENCABEZADO ELEGANTE DE SECCIÓN -->
                <div class="text-center space-y-3 bg-\[\#2B0A45\] text-white p-8 md:p-10 rounded-3xl shadow-xl relative overflow-hidden">
                    <div class="absolute -top-12 -right-12 w-48 h-48 bg-\[\#FFB800\]/10 rounded-full blur-2xl"></div>
                    <span class="inline-block bg-\[\#FFB800\] text-\[\#17121C\] text-xs font-black px-4 py-1 rounded-full uppercase tracking-widest" data-es="CONÓCEME • FARI ALOMIA" data-en="ABOUT ME • FARI ALOMIA" data-nl="OVER MIJ • FARI ALOMIA">
                        CONÓCEME • FARI ALOMIA
                    </span>
                    <h2 class="text-3xl sm:text-5xl font-serif font-black" data-es="Cantautora • Administradora • Fotógrafa" data-en="Singer-Songwriter • Business Admin • Photographer" data-nl="Singer-Songwriter • Bedrijfskundige • Fotograaf">
                        Cantautora • Administradora • Fotógrafa
                    </h2>
                    <p class="text-xl sm:text-2xl font-script text-\[\#FFB800\]" data-es="&quot;Uniendo el arte, la administración y la fe para crecer con propósito.&quot;" data-en="&quot;Uniting art, management, and faith to grow with purpose.&quot;" data-nl="&quot;Kunst, management en geloof verenigen om doelgericht te crecer con propósito.&quot;">
                        "Uniendo el arte, la administración y la fe para crecer con propósito."
                    </p>
                </div>'''

    new_acerca_header = '''                <!-- ENCABEZADO LIMPIO DE SECCIÓN -->
                <div class="text-center space-y-2 pb-2">
                    <span class="inline-block bg-[#FFB800] text-[#17121C] text-xs font-black px-4 py-1 rounded-full uppercase tracking-widest" data-es="CONÓCEME • FARI ALOMIA" data-en="ABOUT ME • FARI ALOMIA" data-nl="OVER MIJ • FARI ALOMIA">
                        CONÓCEME • FARI ALOMIA
                    </span>
                    <h2 class="text-3xl sm:text-4xl font-serif font-black text-[#2B0A45]" data-es="Acerca de Mí" data-en="About Me" data-nl="Over Mij">
                        Acerca de Mí
                    </h2>
                </div>'''

    content = re.sub(r'<!-- ENCABEZADO ELEGANTE DE SECCIÓN -->.*?</div>\s*</div>', '''                <!-- ENCABEZADO LIMPIO DE SECCIÓN -->
                <div class="text-center space-y-2 pb-2">
                    <span class="inline-block bg-[#FFB800] text-[#17121C] text-xs font-black px-4 py-1 rounded-full uppercase tracking-widest" data-es="CONÓCEME • FARI ALOMIA" data-en="ABOUT ME • FARI ALOMIA" data-nl="OVER MIJ • FARI ALOMIA">
                        CONÓCEME • FARI ALOMIA
                    </span>
                    <h2 class="text-3xl sm:text-4xl font-serif font-black text-[#2B0A45]" data-es="Acerca de Mí" data-en="About Me" data-nl="Over Mij">
                        Acerca de Mí
                    </h2>
                </div>''', content, flags=re.DOTALL, count=1)

    # 2. Update #sec-inicio background colors for each section block:
    # Teaser: Soft Lavender bg-[#F3EEF8]
    content = re.sub(
        r'<!-- TARJETA CÁLIDA TEASER CONÓCEME EN EL INICIO -->\s*<div class="py-6 px-4 max-w-7xl mx-auto">',
        '''<!-- TARJETA CÁLIDA TEASER CONÓCEME EN EL INICIO (BLOQUE LAVANDA) -->
            <div class="bg-[#F3EEF8] border-y border-[#2B0A45]/10 py-8 px-4 w-full">
                <div class="max-w-7xl mx-auto">''',
        content,
        count=1
    )
    # Close div for Teaser wrapper
    content = content.replace(
        '''                    <button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span>Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>
                </div>
            </div>

            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER -->''',
        '''                    <button onclick="showSection('acerca')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-3 rounded-full text-xs shadow-lg transition flex-shrink-0 flex items-center gap-2">
                        <span>Conóceme más</span> <i class="fa-solid fa-arrow-right"></i>
                    </button>
                </div>
            </div>
            </div>

            <!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER (BLOQUE BLANCO MARFIL) -->'''
    )

    # Música Carrusel: Clean White bg-white
    content = content.replace(
        '''<!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER -->
            <div class="pt-1 pb-4 md:pt-2 md:pb-5 px-4 max-w-7xl mx-auto space-y-3">''',
        '''<!-- ÚLTIMAS CANCIONES COMPACTO CON CARRUSEL SLIDER (BLOQUE BLANCO MARFIL) -->
            <div class="bg-white py-8 border-b border-[#2B0A45]/10 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-3">'''
    )

    # Close div for Música Carrusel
    content = content.replace(
        '''                </div>
            </div>

            <!-- CANAL APLICA BIEN -->''',
        '''                </div>
            </div>
            </div>

            <!-- CANAL APLICA BIEN (BLOQUE OSCURO IMPACTANTE MORADO PROFUNDO) -->'''
    )

    # Aplica Bien: High impact dark purple bg-[#2B0A45]
    content = content.replace(
        '''<!-- CANAL APLICA BIEN -->
            <div class="py-4 px-4 max-w-7xl mx-auto space-y-3">''',
        '''<!-- CANAL APLICA BIEN (BLOQUE OSCURO IMPACTANTE MORADO PROFUNDO) -->
            <div class="bg-[#2B0A45] text-white py-12 border-y border-[#FFB800]/30 px-4 w-full shadow-inner">
                <div class="max-w-7xl mx-auto space-y-5">'''
    )

    # Adjust text colors inside Aplica Bien for contrast against #2B0A45
    content = content.replace(
        '''<span class="inline-flex items-center gap-2 bg-[#E8E2EE] text-[#2B0A45] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-sm border border-[#2B0A45]/10">
                            <i class="fa-solid fa-seedling text-xs text-[#FFB800]"></i>
                            <span data-es="Aplica Bien - Vida en orden" data-en="Aplica Bien - Life in Order" data-nl="Aplica Bien - Leven in Orde">Aplica Bien - Vida en orden</span>
                        </span>''',
        '''<span class="inline-flex items-center gap-2 bg-[#FFB800] text-[#17121C] font-black text-xs sm:text-sm px-4 py-1.5 rounded-2xl shadow-md">
                            <i class="fa-solid fa-seedling text-xs text-[#2B0A45]"></i>
                            <span data-es="Aplica Bien - Vida en orden" data-en="Aplica Bien - Life in Order" data-nl="Aplica Bien - Leven in Orde">Aplica Bien - Vida en orden</span>
                        </span>'''
    )

    content = content.replace(
        '''<button onclick="showSection('mentoria')" class="text-xs font-bold text-[#2B0A45] hover:underline hidden md:inline-block" data-es="Ver Mentorías →" data-en="Go to Mentorship →" data-nl="Naar Mentorschap →">Ver Mentorías →</button>''',
        '''<button onclick="showSection('mentoria')" class="text-xs font-bold text-[#FFB800] hover:underline hidden md:inline-block" data-es="Ver Mentorías →" data-en="Go to Mentorship →" data-nl="Naar Mentorschap →">Ver Mentorías →</button>'''
    )

    # Close div for Aplica Bien
    content = content.replace(
        '''                </div>
            </div>

            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO -->''',
        '''                </div>
            </div>
            </div>

            <!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO (BLOQUE ARENA CÁLIDA) -->'''
    )

    # Fotografía: Warm Sand bg-[#F7F3ED]
    content = content.replace(
        '''<!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO -->
            <div class="py-4 px-4 max-w-7xl mx-auto space-y-3">''',
        '''<!-- PORTAFOLIO FOTOGRÁFICO EN EL INICIO (BLOQUE ARENA CÁLIDA) -->
            <div class="bg-[#F7F3ED] py-12 border-b border-[#2B0A45]/10 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-4">'''
    )

    # Close div for Fotografía
    content = content.replace(
        '''                </div>
            </div>

            <!-- RESUMEN DE SERVICIOS -->''',
        '''                </div>
            </div>
            </div>

            <!-- RESUMEN DE SERVICIOS (BLOQUE MARFIL Y RECURSOS) -->'''
    )

    # Servicios + Recursos + PayPal: Soft Cream bg-[#FAF8F5]
    content = content.replace(
        '''<!-- RESUMEN DE SERVICIOS -->
            <div class="pt-4 pb-12 px-4 max-w-7xl mx-auto space-y-8">''',
        '''<!-- RESUMEN DE SERVICIOS (BLOQUE MARFIL Y RECURSOS) -->
            <div class="bg-[#FAF8F5] py-12 px-4 w-full">
                <div class="max-w-7xl mx-auto space-y-8">'''
    )

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

update_file('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
update_file('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
print("Applied section colors and cleaned header successfully!")
