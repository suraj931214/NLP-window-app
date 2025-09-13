import spacy
from nrclex import NRCLex


# from textblob import TextBlob

# # import spacy
#
# import nltk
# nltk.download('punkt')

# class API:
    # def analyze_sentiment(self,text):
    #
    #     blob = TextBlob(text)
    #     result=blob.sentiment
    #     return result
  # Sentiment(polarity=0.5, subjectivity=0.6)

def ner(text):
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    result = [(ent.text, ent.label_) for ent in doc.ents]
    return result

    # def analyze_emotion(self,text):
    #     text = NRCLex(text)
    #     result=text.top_emotions  # [('positive', 0.5), ('joy', 0.5)]
    #     return result



# obj =API()
# #
# print(obj.analyze_named_entity("Suraj lives in India and he is so happy"))