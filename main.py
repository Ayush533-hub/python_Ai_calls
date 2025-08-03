import google.generativeai as genai

genai.configure(api_key="AIzaSyAQ6goVZzv0OWjtTyDIYtTl9q077PlwT0o")

model = genai.GenerativeModel("gemini-2.5-flash")
response = model.generate_content("What is capital of india?")
print(response.text)
