"""
Program Name: Word Analyzer
Name: Riddhi Agarwal
Purpose: This program lets user choose one of the 4 text files,
        then reads the files and counts how many times each word appears.
        It prints a report of the word frequencies in alphabetical order.
Date: March 27, 2026
"""

from pathlib import Path
import string

class WordAnalyzer: 
    """
    A class that reads a text file and counts the word frequencies.
    """

    def __init__(self, filepath: str):
        """
        Stores the file path and prepares a dictionary for word counts.
        """

        self.__filepath: Path = Path(filepath)
        self.__frequencies: dict[str, int] = {}

    def process_file(self):
        """
        Reads the file and counts word frequency.
        Returns True if processing was successful and False if FileNotFoundError occurs.
        """

        try: 
            if self.__filepath.exists():
                file = self.__filepath.open("r", encoding="utf-8")
            else:
                print("File does not exist.")
                return False

            #Creates translation table to remove punctuation
            translator = str.maketrans("", "", string.punctuation)

            for line in file:
                line = line.lower()
                line = line.translate(translator)
                words = line.split()

                for word in words:
                    if word in self.__frequencies:
                        self.__frequencies[word] += 1
                    else:
                        self.__frequencies[word] = 1
                
            file.close()
            return True
            
        except FileNotFoundError:
            print("Error: File not found.")
            return False
    
    def print_report(self):
        """
        Prints words and their frequencies in alphabetical order.
        """

        print()

        sorted_words = sorted(self.__frequencies.keys())

        for word in sorted_words:
            print(f"{word:<10} :: {self.__frequencies[word]}")

        
def main():
    """
    Main function that runs the program.
    """

    #Creates dictonary with all file names
    files: dict[str, str] = {
        "1": "monte_cristo.txt",
        "2": "princess_mars.txt",
        "3": "Tarzan.txt",
        "4": "treasure_island.txt"
    }

    while True:
        print("\n--- Word Analyzer ---")
        print("Please select a file to analyze:")
        print("1. The Count of Monte Cristo")
        print("2. A Princess of Mars")
        print("3. Tarzan")
        print("4. Treasure Island")
        print("5. Exit")

        choice: str = input("\nEnter your choice (1-5): ")

        if choice == "5":
            print("\nGoodbye!")
            break
        
        elif choice not in files:
            print("Invalid choice. Please select from 1-5.")
            input("\n Press Enter to return to the menu...")
            continue
        
        filename: str = files[choice]
        print(f"\nProcessing '{filename}'...")
        
        analyzer = WordAnalyzer(filename)

        success: bool = analyzer.process_file()

        if success:
            analyzer.print_report()

        input("\nPress Enter to return to the menu...")

if __name__ == "__main__":
    main()