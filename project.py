import json
import argparse
import yaml
import xml.etree.ElementTree as ET

def load_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def save_json(data, file_path):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd podczas zapisu JSON: {e}")

def load_yaml(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Błąd wczytywania YAML: {e}")
        return None

def save_yaml(data, file_path):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, allow_unicode=True)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd zapisu YAML: {e}")

# --- SEKCJA XML ---
def load_xml(file_path):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        
        # Wewnętrzna funkcja tłumacząca drzewo XML na pythonowy słownik
        def xml_to_dict(element):
            d = {}
            for child in element:
                if len(child) > 0:
                    d[child.tag] = xml_to_dict(child)
                else:
                    d[child.tag] = child.text
            return d
            
        return {"root": xml_to_dict(root)}
    except Exception as e:
        print(f"Błąd wczytywania XML: {e}")
        return None

def dict_to_xml(tag, d):
    # Wewnętrzna funkcja tłumacząca pythonowy słownik na drzewo XML
    elem = ET.Element(tag)
    if isinstance(d, dict):
        for key, val in d.items():
            child = dict_to_xml(str(key), val)
            elem.append(child)
    elif isinstance(d, list):
        for item in d:
            child = dict_to_xml("item", item)
            elem.append(child)
    else:
        elem.text = str(d)
    return elem

def save_xml(data, file_path):
    try:
        root = dict_to_xml("root", data)
        tree = ET.ElementTree(root)
        
        # Formatowanie z wcięciami, aby XML ładnie wyglądał
        if hasattr(ET, "indent"):
            ET.indent(tree, space="  ", level=0)
            
        tree.write(file_path, encoding='utf-8', xml_declaration=True)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd podczas zapisu XML: {e}")

# --- GŁÓWNA LOGIKA ---
def main():
    parser = argparse.ArgumentParser(description="Program do konwersji danych")
    parser.add_argument("pathFile1", help="Plik wejściowy")
    parser.add_argument("pathFile2", help="Plik wyjściowy")
    args = parser.parse_args()
    
    print(f"Przetwarzam: {args.pathFile1} -> {args.pathFile2}")

    data = None
    if args.pathFile1.endswith('.json'):
        data = load_json(args.pathFile1)
    elif args.pathFile1.endswith('.yml') or args.pathFile1.endswith('.yaml'):
        data = load_yaml(args.pathFile1)
    elif args.pathFile1.endswith('.xml'):
        data = load_xml(args.pathFile1)
    else:
        print("Błąd: Nieobsługiwany format wejściowy.")
        return

    if data is not None:
        if args.pathFile2.endswith('.json'):
            save_json(data, args.pathFile2)
        elif args.pathFile2.endswith('.yml') or args.pathFile2.endswith('.yaml'):
            save_yaml(data, args.pathFile2)
        elif args.pathFile2.endswith('.xml'):
            save_xml(data, args.pathFile2)
        else:
            print("Błąd: Nieobsługiwany format wyjściowy.")

if __name__ == "__main__":
    main()