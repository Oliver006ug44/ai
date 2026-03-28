from huggingface_hub import InferenceClient
import base64

def generate_caption(img_path, client : InferenceClient, max_token=30):
    try:
        with open(img_path,'rb') as f:
            img_bytes = f.read()
    except Exception as e:
        print(f"Error while loading image: {e}")
    
    img_base = base64.b64encode(img_bytes).decode("utf-8")
    img_url = f"data:image/jpeg;base64,{img_base}"
    
    response = client.chat.completions.create(
        model="Qwen/Qwen2.5-VL-7B-Instruct", 
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Give a short caption for this image"},
                    {"type": "image_url", "image_url": {"url": img_url}},
                ],
            }
        ],
        max_tokens=max_token
        )
    
    print("\nCaption", response.choices[0].message.content)