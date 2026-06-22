"""Open Image & Video Models Directory — curated registry.

A catalog of OPEN-WEIGHT generative media models — text-to-image, text/image-to-
video, image editing/control, and image-to-3D — that you can download and run
yourself. This is distinct from an *image-generation API* directory: here the
entries are downloadable model weights, not hosted endpoints. No weights or
third-party code are vendored here — only links and metadata.

Each entry records: name, organization, category, license, whether the license
permits commercial use (best-effort — ALWAYS read the actual license), a short
note, and a repo/model-card link. Specs reflect public info at time of writing.
Curation is best-effort and community-correctable via PRs; uncertain entries are
omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    image_model = "image_model"
    video_model = "video_model"
    editing = "editing"
    three_d = "three_d"

    @property
    def label(self) -> str:
        return {
            "image_model": "Text-to-Image Models",
            "video_model": "Video Generation Models",
            "editing": "Editing & Control",
            "three_d": "Image-to-3D",
        }[self.value]


@dataclass(frozen=True)
class Model:
    name: str
    org: str
    category: Category
    license: str
    repo: str                 # HF model card or GitHub
    commercial_ok: bool = True  # best-effort; non-commercial/research → False
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry — curated, public open-weight media models (links only).
# Licenses incl. non-commercial / community variants — verify before use.
# ---------------------------------------------------------------------------
MODELS: list[Model] = [
    # --- Text-to-image ---
    Model("FLUX.1 [schnell]", "Black Forest Labs", Category.image_model, "Apache-2.0",
          "https://huggingface.co/black-forest-labs/FLUX.1-schnell",
          note="Fast, distilled, fully open flow-matching image model.",
          tags=("flux", "fast", "permissive")),
    Model("FLUX.1 [dev]", "Black Forest Labs", Category.image_model, "FLUX.1-dev Non-Commercial",
          "https://huggingface.co/black-forest-labs/FLUX.1-dev", commercial_ok=False,
          note="High-quality guidance-distilled model; non-commercial license.",
          tags=("flux", "sota")),
    Model("Stable Diffusion XL", "Stability AI", Category.image_model, "OpenRAIL++-M",
          "https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0",
          note="Widely-used SDXL base; huge ecosystem of LoRAs/finetunes.",
          tags=("sdxl", "ecosystem")),
    Model("Stable Diffusion 3.5 Large", "Stability AI", Category.image_model, "Stability Community License",
          "https://huggingface.co/stabilityai/stable-diffusion-3.5-large",
          note="MMDiT image model; community license (free under a revenue threshold).",
          tags=("sd3", "mmdit")),
    Model("SANA", "NVIDIA", Category.image_model, "NVIDIA Non-Commercial",
          "https://github.com/NVlabs/Sana", commercial_ok=False,
          note="Efficient linear-attention image model; high-res, fast.",
          tags=("efficient", "high-res")),
    Model("Playground v2.5", "Playground", Category.image_model, "Playground v2.5 Community License",
          "https://huggingface.co/playgroundai/playground-v2.5-1024px-aesthetic",
          note="Aesthetics-tuned SDXL-architecture model.",
          tags=("aesthetic",)),
    Model("Kandinsky 3", "AI-Forever (Sber)", Category.image_model, "Apache-2.0",
          "https://huggingface.co/kandinsky-community/kandinsky-3",
          note="Open text-to-image model from the Kandinsky family.",
          tags=("permissive",)),
    Model("Lumina-Image 2.0", "Alpha-VLLM", Category.image_model, "Apache-2.0",
          "https://huggingface.co/Alpha-VLLM/Lumina-Image-2.0",
          note="Efficient, unified text-to-image diffusion transformer.",
          tags=("dit", "permissive")),
    Model("Qwen-Image", "Alibaba (Qwen)", Category.image_model, "Apache-2.0",
          "https://huggingface.co/Qwen/Qwen-Image",
          note="Open image generation/editing model with strong text rendering.",
          tags=("text-rendering", "permissive")),

    # --- Video generation ---
    Model("Wan2.1", "Alibaba (Wan)", Category.video_model, "Apache-2.0",
          "https://github.com/Wan-Video/Wan2.1",
          note="Open text/image-to-video suite with strong quality.",
          tags=("t2v", "i2v", "permissive")),
    Model("HunyuanVideo", "Tencent", Category.video_model, "Tencent Hunyuan Community",
          "https://github.com/Tencent/HunyuanVideo",
          note="Large open video generation model.",
          tags=("t2v", "large")),
    Model("Mochi 1", "Genmo", Category.video_model, "Apache-2.0",
          "https://github.com/genmoai/mochi",
          note="Open text-to-video model with high motion quality.",
          tags=("t2v", "permissive")),
    Model("CogVideoX", "THUDM / Zhipu", Category.video_model, "Apache-2.0 / CogVideoX License",
          "https://github.com/THUDM/CogVideo",
          note="Open video models (2B Apache; larger sizes under a custom license).",
          tags=("t2v", "i2v")),
    Model("Open-Sora", "HPC-AI Tech", Category.video_model, "Apache-2.0",
          "https://github.com/hpcaitech/Open-Sora",
          note="Open effort to democratize efficient video production.",
          tags=("t2v", "permissive")),
    Model("Stable Video Diffusion", "Stability AI", Category.video_model, "Stability Community License",
          "https://huggingface.co/stabilityai/stable-video-diffusion-img2vid-xt",
          note="Image-to-video diffusion model.",
          tags=("i2v",)),
    Model("AnimateDiff", "guoyww", Category.video_model, "Apache-2.0",
          "https://github.com/guoyww/AnimateDiff",
          note="Animate any SD/SDXL model with a motion module.",
          tags=("animation", "plugin")),
    Model("Allegro", "Rhymes AI", Category.video_model, "Apache-2.0",
          "https://huggingface.co/rhymes-ai/Allegro",
          note="Open text-to-video model.",
          tags=("t2v", "permissive")),

    # --- Editing & control ---
    Model("ControlNet", "lllyasviel", Category.editing, "Apache-2.0",
          "https://github.com/lllyasviel/ControlNet",
          note="Add spatial conditioning (pose, depth, edges) to diffusion models.",
          tags=("control", "conditioning")),
    Model("IP-Adapter", "Tencent AI Lab", Category.editing, "Apache-2.0",
          "https://github.com/tencent-ailab/IP-Adapter",
          note="Image-prompt adapter for subject/style conditioning.",
          tags=("image-prompt", "style")),
    Model("InstantID", "InstantX", Category.editing, "Apache-2.0",
          "https://github.com/instantX-research/InstantID",
          note="Zero-shot identity-preserving generation from one photo.",
          tags=("identity", "faces")),
    Model("OmniGen", "VectorSpaceLab", Category.editing, "MIT",
          "https://github.com/VectorSpaceLab/OmniGen",
          note="Unified model for generation + editing from instructions.",
          tags=("unified", "instruction")),
    Model("FLUX.1 Kontext [dev]", "Black Forest Labs", Category.editing, "FLUX.1-dev Non-Commercial",
          "https://huggingface.co/black-forest-labs/FLUX.1-Kontext-dev", commercial_ok=False,
          note="In-context image editing model; non-commercial license.",
          tags=("editing", "flux")),

    # --- Image-to-3D ---
    Model("TRELLIS", "Microsoft", Category.three_d, "MIT",
          "https://github.com/microsoft/TRELLIS",
          note="High-quality image/text-to-3D asset generation.",
          tags=("3d", "assets")),
    Model("Hunyuan3D 2", "Tencent", Category.three_d, "Tencent Hunyuan Community",
          "https://github.com/Tencent-Hunyuan/Hunyuan3D-2",
          note="High-resolution textured 3D asset generation.",
          tags=("3d", "textured")),
    Model("TripoSR", "Stability AI / Tripo", Category.three_d, "MIT",
          "https://github.com/VAST-AI-Research/TripoSR",
          note="Fast single-image-to-3D reconstruction.",
          tags=("3d", "fast")),
    Model("Stable Fast 3D", "Stability AI", Category.three_d, "Stability Community License",
          "https://huggingface.co/stabilityai/stable-fast-3d",
          note="Rapid single-image-to-3D with UV-unwrapped meshes.",
          tags=("3d", "mesh")),
]
