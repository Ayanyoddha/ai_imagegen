from flask import Flask, render_template, request, jsonify
from diffusers import AutoPipelineForText2Image
import os

app = Flask(__name__)

pipeline = AutoPipelineForText2Image.from_pretrained(
    "runwayml/stable-diffusion-v1-5"
)

os.makedirs("static/generated", exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/generate-image", methods=["POST"])
def generate_image():

    prompt = request.json["prompt"]

    image = pipeline(prompt).images[0]

    image_path = "static/generated/output.png"

    image.save(image_path)

    return jsonify({
        "image_url": "/" + image_path
    })

if __name__ == "__main__":
    app.run(debug=True)