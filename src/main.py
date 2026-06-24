import sys
from src.word_counter import count_words

def main():
    if len(sys.argv)!= 2:
        print("Usage: python main.py <file_path>")
        return
    try:
        file_path = sys.argv[1]
        word_frequency = count_words(file_path)
        for word, frequency in word_frequency.items():
            print(f"{word}: {frequency}")
    except FileNotFoundError:
        print("Error: The file was not found.")
    except UnicodeDecodeError:
        print("Error: The file has an unsupported encoding.")

if __name__ == "__main__":
    main()