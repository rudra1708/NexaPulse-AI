import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('punkt_tab')
with open("passage.txt","r",encoding="utf-8") as file:
    text=file.read()
words=word_tokenize(text)
stop_words=stopwords.words('english')
filtered_words=[]
for word in words:
    if word.lower() not in stop_words:
        filtered_words.append(word)
print("Original Text:",text)
print("\nFiltered Text:"," ".join(filtered_words))