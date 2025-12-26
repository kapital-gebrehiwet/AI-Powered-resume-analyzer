"""
Quick script to download all required NLTK data
Run this once: python download_nltk_data.py
"""

import nltk

print("Downloading NLTK data...")
print("This may take a few minutes...")

# Download punkt_tab (newer NLTK versions)
try:
    nltk.download('punkt_tab', quiet=False)
    print("✅ punkt_tab downloaded")
except:
    # Fallback to punkt
    try:
        nltk.download('punkt', quiet=False)
        print("✅ punkt downloaded")
    except Exception as e:
        print(f"⚠️ Error downloading punkt: {e}")

# Download stopwords
try:
    nltk.download('stopwords', quiet=False)
    print("✅ stopwords downloaded")
except Exception as e:
    print(f"⚠️ Error downloading stopwords: {e}")

# Download POS tagger
try:
    nltk.download('averaged_perceptron_tagger', quiet=False)
    print("✅ averaged_perceptron_tagger downloaded")
except Exception as e:
    print(f"⚠️ Error downloading tagger: {e}")

print("\n✅ All NLTK data downloaded!")
print("You can now restart your server.")

