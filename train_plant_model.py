"""
Plant health decision tree: dataset generation, training, evaluation, C export.
Run in Google Colab or locally:  python train_plant_model.py
Note: the dataset is synthetic (rule-based labels with sensor noise), not real plant data.
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (accuracy_score, confusion_matrix,
                             classification_report, ConfusionMatrixDisplay)

# 1. Create the synthetic dataset
rng = np.random.default_rng(7)

def label(t, h, s, l):
    if s < 35: return "Needs Water"
    if h > 65 and t > 27: return "Fungal Risk"
    if t > 30 and l > 2800: return "Heat Stress"
    return "Healthy"

rows, cnt = [], {}
while len(rows) < 640:
    t = rng.uniform(18, 36); h = rng.uniform(30, 85)
    s = rng.uniform(0, 100); l = rng.uniform(200, 4000)
    y_ = label(t, h, s, l)
    if cnt.get(y_, 0) >= 160:
        continue
    cnt[y_] = cnt.get(y_, 0) + 1
    rows.append([round(t + rng.normal(0, .5), 1), round(h + rng.normal(0, 2), 1),
                 int(np.clip(round(s + rng.normal(0, 3)), 0, 100)),
                 int(np.clip(round(l + rng.normal(0, 100)), 0, 4095)), y_])

d = pd.DataFrame(rows, columns=['temperature', 'humidity', 'soil_moisture',
                                'light_intensity', 'status'])
d.to_csv('plant_health_dataset_v2.csv', index=False)

# 2. Train and evaluate
feats = ['temperature', 'humidity', 'soil_moisture', 'light_intensity']
X, y = d[feats], d['status']
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

model = DecisionTreeClassifier(max_depth=4, min_samples_leaf=8, random_state=42).fit(Xtr, ytr)
pred = model.predict(Xte)
print("Accuracy:", round(accuracy_score(yte, pred) * 100, 2), "%")
print(classification_report(yte, pred))
ConfusionMatrixDisplay(confusion_matrix(yte, pred, labels=model.classes_),
                       display_labels=model.classes_).plot(cmap='Greens')
plt.title('Confusion Matrix')
plt.savefig('confusion_matrix.png', dpi=150, bbox_inches='tight')
plt.show()

# 3. Export the trained tree as a plain C function for the ESP32
t = model.tree_

def walk(n, ind):
    pad = '  ' * ind
    if t.feature[n] == -2:
        return pad + 'return "%s";\n' % model.classes_[np.argmax(t.value[n][0])]
    f = feats[t.feature[n]]
    s = pad + 'if (%s <= %.2ff) {\n' % (f, t.threshold[n])
    s += walk(t.children_left[n], ind + 1)
    s += pad + '} else {\n'
    s += walk(t.children_right[n], ind + 1)
    s += pad + '}\n'
    return s

code = ('String classifyPlant(float temperature, float humidity, '
        'float soil_moisture, float light_intensity) {\n' + walk(0, 1) + '}\n')
print(code)
open('plant_model.txt', 'w').write(code)
