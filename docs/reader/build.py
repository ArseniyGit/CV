"""Собрать docs/reader/index.html из конспекта docs/ml-handbook."""

import html
import re
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent
NOTES = ROOT.parent / "ml-handbook"
OUT = ROOT / "index.html"

CHAPTERS = [
    ("map", "Содержание", "Как главы связаны", "README.md"),
    ("1", "1. Установка: Python, Conda и редактор", "Чтобы писать и запускать ML-код, нужны три вещи:…", "01-setup.md"),
    ("2", "2. Python для собеса: теория, которую спрашивают", "Синтаксиса хватает, чтобы запустить скрипт", "02-python-interview.md"),
    ("3", "3. Терминал (командная строка)", "Терминал — окно, где компьютер слушает команды те…", "03-terminal.md"),
    ("4", "4. Git и GitHub", "Без истории проект обрастает файлами «курсовая_фи…", "04-git.md"),
    ("5", "5. Прикладная математика", "Машинное обучение стоит на статистике (данные шум…", "05-applied-math.md"),
    ("6", "6. Окружение: Jupyter, Colab, Kaggle", "Код на Python уже можно писать, но ML ещё хочет б…", "06-environment.md"),
    ("7", "7. NumPy", "NumPy — общая опора библиотек ML в Python", "07-numpy.md"),
    ("8", "8. Pandas", "NumPy хранит сетку чисел", "08-pandas.md"),
    ("9", "9. Polars", "Polars делает те же таблицы, что Pandas, но напис…", "09-polars.md"),
    ("10", "10. Matplotlib", "Число в таблице легко пропустить, а на рисунке вы…", "10-matplotlib.md"),
    ("11", "11. Seaborn", "Seaborn стоит поверх Matplotlib и рисует статисти…", "11-seaborn.md"),
    ("12", "12. Введение в ML", "Инструменты уже есть: таблицы, массивы, рисунки", "12-intro-ml.md"),
    ("13", "13. Производные и градиент", "В главе 12 мы сказали: «модель крутит параметры,…", "13-derivatives-and-gradient.md"),
    ("14", "14. Градиентный спуск", "В главе 13 мы получили компас: градиент показывае…", "14-gradient-descent.md"),
    ("15", "15. Линейная регрессия", "Линейная регрессия — самая простая модель, котора…", "15-linear-regression.md"),
    ("16", "16. Масштабирование признаков", "В реальных данных признаки измеряются в разных ед…", "16-feature-scaling.md"),
    ("17", "17. Feature engineering (создание и отбор признаков)", "Есть поговорка: «данные и признаки задают потолок…", "17-feature-engineering.md"),
    ("18", "18. Регуляризация (Ridge, Lasso и Elastic Net)", "Главная ловушка ML — переобучение: модель вызубри…", "18-regularization.md"),
    ("19", "19. Логистическая регрессия и LogLoss", "До сих пор мы предсказывали **числа**", "19-logistic-regression.md"),
    ("20", "20. SVM и наивный Байес", "Это два разных ответа на вопрос «как разделить кл…", "20-svm-and-naive-bayes.md"),
    ("21", "21. Метрические методы (KNN)", "Линейные модели ищут одну общую границу", "21-knn.md"),
    ("22", "22. Кластеризация", "До сих пор у нас были признаки  **и правильные от…", "22-clustering.md"),
    ("23", "23. PCA и снижение размерности", "В реальных данных бывают сотни и тысячи признаков", "23-pca.md"),
    ("24", "24. Метрики классификации и регрессии", "Модель уже умеет учиться", "24-metrics.md"),
    ("25", "25. Кросс-валидация и подбор гиперпараметров", "В прошлых главах то и дело звучало «подбери по кр…", "25-cross-validation.md"),
    ("26", "26. Решающие деревья", "Линейная модель проводит прямую границу, метод со…", "26-decision-trees.md"),
    ("27", "27. Ансамбли: бэггинг и случайный лес", "Одно дерево слабое и капризное", "27-ensembles.md"),
    ("28", "28. Градиентный бустинг", "Если из таблицы нужно выжать максимум качества, в…", "28-gradient-boosting.md"),
    ("29", "29. Калибровка моделей", "Классификатор пишет число и называет его вероятно…", "29-calibration.md"),
    ("30", "30. Интерпретация моделей", "Модель уже ответила", "30-interpretability.md"),
    ("31", "31. Карта моделей: что где применять", "Позади линейные модели, KNN, SVM, наивный Байес,…", "31-model-map.md"),
    ("32", "32. Введение в глубокое обучение", "Раньше мы сами придумывали признаки для таблиц: д…", "32-deep-learning-intro.md"),
    ("33", "33. Нейрон и полносвязная сеть", "Нейросеть пугает размером, но собрана из деталей,…", "33-neural-network.md"),
    ("34", "34. Функции активации", "Активация — изгиб между слоями", "34-activations.md"),
    ("35", "35. Обратное распространение ошибки", "Чтобы сдвинуть миллионы весов, нужны производные…", "35-backprop.md"),
    ("36", "36. Оптимизация и обучение в глубоких сетях", "Прямой проход, потеря, обратный проход и шаг уже…", "36-dl-optimization.md"),
    ("37", "37. Регуляризация в глубоком обучении", "У глубокой сети миллионы, а иногда миллиарды пара…", "37-dl-regularization.md"),
    ("38", "38. Введение в PyTorch", "PyTorch — главный инструмент глубокого обучения:…", "38-pytorch-intro.md"),
    ("39", "39. PyTorch на практике", "Тензоры, autograd и сборка сети уже есть", "39-pytorch.md"),
    ("40", "40. Последовательности: RNN, LSTM, GRU, Transformer", "Текст, речь, музыка и цены по дням — это последов…", "40-sequences.md"),
    ("41", "41. Свёрточные сети (CNN)", "Картинка  — это  чисел, около 150 тысяч входов", "41-cnn.md"),
    ("42", "42. Transfer learning (трансферное обучение)", "Большую сеть с нуля учат на миллионах размеченных…", "42-transfer-learning.md"),
    ("43", "43. Обучение представлений и metric learning", "Сильная сеть превращает сырой объект — картинку,…", "43-representation-learning.md"),
    ("44", "44. Оптимизация нейросетей: дистилляция, квантование, прунинг", "Здесь «оптимизация» — не шаг SGD и не выбор learn…", "44-nn-optimization.md"),
    ("45", "45. Тонкости обучения нейросетей", "Формула сети короткая, а глубокая сеть может не с…", "45-training-tricks.md"),
    ("46", "46. Uplift-моделирование", "Обычная модель оценивает, купит ли человек", "46-uplift.md"),
    ("47", "47. Ценообразование", "Цена — быстрый рычаг выручки и прибыли", "47-pricing.md"),
    ("48", "48. Ранжирование и генерация кандидатов", "Поиск, лента и витрина должны не просто назвать к…", "48-ranking.md"),
    ("49", "49. Временные ряды", "Обычная таблица не помнит, кто за кем шёл", "49-time-series.md"),
    ("50", "50. Архитектуры компьютерного зрения", "Почти всё компьютерное зрение собрано из одного к…", "50-cv-architectures.md"),
    ("51", "51. Введение в NLP", "Компьютер не читает буквы, он складывает числа", "51-nlp-intro.md"),
    ("52", "52. Поиск текста: TF-IDF и BM25", "BM25 придумали в конце восьмидесятых, а он до сих…", "52-search-bm25.md"),
    ("53", "53. Word2Vec с нуля на PyTorch", "Мешок слов даёт каждому слову номер столбца: «кот…", "53-word2vec.md"),
    ("54", "54. Архитектуры NLP: энкодеры и декодеры", "Современный NLP — это трансформер в одной из трёх…", "54-nlp-architectures.md"),
    ("55", "55. Экономика инференса LLM", "Компания продаёт доступ к модели, а зарабатывает,…", "55-llm-inference-economics.md"),
    ("56", "56. Распознавание именованных сущностей (NER)", "NER находит в тексте имена, компании, места, даты…", "56-ner.md"),
    ("57", "57. Рекомендательные системы (RecSys)", "В магазине, на видео и в музыке каталог огромный,…", "57-recsys.md"),
    ("58", "58. A/B-тестирование", "Любое изменение — новая модель, цена, ранжировани…", "58-ab-testing.md"),
]

