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