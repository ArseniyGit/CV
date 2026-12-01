# Конспект ML Handbook простыми словами

Источник: [ML Handbook](https://mlhandbook-production.up.railway.app/). В каждой главе одни и те же шесть частей: определения, формулы или команды, теория, пример с числами, вопросы на собеседовании и короткий список «что запомнить». Блоки «Простыми словами» показывают, откуда берётся число.

## Как читать

Главы 1–6 ставят инструменты. Главы 7–11 учат таблицы и графики. С главы 12 начинается само обучение: модель, ошибка, производная, спуск, линейные модели, метрики, деревья и бустинг. С главы 32 — нейросети. С главы 46 — отдельные задачи: эффект действия, цена, поиск, текст, рекомендации и A/B-тест.

Связка ядра, которую стоит держать в голове:

```
12 словарь ML → 13 производная → 14 шаг против градиента
→ 15 прямая для числа → 19 сигмоида для класса
→ 24 метрика → 25 честная проверка
→ 26 дерево → 27 лес → 28 бустинг
→ 33 нейрон → 35 backprop → 38 PyTorch
```

## Главы

| № | Глава | Файл |
|---:|---|---|
| 1 | Установка: Python, Conda и редактор | [01-setup.md](01-setup.md) |
| 2 | Python для собеса: теория, которую спрашивают | [02-python-interview.md](02-python-interview.md) |
| 3 | Терминал (командная строка) | [03-terminal.md](03-terminal.md) |
| 4 | Git и GitHub | [04-git.md](04-git.md) |
| 5 | Прикладная математика | [05-applied-math.md](05-applied-math.md) |
| 6 | Окружение: Jupyter, Colab, Kaggle | [06-environment.md](06-environment.md) |
| 7 | NumPy | [07-numpy.md](07-numpy.md) |
| 8 | Pandas | [08-pandas.md](08-pandas.md) |
| 9 | Polars | [09-polars.md](09-polars.md) |
| 10 | Matplotlib | [10-matplotlib.md](10-matplotlib.md) |
| 11 | Seaborn | [11-seaborn.md](11-seaborn.md) |
| 12 | Введение в ML | [12-intro-ml.md](12-intro-ml.md) |
| 13 | Производные и градиент | [13-derivatives-and-gradient.md](13-derivatives-and-gradient.md) |
| 14 | Градиентный спуск | [14-gradient-descent.md](14-gradient-descent.md) |
| 15 | Линейная регрессия | [15-linear-regression.md](15-linear-regression.md) |
| 16 | Масштабирование признаков | [16-feature-scaling.md](16-feature-scaling.md) |
| 17 | Feature engineering (создание и отбор признаков) | [17-feature-engineering.md](17-feature-engineering.md) |
| 18 | Регуляризация (Ridge, Lasso и Elastic Net) | [18-regularization.md](18-regularization.md) |
| 19 | Логистическая регрессия и LogLoss | [19-logistic-regression.md](19-logistic-regression.md) |
| 20 | SVM и наивный Байес | [20-svm-and-naive-bayes.md](20-svm-and-naive-bayes.md) |
| 21 | Метрические методы (KNN) | [21-knn.md](21-knn.md) |
| 22 | Кластеризация | [22-clustering.md](22-clustering.md) |
| 23 | PCA и снижение размерности | [23-pca.md](23-pca.md) |
| 24 | Метрики классификации и регрессии | [24-metrics.md](24-metrics.md) |
| 25 | Кросс-валидация и подбор гиперпараметров | [25-cross-validation.md](25-cross-validation.md) |
| 26 | Решающие деревья | [26-decision-trees.md](26-decision-trees.md) |
| 27 | Ансамбли: бэггинг и случайный лес | [27-ensembles.md](27-ensembles.md) |
| 28 | Градиентный бустинг | [28-gradient-boosting.md](28-gradient-boosting.md) |
| 29 | Калибровка моделей | [29-calibration.md](29-calibration.md) |
| 30 | Интерпретация моделей | [30-interpretability.md](30-interpretability.md) |
| 31 | Карта моделей: что где применять | [31-model-map.md](31-model-map.md) |
| 32 | Введение в глубокое обучение | [32-deep-learning-intro.md](32-deep-learning-intro.md) |
| 33 | Нейрон и полносвязная сеть | [33-neural-network.md](33-neural-network.md) |
| 34 | Функции активации | [34-activations.md](34-activations.md) |
| 35 | Обратное распространение ошибки | [35-backprop.md](35-backprop.md) |
| 36 | Оптимизация и обучение в глубоких сетях | [36-dl-optimization.md](36-dl-optimization.md) |
| 37 | Регуляризация в глубоком обучении | [37-dl-regularization.md](37-dl-regularization.md) |
| 38 | Введение в PyTorch | [38-pytorch-intro.md](38-pytorch-intro.md) |
| 39 | PyTorch на практике | [39-pytorch.md](39-pytorch.md) |
| 40 | Последовательности: RNN, LSTM, GRU, Transformer | [40-sequences.md](40-sequences.md) |
| 41 | Свёрточные сети (CNN) | [41-cnn.md](41-cnn.md) |
| 42 | Transfer learning (трансферное обучение) | [42-transfer-learning.md](42-transfer-learning.md) |
| 43 | Обучение представлений и metric learning | [43-representation-learning.md](43-representation-learning.md) |
| 44 | Оптимизация нейросетей: дистилляция, квантование, прунинг | [44-nn-optimization.md](44-nn-optimization.md) |
| 45 | Тонкости обучения нейросетей | [45-training-tricks.md](45-training-tricks.md) |
| 46 | Uplift-моделирование | [46-uplift.md](46-uplift.md) |
| 47 | Ценообразование | [47-pricing.md](47-pricing.md) |
| 48 | Ранжирование и генерация кандидатов | [48-ranking.md](48-ranking.md) |
| 49 | Временные ряды | [49-time-series.md](49-time-series.md) |
| 50 | Архитектуры компьютерного зрения | [50-cv-architectures.md](50-cv-architectures.md) |
| 51 | Введение в NLP | [51-nlp-intro.md](51-nlp-intro.md) |
| 52 | Поиск текста: TF-IDF и BM25 | [52-search-bm25.md](52-search-bm25.md) |
| 53 | Word2Vec с нуля на PyTorch | [53-word2vec.md](53-word2vec.md) |
| 54 | Архитектуры NLP: энкодеры и декодеры | [54-nlp-architectures.md](54-nlp-architectures.md) |
| 55 | Экономика инференса LLM | [55-llm-inference-economics.md](55-llm-inference-economics.md) |
| 56 | Распознавание именованных сущностей (NER) | [56-ner.md](56-ner.md) |
| 57 | Рекомендательные системы (RecSys) | [57-recsys.md](57-recsys.md) |
| 58 | A/B-тестирование | [58-ab-testing.md](58-ab-testing.md) |

## Мини-словарь математики (сквозной)

| Символ или слово | Как ребёнку |
|---|---|
| $f(x)$ | Автомат: число вошло, число вышло |
| $f'(x)$ | Наклон графика в точке («скорость изменения») |
| $\nabla f$ | Стрелка из наклонов по всем ручкам, смотрит туда, где функция растёт быстрее всего |
| $\sum$ | «Сложи всё по списку» |
| $\frac1n\sum$ | «Сложи и поделить на количество», то есть среднее |
| $\lVert v\rVert$ | Длина стрелки $v$ |
| $\hat y$ | Прогноз модели (шапка = «оценка») |
| $e^x$, $\ln x$ | Пара взаимно обратных операций: «возвести $e$ в степень» и «найти степень» |
| $\arg\min$ | «Значение, при котором достигается наименьшее» |
| $\mathbb E$ | «В среднем» |
| $X^\top$ | Таблица $X$, перевёрнутая: строки стали столбцами |
| Матрица | Таблица чисел |
| Вектор | Список чисел или стрелка |
| Дисперсия | Насколько данные разбросаны вокруг среднего |
| Гиперпараметр | Ручка, которую мы выставляем сами до обучения |