FILE_ANCHOR = {filename: f"ch-{key}" for key, _, _, filename in CHAPTERS}


def stash_math(text):
    slots = []

    def take(display, tex):
        slots.append((display, tex.strip()))
        kind = "D" if display else "I"
        return f"MATH{kind}{len(slots) - 1}END"

    text = re.sub(r"\$\$([\s\S]+?)\$\$", lambda m: take(True, m.group(1)), text)
    text = re.sub(r"(?<!\$)\$([^\$\n]+?)\$(?!\$)", lambda m: take(False, m.group(1)), text)
    for filename, anchor in FILE_ANCHOR.items():
        text = text.replace(f"]({filename})", f"](#{anchor})")
    return text, slots


def restore_math(rendered, slots):
    def display(m):
        tex = html.escape(slots[int(m.group(1))][1])
        return f'<div class="math math-display" data-display="1">{tex}</div>'

    def inline(m):
        tex = html.escape(slots[int(m.group(1))][1])
        return f'<span class="math" data-display="0">{tex}</span>'

    rendered = re.sub(r"<p>\s*MATHD(\d+)END\s*</p>", display, rendered)
    rendered = re.sub(r"MATHD(\d+)END", display, rendered)
    rendered = re.sub(r"MATHI(\d+)END", inline, rendered)
    rendered = rendered.replace("<table>", '<div class="table-wrap"><table>')
    rendered = rendered.replace("</table>", "</table></div>")
    rendered = re.sub(
        r'<a href="(https?://[^"]+)"',
        r'<a href="\1" target="_blank" rel="noopener"',
        rendered,
    )
    titles = {f"ch-{key}": title for key, title, _, _ in CHAPTERS}
    rendered = re.sub(
        r'<a href="#(ch-[^"]+)">[^<]+\.md</a>',
        lambda m: f'<a href="#{m.group(1)}">{html.escape(titles.get(m.group(1), "открыть"))}</a>',
        rendered,
    )
    return rendered


