import os
import json

IMAGE_FOLDER = os.path.join(os.path.dirname(__file__), 'CatPhotosforPython')
OUT_PATH = os.path.join(os.path.dirname(__file__), 'image_map.json')

def titleize(name):
    # crude title-casing but preserves inner capitalization from filenames
    return ' '.join(part.capitalize() for part in os.path.splitext(name)[0].split())

def main():
    if not os.path.exists(IMAGE_FOLDER):
        print('Image folder not found:', IMAGE_FOLDER)
        return
    mapping = {}
    for fname in os.listdir(IMAGE_FOLDER):
        if not os.path.isfile(os.path.join(IMAGE_FOLDER, fname)):
            continue
        key = titleize(fname)
        mapping[key] = fname
    with open(OUT_PATH, 'w', encoding='utf-8') as f:
        json.dump(mapping, f, indent=2, ensure_ascii=False)
    print('Wrote', OUT_PATH)

if __name__ == '__main__':
    main()
