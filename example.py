from huggingface_hub import InferenceClient
import base64

def image_to_text(image_path, client : InferenceClient):
    try:
        with open(image_path,'rb') as f:
            img_bytes = f.read()
    except Exception as e:
        print(f"Error: {e}")
        return
    img_64=base64.b64encode(img_bytes).decode("utf-8")
    image_url=f"data:image/jpeg;base64,{img_64}"
    
    response = client.chat.completions.create(
        model="Qwen/Qwen2.5-VL-7B-Instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": "Give a short caption for this image"},
                    {"type": "image_url", "image_url": {"url": image_url}},
                ],
            }
        ],
        max_tokens=50,
    )
    
    print("\nCaption:", response.choices[0].message.content)