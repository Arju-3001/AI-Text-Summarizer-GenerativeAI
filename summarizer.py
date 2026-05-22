from transformers import pipeline

summarizer = pipeline('summarization')

text = 'Artificial Intelligence is transforming the world through automation and machine learning technologies.'

summary = summarizer(text, max_length=30, min_length=10, do_sample=False)

print(summary[0]['summary_text'])
