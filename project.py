import json
import argparse
import yaml

def main():
    parser = argparse.ArgumentParser(description="Program do konwersji danych")
    parser.add_argument("pathFile1", help="Plik wejściowy")
    parser.add_argument("pathFile2", help="Plik wyjściowy")
    args = parser.parse_args()
    
    print(f"Przetwarzam: {args.pathFile1} -> {args.pathFile2}")

if __name__ == "__main__":

def load_json(file_path):
    with open(file_path, 'r') as f:
        return json.load(f)
    
def save_json(data, file_path):
    """Task3: Zapis danych do pliku w formacie .json"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        print(f"Sukces: Dane zostały zapisane do {file_path}")
    except Exception as e:
        print(f"Błąd podczas zapisu do pliku JSON: {e}")

def load_yaml(file_path):
    """Task4: Wczytywanie z pliku .yml"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    except Exception as e:
        print(f"Błąd wczytywania YAML: {e}")
        return None

def save_yaml(data, file_path):
    """Task5: Zapis danych do pliku .yml"""
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False)
        print(f"Sukces: Zapisano do {file_path}")
    except Exception as e:
        print(f"Błąd zapisu YAML: {e}")