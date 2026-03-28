from huggingface_hub import InferenceClient
import dotenv
import os
from Image_to_text import generate_caption

dotenv.load_dotenv()

key = os.getenv("HF_API_KEY")
client = InferenceClient(api_key=key)

while True:
    img_path = input("Please enter an image path: ")
    max_tokens = input("Please enter a max token count. (Leave empty for default): ")
    
    if not img_path or not max_tokens:
        print("Invalid information. Please re-enter them.")
        continue
    
    generate_caption(img_path=img_path, client=client, max_token=int(max_tokens))
    
    usr = input("Keep promting? y/n: ")
    if usr =="y":
        continue
    else:
        break