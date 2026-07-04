import json
import argparse
import yaml
import xml.etree.ElementTree as ET
import os

def load_json(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)
    
def save_json(data, file_path):
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Sukces: Dane zostały zapisane do {file_path}")
    except Exception as e:
        print(f"Błąd podczas zapisu do pliku JSON: {e}")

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
            yaml.dump(data, f, default_flow_style=False)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd zapisu YAML: {e}")

def load_xml(file_path):
    try:
        tree = ET.parse(file_path)
        return tree.getroot()
    except ET.ParseError:
        print("Błąd: Niepoprawna składnia pliku XML")
        return None

def save_xml(data, file_path):
    try:
        tree = ET.ElementTree(data)
        tree.write(file_path, encoding='utf-8', xml_declaration=True)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd podczas zapisu XML: {e}")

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