def render_chapter(filename):
    raw = (NOTES / filename).read_text(encoding="utf-8")
    text, slots = stash_math(raw)
    rendered = markdown.markdown(
        text,
        extensions=["tables", "fenced_code", "sane_lists"],
        output_format="html",
    )
    return restore_math(rendered, slots)


def main():
    articles = []
    nav = []
    options = []
    keys = [key for key, *_ in CHAPTERS]
    for index, (key, title, blurb, filename) in enumerate(CHAPTERS):
        anchor = f"ch-{key}"
        body = render_chapter(filename)
        prev_link = ""
        next_link = ""
        if index > 0:
            pk, pt, *_ = CHAPTERS[index - 1]
            prev_link = f'<a href="#ch-{pk}">← {html.escape(pt)}</a>'
        if index + 1 < len(CHAPTERS):
            nk, nt, *_ = CHAPTERS[index + 1]
            next_link = f'<a href="#ch-{nk}">{html.escape(nt)} →</a>'
        articles.append(
            f'<article class="chapter" id="{anchor}">\n{body}\n'
            f'<p class="pager"><span>{prev_link}</span><span>{next_link}</span></p>\n'
            f"</article>"
        )
        nav.append(
            f'<a href="#{anchor}" data-target="{anchor}">'
            f"{html.escape(title)}<small>{html.escape(blurb)}</small></a>"
        )
        options.append(f'<option value="#{anchor}">{html.escape(title)}</option>')

    page = f"""<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Конспект ML Handbook, главы 13–23</title>
<link rel="stylesheet" href="katex.min.css">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="layout">
  <aside class="nav">
    <p class="nav-kicker">ML Handbook</p>
    <h1>Конспект простыми словами</h1>
    <p class="nav-note">Главы 13–23. Формулы можно листать, объяснения идут сразу под ними.</p>
    <select class="jump" aria-label="Перейти к главе" onchange="if (this.value) location.hash = this.value.slice(1)">
      {''.join(options)}
    </select>
    <nav>
      {''.join(nav)}
    </nav>
  </aside>
  <main>
    {''.join(articles)}
  </main>
</div>
<script src="katex.min.js"></script>
<script>
document.querySelectorAll(".math").forEach(function (el) {{
  katex.render(el.textContent, el, {{
    displayMode: el.getAttribute("data-display") === "1",
    throwOnError: false
  }});
}});
var links = Array.prototype.slice.call(document.querySelectorAll(".nav a"));
var chapters = Array.prototype.slice.call(document.querySelectorAll(".chapter"));
function mark() {{
  var current = chapters[0];
  chapters.forEach(function (ch) {{
    if (ch.getBoundingClientRect().top < 140) current = ch;
  }});
  links.forEach(function (a) {{
    a.classList.toggle("active", a.getAttribute("data-target") === current.id);
  }});
}}
document.addEventListener("scroll", mark, {{ passive: true }});
mark();
</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size} bytes), chapters: {', '.join(keys)}")


if __name__ == "__main__":
    main()
