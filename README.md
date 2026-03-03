# Stable Diffusion 3 Flask API (Dockerized)

This project provides a simple REST API for generating images using **Stable Diffusion 3 Medium** via Hugging Face Diffusers.

It uses:

* 🧠 **Stable Diffusion 3 Medium** from Stability AI
* 🤗 Hugging Face Hub
* 🐍 Flask
* 🐳 Docker with CUDA support
* 🔥 PyTorch 2.10 + CUDA 13

Model used:
`stabilityai/stable-diffusion-3-medium-diffusers`

---

## 🚀 Features

* REST API endpoint: `POST /generate`
* GPU acceleration (CUDA 13)
* CPU offloading enabled for lower VRAM usage
* Returns generated PNG image
* Fully Dockerized

---

# 📦 Project Structure

```
.
├── app.py
├── requirements.txt
├── Dockerfile
├── .env
└── README.md
```

---

# 🔑 1. Setup Hugging Face Token

You need a Hugging Face access token.

### Step 1: Create Token

Go to:
[https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)

Create a token with **Read access**.

### Step 2: Add Token to `.env`

Create a `.env` file:

```
HF_TOKEN=your_huggingface_token_here
```

---

# 🐳 2. Build Docker Image

Make sure you have:

* Docker installed
* NVIDIA Container Toolkit installed
* NVIDIA GPU drivers installed

Then build:

```bash
docker build -t sd3-flask-api .
```

---

# ▶️ 3. Run Container (GPU Enabled)

```bash
docker run --gpus all -p 5000:5000 --env-file .env sd3-flask-api
```

If everything is correct, the API will start at:

```
http://localhost:5000
```

---

# 🖼️ 4. Generate Image

### Endpoint

```
POST /generate
```

### Example using curl

```bash
curl -X POST http://localhost:5000/generate \
     -H "Content-Type: application/json" \
     -d '{"prompt":"A futuristic cyberpunk city at sunset"}' \
     --output result.png
```

This will save the generated image as:

```
result.png
```

---

# ⚙️ Model Configuration

Current inference settings:

```python
num_inference_steps = 20
guidance_scale = 7.0
negative_prompt = ""
```

You can modify these in `app.py`.

---

# 🧠 VRAM Optimization Enabled

The following optimizations are active:

* `enable_attention_slicing()`
* `enable_model_cpu_offload()`
* `enable_sequential_cpu_offload()`

This reduces GPU memory usage significantly.

---

# 📌 Requirements

* NVIDIA GPU (recommended: 16GB+ VRAM for best performance)
* CUDA 13 compatible drivers
* Docker
* NVIDIA Container Toolkit

---

# 🛠️ Local Development (Without Docker)

If you want to run locally:

```bash
python -m venv venv
source venv/bin/activate   # Linux/macOS
venv\Scripts\activate      # Windows

pip install -r requirements.txt
python app.py
```

---

# 📂 Output

Generated images are saved inside the container at:

```
/output/sd3.png
```

The API returns the image directly as response.

---

# 🧨 Troubleshooting

### 1. CUDA Not Found

Make sure:

```bash
nvidia-smi
```

works on your host machine.

---

### 2. Out Of Memory (OOM)

Try:

* Reducing `num_inference_steps`
* Using smaller batch size
* Removing `torch.float16` if unsupported

---

# 📜 License

This project uses the Stable Diffusion 3 model from Stability AI.
Please review the model license on Hugging Face before commercial use.

---

# ✅ Done

Your Stable Diffusion 3 API is now ready 🚀