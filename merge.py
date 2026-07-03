import re

# Read code.html
with open('code.html', 'r') as f:
    code_content = f.read()

# Extract head contents
head_match = re.search(r'<head>(.*?)</head>', code_content, re.DOTALL)
head_content = head_match.group(1) if head_match else ''
head_content = head_content.replace('<meta charset="utf-8"/>', '')
head_content = head_content.replace('<meta content="width=device-width, initial-scale=1.0" name="viewport"/>', '')
head_content = head_content.replace('<title>Heineken 0.0 - Pure Malt Lager. 0.0% Alcohol.</title>', '')

# Extract body classes
body_match = re.search(r'<body class="(.*?)">', code_content)
body_classes = body_match.group(1) if body_match else ''

# Extract main and footer
main_footer_match = re.search(r'(<main>.*</footer>)', code_content, re.DOTALL)
main_footer = main_footer_match.group(1) if main_footer_match else ''

# Create new index.html
new_index = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Heineken 0.0 - Interactive Experience</title>
    {{head_content}}
    <link rel="stylesheet" href="style.css">
</head>
<body class="{{body_classes}}">

    <!-- Scroll Animation Section -->
    <div id="scroll-animation-section">
        <div class="sticky-canvas-container">
            <canvas id="scroll-canvas"></canvas>
        </div>
    </div>

    <!-- Imported Content below (Navbar excluded) -->
    {{main_footer}}

    <script type="module" src="main.js"></script>
</body>
</html>"""

new_index = new_index.replace('{head_content}', head_content)
new_index = new_index.replace('{body_classes}', body_classes)
new_index = new_index.replace('{main_footer}', main_footer)

with open('index.html', 'w') as f:
    f.write(new_index)

# Update main.js
with open('main.js', 'r') as f:
    main_js = f.read()

new_scroll = """// Sync scroll to frame relative to animation section
function handleScroll() {
    const section = document.getElementById('scroll-animation-section');
    if (!section) return;
    
    const sectionTop = section.offsetTop;
    const sectionHeight = section.offsetHeight;
    const scrollableDistance = sectionHeight - window.innerHeight;
    
    let scrollFraction = 0;
    if (window.scrollY >= sectionTop) {
        scrollFraction = (window.scrollY - sectionTop) / scrollableDistance;
    }
    
    scrollFraction = Math.max(0, Math.min(1, scrollFraction));
    targetFrame = scrollFraction * (frameCount - 1);
}"""

main_js = re.sub(r'// Sync scroll to frame.*?targetFrame = scrollFraction \* \(frameCount - 1\);\n}', new_scroll, main_js, flags=re.DOTALL)

with open('main.js', 'w') as f:
    f.write(main_js)

