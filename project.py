import json
import argparse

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