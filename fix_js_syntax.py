import re

def fix_js_syntax(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # Define clean switchLanguage block
    clean_switch_lang = """        // CAMBIO DE IDIOMA (ES/EN/NL)
        function switchLanguage(lang) {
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

    # Regex pattern to match from 'function switchLanguage(lang) {' up to right before '// NAVEGACIÓN ENTRE SECCIONES'
    pattern = r'// CAMBIO DE IDIOMA \(ES/EN\)[\s\S]*?(?=// NAVEGACIÓN ENTRE SECCIONES)'
    if re.search(pattern, html):
        html = re.sub(pattern, clean_switch_lang + '\n\n        ', html)
    else:
        pattern2 = r'function switchLanguage\(lang\)[\s\S]*?(?=// NAVEGACIÓN ENTRE SECCIONES)'
        html = re.sub(pattern2, clean_switch_lang + '\n\n        ', html)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print(f"Fixed JS syntax in {filepath}")

fix_js_syntax('/Users/fari/.gemini/antigravity/scratch/website_dist/index.html')
fix_js_syntax('/Users/fari/.gemini/antigravity/scratch/website_dist/preview.html')
