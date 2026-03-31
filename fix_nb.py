import json
with open('Qwen3_TTS_Voice_Clone_Kaggle.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        new_source = []
        for line in cell['source']:
            if 'model.eval()' not in line:
                new_source.append(line)
        cell['source'] = new_source

with open('Qwen3_TTS_Voice_Clone_Kaggle.ipynb', 'w', encoding='utf-8') as f:
    json.dump(nb, f, indent=1, ensure_ascii=False)
