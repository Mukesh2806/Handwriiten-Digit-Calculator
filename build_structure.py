import os

# Updated paths to build directly in your current folder
files_to_create = [
    # Frontend
    "frontend/public/index.html",
    "frontend/src/assets/styles.css",
    "frontend/src/components/Canvas/DrawingPad.jsx",
    "frontend/src/components/Canvas/StrokeOptimizer.js",
    "frontend/src/components/Canvas/GestureHandler.js",
    "frontend/src/components/MathDisplay/LaTeXRenderer.jsx",
    "frontend/src/components/MathDisplay/GraphOverlay.jsx",
    "frontend/src/components/Explainer/ChatAssistant.jsx",
    "frontend/src/components/Explainer/StepByStep.jsx",
    "frontend/src/hooks/useWebSocket.js",
    "frontend/src/services/api.js",
    "frontend/src/services/websocket.js",
    "frontend/src/App.jsx",
    "frontend/package.json",
    "frontend/vite.config.js",

    # Backend
    "backend/api/v1/endpoints/predict.py",
    "backend/api/v1/endpoints/solve.py",
    "backend/api/v1/endpoints/feedback.py",
    "backend/api/v1/router.py",
    "backend/api/ws/stream.py",
    "backend/core/ast_compiler.py",
    "backend/core/math_engines/algebra.py",
    "backend/core/math_engines/calculus.py",
    "backend/core/math_engines/matrices.py",
    "backend/core/llm_explainer.py",
    "backend/inference/preprocessing/douglas_peucker.py",
    "backend/inference/preprocessing/image_norm.py",
    "backend/inference/pipelines/vlm_pipeline.py",
    "backend/inference/pipelines/gnn_pipeline.py",
    "backend/inference/engines/onnx_runtime.py",
    "backend/inference/engines/tensorrt_runtime.py",
    "backend/inference/weights/.gitkeep",
    "backend/main.py",
    "backend/requirements.txt",

    # ML Pipeline
    "ml_pipeline/config/config.yaml",
    "ml_pipeline/data/raw/.gitkeep",
    "ml_pipeline/data/synthetic/.gitkeep",
    "ml_pipeline/datasets/stroke_dataset.py",
    "ml_pipeline/datasets/image_dataset.py",
    "ml_pipeline/models/diffusion/math_diffusion_dit.py",
    "ml_pipeline/models/vlm/math_vlm.py",
    "ml_pipeline/models/layers/attention.py",
    "ml_pipeline/scripts/run_synthetic_gen.py",
    "ml_pipeline/scripts/run_train_vlm.py",
    "ml_pipeline/scripts/run_export.py",
    "ml_pipeline/notebooks/exploration_sandbox.ipynb",

    # Storage and Infrastructure
    "storage/cache/.gitkeep",
    "storage/db/.gitkeep",
    "docker/frontend.Dockerfile",
    "docker/backend.Dockerfile",
    "docker/ml_pipeline.Dockerfile",
    "docker-compose.yml",
    ".gitignore",
    "README.md"
]

def create_structure():
    print("🚀 Building project architecture in your current directory...")
    for file_path in files_to_create:
        directory = os.path.dirname(file_path)
        
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        if not os.path.exists(file_path):
            with open(file_path, 'w') as f:
                if file_path.endswith("README.md"):
                    f.write("# Handwritten Digit & Symbol Calculator\n\nAdvanced Multimodal Mathematical Reasoning Engine.")
                elif file_path.endswith(".gitignore"):
                    f.write("node_modules/\n__pycache__/\n*.env\n*.onnx\n*.engine\n.DS_Store\n")
                else:
                    pass
            print(f"✅ Created: {file_path}")

    print("\n🎉 Done! All folders and files are ready.")

if __name__ == "__main__":
    create_structure()