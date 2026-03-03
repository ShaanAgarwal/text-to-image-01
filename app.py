import os
from flask import Flask, request, send_file
from diffusers import StableDiffusion3Pipeline
import torch
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")

from huggingface_hub import login
login(token=HF_TOKEN)

app = Flask(__name__)

model_id = "stabilityai/stable-diffusion-3-medium-diffusers"
pipe = StableDiffusion3Pipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16
)
pipe.enable_attention_slicing()
pipe.enable_model_cpu_offload()
pipe.enable_sequential_cpu_offload()

os.makedirs("/output", exist_ok=True)

@app.route("/generate", methods=["POST"])
def generate_image():
    data = request.json
    prompt = data.get("prompt", "A cat holding a sign that says hello world")

    image = pipe(
        prompt=prompt,
        negative_prompt="",
        num_inference_steps=20,
        guidance_scale=7.0,
    ).images[0]

    output_path = "/output/sd3.png"
    image.save(output_path)
    return send_file(output_path, mimetype="image/png")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)