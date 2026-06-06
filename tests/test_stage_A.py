import sys
from pathlib import Path

# Add the ingestion directory to the path so we can import our modules
sys.path.append(str(Path(__file__).parent.parent / "ingestion"))

from cleaner import TextCleaner
from normalizer import TextNormalizer

def run_test():
    raw_sample = """3

Automatic Zoom
12-06-05 SB-10-09-12 - The Eight Opulences that Krishna
Relinquished - Vraj Vihari Prabhu ISKCON Chowpatty
[Speaker 1]
Om Namo Bhagavate Vasudevaya Hare Krishna Today morning we are reading from Shrimad
Bhagavatam, canto 10, chapter 9, chapter entitled Mother Yashoda binds Lord Krishna, text
number 12 Tattvayashtim Sutambitam Vigyayarbhaka Vatsala Yeshakilatam Bhaddhum
Damana Tadbirya Kovidam Translation Mother Yashoda was always overwhelmed by intense
love for Krishna, not knowing who Krishna was or how powerful he was. Because of maternal
affection for Krishna, she never even cared to know who he was.


[Speaker 2]
Mother Aishwarya had 9 lakh cows, out of which she selected the 108 best cows and out of that
she selected 8 best cows and she fed these 8 cows with Padma Gandha grass and that makes
the milk very tasty.

And Shila Prabhupada says that we must go to vrindaban.
"""

    print("--- RAW TEXT ---")
    print(raw_sample)
    print("\n" + "="*50 + "\n")

    # We mock the parser output format
    mock_pages = [{"page_num": 1, "text": raw_sample}]

    # 1. Clean
    cleaner = TextCleaner()
    cleaned_text = cleaner.clean_pages(mock_pages)
    
    print("--- CLEANED TEXT (No 'Automatic Zoom', No '[Speaker X]', No '3') ---")
    print(cleaned_text)
    print("\n" + "="*50 + "\n")

    # 2. Normalize
    normalizer = TextNormalizer()
    original, normalized = normalizer.normalize(cleaned_text)

    print("--- NORMALIZED TEXT ('Shila Prabhupada' -> 'Srila Prabhupada', 'vrindaban' -> 'vrindavan') ---")
    print(normalized)

if __name__ == "__main__":
    run_test()
