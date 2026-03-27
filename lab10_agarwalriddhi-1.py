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