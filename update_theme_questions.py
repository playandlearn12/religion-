import re

file_path = r"d:\freelancing\aisha game\نسخة جديدة\index.html"
with open(file_path, "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update css theme colors
css_replacements = {
    "--bg: #0d1b2a;": "--bg: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);",
    "--card: #1a2e45;": "--card: rgba(255, 255, 255, 0.85);",
    "background: var(--bg);": "background: var(--bg);",
    "color: white;": "color: #333;",
    "rgba(255, 255, 255, .05)": "white",
    "background: linear-gradient(135deg, #1a2e45, #243b55);": "background: rgba(255, 255, 255, 0.95); backdrop-filter: blur(10px); color: #2d3436;",
    "border: 2px solid rgba(255, 255, 255, .1);": "border: 2px solid rgba(0, 0, 0, 0.05);",
    "border: 3px solid rgba(255, 255, 255, .1);": "border: 3px solid rgba(0, 0, 0, 0.1);",
    "border: 3px solid rgba(255, 255, 255, .15);": "border: 3px solid rgba(0, 0, 0, 0.1);",
    "background: rgba(255, 255, 255, .1);": "background: rgba(0, 0, 0, 0.05);",
    "color: #adb5bd;": "color: #666;",
}

for k, v in css_replacements.items():
    text = text.replace(k, v)

# Fix back colors for particular buttons that got affected
text = text.replace("color: #333;\n      padding: 11px 22px;", "color: #fff;\n      padding: 11px 22px;")

# 2. Update title & cards
cards_pattern = re.compile(r'<h1 class="game-title">.*?<button class="all-btn".*?</button>', re.DOTALL)
new_cards = """<h1 class="game-title">أبطال الإيمان ✨</h1>
    <p class="game-subtitle">أسئلة إسلامية ممتعة 🎓</p>
    <div class="mode-cards">
      <div class="mode-card" style="--mc:#FF6B6B; background: rgba(255,255,255,0.95);" onclick="startGame('islamic')">
        <span class="icon"><span style="font-size: 3.5rem;">🕌</span></span>
        <div class="mode-title">أسئلة إسلامية</div>
        <div class="mode-desc">اختبر معلوماتك الدينية عن نبينا وديننا</div>
        <span class="q-count">5 أسئلة</span>
      </div>
    </div>"""
text = cards_pattern.sub(new_cards, text)

# 3. Update questions array
qs_pattern = re.compile(r'// ========== السؤال 1: الضمائر وأسماء الإشارة \(25 سؤال\) ==========.*// ========== السؤال 3: حروف الجر \(10 أسئلة\) ==========\n.*?\];', re.DOTALL)
new_qs = """// ========== الأسئلة الإسلامية ==========
    const islamicQuestions = [
      {
        q: "نَبِيُّنَا مُحَمَّدٌ صَلَّى اللَّهُ عَلَيْهِ وَسَلَّمَ هُوَ _____.",
        opts: ["أَوَّلُ الْأَنْبِيَاءِ", "خَاتَمُ الْأَنْبِيَاءِ", "أَبُو الْأَنْبِيَاءِ"],
        ans: "خَاتَمُ الْأَنْبِيَاءِ",
        audio: "q1_prophet.mp3",
        emoji: "🕋"
      },
      {
        q: "كِتَابِي هُوَ _____.",
        opts: ["الْقُرْآنُ", "الْإِسْلَامُ", "اللُّغَةُ الْعَرَبِيَّةُ"],
        ans: "الْقُرْآنُ",
        audio: "q2_book.mp3",
        emoji: "📖"
      },
      {
        q: "أُرْسِلَ نَبِيُّنَا مُحَمَّدٌ لِيَدْعُوَ النَّاسَ إِلَى _____.",
        opts: ["عِبَادَةِ اللَّهِ", "عِبَادَةِ الشَّمْسِ", "عِبَادَةِ الْقَمَرِ"],
        ans: "عِبَادَةِ اللَّهِ",
        audio: "q3_message.mp3",
        emoji: "✨"
      },
      {
        q: "خُلِقَ آدَمُ عَلَيْهِ السَّلَامُ مَنْ _____.",
        opts: ["النَّارِ", "الْمَاءِ", "التُّرَابِ"],
        ans: "التُّرَابِ",
        audio: "q4_adam.mp3",
        emoji: "🌍"
      },
      {
        q: "زَوْجَةُ آدَمَ هِيَ _____.",
        opts: ["مَرْيَمُ", "خَدِيجَةُ", "حَوَّاءُ"],
        ans: "حَوَّاءُ",
        audio: "q5_eve.mp3",
        emoji: "🌸"
      }
    ];"""
text = qs_pattern.sub(new_qs, text)

# 4. Process the logic for starting the game
text = text.replace(
"""      if (mode === 'pronouns') currentQuestions = shuffle([...pronounQuestions]);
      else if (mode === 'numbers') currentQuestions = shuffle([...numbersQuestions]);
      else if (mode === 'prepositions') currentQuestions = shuffle([...prepositionQuestions]);
      else currentQuestions = shuffle([...pronounQuestions, ...numbersQuestions, ...prepositionQuestions]);""",
"""      currentQuestions = shuffle([...islamicQuestions]);"""
)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(text)

print("Done updating!")
