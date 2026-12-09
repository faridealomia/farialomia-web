import re

def fix_hero_and_teaser(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Hero Quote
    old_hero_quote = r'<p class="text-xl sm:text-2xl font-script text-\[#FFB800\] tracking-wide">\s*"Uniendo el arte, la administración y la fe para crecer con propósito\."\s*</p>'
    new_hero_quote = '<p class="text-lg sm:text-xl md:text-2xl font-serif italic text-[#FFE885] max-w-2xl mx-auto leading-relaxed font-semibold drop-shadow-sm" data-es="&quot;Uniendo el arte, la administración y la fe para crecer con propósito.&quot;" data-en="&quot;Uniting art, management, and faith to grow with purpose.&quot;" data-nl="&quot;Kunst, beheer en geloof verenigen om te gegroeien met een doel.&quot;">"Uniendo el arte, la administración y la fe para crecer con propósito."</p>'

    if re.search(old_hero_quote, html):
        html = re.sub(old_hero_quote, new_hero_quote, html)

    # 2. Teaser Badge
    old_teaser_badge = r'<span class="inline-block bg-\[#FFB800\] text-\[#17121C\] text-\[10px\] sm:text-xs font-black px-3 py-1 rounded-full uppercase tracking-widest">\s*✨ BIENVENIDO A MI ESPACIO\s*</span>'
    new_teaser_badge = '<span class="inline-block bg-[#FFB800] text-[#17121C] text-[10px] sm:text-xs font-black px-3 py-1 rounded-full uppercase tracking-widest" data-es="✨ BIENVENIDO A MI ESPACIO" data-en="✨ WELCOME TO MY SPACE" data-nl="✨ WELKOM IN MIJN RUIMTE">✨ BIENVENIDO A MI ESPACIO</span>'

    if re.search(old_teaser_badge, html):
        html = re.sub(old_teaser_badge, new_teaser_badge, html)

    # 3. Teaser Title
    old_teaser_title = r'<h3 class="text-2xl sm:text-3xl font-serif font-bold text-white">\s*Uniendo fe, orden y propósito\s*3<\/h3>|<h3 class="text-2xl sm:text-3xl font-serif font-bold text-white">\s*Uniendo fe, orden y propósito\s*<\/h3>'
    new_teaser_title = '<h3 class="text-2xl sm:text-3xl font-serif font-bold text-white" data-es="Uniendo fe, orden y propósito" data-en="Uniting faith, order, and purpose" data-nl="Geloof, orde en doel verenigen">Uniendo fe, orden y propósito</h3>'

    if re.search(old_teaser_title, html):
        html = re.sub(old_teaser_title, new_teaser_title, html)

    # 4. Teaser Subtitle
    old_teaser_sub = r'<p class="text-xs sm:text-sm text-\[#F7F3ED\]/90 max-w-2xl leading-relaxed">\s*"Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría\."\s*</p>'
    new_teaser_sub = '<p class="text-xs sm:text-sm text-[#F7F3ED]/90 max-w-2xl leading-relaxed" data-es="&quot;Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría.&quot;" data-en="&quot;Accompanying you to renew your habits, structure your projects, and treasure real moments through music, photography, and mentoring.&quot;" data-nl="&quot;Samen met jou je gewoonten vernieuwen, je projecten structureren en echte momenten koesteren via muziek, fotografie en mentorschap.&quot;">"Acompañándote a renovar tus hábitos, estructurar tus proyectos y atesorar momentos reales a través de la música, la fotografía y la mentoría."</p>'

    if re.search(old_teaser_sub, html):
        html = re.sub(old_teaser_sub, new_teaser_sub, html)

    # 5. Teaser Button
    old_teaser_btn = r'<button onclick="showSection\(\'acerca\'\)" class="bg-\[#FFB800\] hover:bg-white text-\[#17121C\] font-extrabold px-6 py-2\.5 rounded-full text-xs transition shadow-md shrink-0 flex items-center gap-2">\s*Conóceme más →\s*</button>'
    new_teaser_btn = '<button onclick="showSection(\'acerca\')" class="bg-[#FFB800] hover:bg-white text-[#17121C] font-extrabold px-6 py-2.5 rounded-full text-xs transition shadow-md shrink-0 flex items-center gap-2" data-es="Conóceme más →" data-en="Learn more about me →" data-nl="Lees meer over mij →">Conóceme más →</button>'

    if re.search(old_teaser_btn, html):
        html = re.sub(old_teaser_btn, new_teaser_btn, html)

    # 6. About me bottom script quote readability
    old_about_quote = r'class="text-base sm:text-lg font-script text-\[#FFB800\] leading-relaxed"'
    new_about_quote = 'class="text-base sm:text-lg font-serif italic text-[#FFE885] leading-relaxed font-semibold"'
    html = html.replace('class="text-base sm:text-lg font-script text-[#FFB800] leading-relaxed"', new_about_quote)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Updated hero and teaser in {filepath}")

fix_hero_and_teaser('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
fix_hero_and_teaser('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
