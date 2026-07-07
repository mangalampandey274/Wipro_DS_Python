import collections
import re

def find_secret_message(file_path):
    with open(file_path, 'r') as file:
        lines = file.readlines()
        
    # 1. Determine Meeting Time
    line_count = len(lines)
    if line_count > 12:
        time = f"{line_count - 12} PM"
    else:
        time = f"{line_count} AM"
        
    # 2. Determine Meeting Place
    # Join lines and extract words, ignoring case and punctuation
    text = " ".join(lines).lower()
    words = re.findall(r'\b\w+\b', text)
    
    # Count occurrences
    word_counts = collections.Counter(words)
    # Get the most common word
    most_common_word = word_counts.most_common(1)[0][0]
    
    # Format the place name (capitalize the first letter + " Street")
    place = f"{most_common_word.capitalize()} Street"
    
    return time, place

if __name__ == "__main__":
    # Ensure you have 'Sample.txt' in the same folder
    filename = 'Sample.txt'
    try:
        meeting_time, meeting_place = find_secret_message(filename)
        print(f"Meeting time: {meeting_time}")
        print(f"Meeting place: {meeting_place}")
    except FileNotFoundError:
        print("Please ensure Sample.txt exists.")