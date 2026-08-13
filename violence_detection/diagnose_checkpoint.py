"""
Diagnostic script to inspect the checkpoint and model architecture.

Goal: Determine why violence probabilities are extremely low (~1-2%).

Key investigations:
1. Does the model output logits or probabilities?
2. Is there a double-softmax happening?
3. What does the X3D-M head look like before and after modification?
4. What are the actual checkpoint config values?
5. What does the raw model output look like for random input?
"""

import os
import sys
import torch
import torch.nn as nn
import numpy as np
from collections import OrderedDict

# Add parent path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "models", "final", "final_x3d_realtime.pt")

DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def inspect_checkpoint():
    """Inspect the checkpoint metadata and state dict."""

    print("=" * 70)
    print("CHECKPOINT INSPECTION")
    print("=" * 70)

    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=False)

    print("\n--- Top-level keys ---")
    for key in checkpoint.keys():
        val = checkpoint[key]
        if isinstance(val, dict):
            print(f"  {key}: dict with {len(val)} entries")
        elif isinstance(val, (list, tuple)):
            print(f"  {key}: {type(val).__name__} with {len(val)} entries")
        elif isinstance(val, (int, float, str, bool)):
            print(f"  {key}: {val}")
        else:
            print(f"  {key}: {type(val).__name__}")

    # Print chosen_config
    if "chosen_config" in checkpoint:
        print("\n--- chosen_config ---")
        config = checkpoint["chosen_config"]
        if isinstance(config, dict):
            for k, v in config.items():
                print(f"  {k}: {v}")
        else:
            print(f"  {config}")

    # Print hyper_params
    if "hyper_params" in checkpoint:
        print("\n--- hyper_params ---")
        hp = checkpoint["hyper_params"]
        if isinstance(hp, dict):
            for k, v in hp.items():
                print(f"  {k}: {v}")
        else:
            print(f"  {hp}")

    # Print final_metrics
    if "final_metrics" in checkpoint:
        print("\n--- final_metrics ---")
        fm = checkpoint["final_metrics"]
        if isinstance(fm, dict):
            for k, v in fm.items():
                print(f"  {k}: {v}")
        else:
            print(f"  {fm}")

    # Print strategy
    if "strategy" in checkpoint:
        print("\n--- strategy ---")
        print(f"  {checkpoint['strategy']}")

    # Print training_history summary
    if "training_history" in checkpoint:
        th = checkpoint["training_history"]
        if isinstance(th, list):
            print(f"\n--- training_history: {len(th)} epochs ---")
            if len(th) > 0:
                print(f"  First epoch keys: {list(th[0].keys()) if isinstance(th[0], dict) else type(th[0])}")
                if isinstance(th[-1], dict):
                    print(f"  Last epoch: {th[-1]}")
        elif isinstance(th, dict):
            print(f"\n--- training_history ---")
            for k, v in th.items():
                print(f"  {k}: {v}")

    # Inspect state dict - focus on the head/projection layers
    state_dict = checkpoint["model"]
    print(f"\n--- State dict: {len(state_dict)} parameters ---")

    # Show last 10 keys (the head)
    keys = list(state_dict.keys())
    print("\n--- Last 15 state dict keys (head area) ---")
    for key in keys[-15:]:
        tensor = state_dict[key]
        print(f"  {key}: {tuple(tensor.shape)} dtype={tensor.dtype}")

    # Check for any activation function parameters
    print("\n--- Keys containing 'act', 'softmax', 'sigmoid', 'relu' ---")
    for key in keys:
        lower = key.lower()
        if any(word in lower for word in ['act', 'softmax', 'sigmoid', 'relu', 'gelu']):
            tensor = state_dict[key]
            print(f"  {key}: {tuple(tensor.shape)}")

    return checkpoint


def inspect_x3d_architecture():
    """Inspect what the default X3D-M architecture looks like, especially the head."""

    print("\n" + "=" * 70)
    print("X3D-M ARCHITECTURE INSPECTION")
    print("=" * 70)

    from pytorchvideo.models.hub import x3d_m

    model = x3d_m(pretrained=False)

    # Show blocks[5] structure (the head block)
    print("\n--- model.blocks[5] (head block) ---")
    print(model.blocks[5])

    print("\n--- model.blocks[5].proj (projection) ---")
    print(model.blocks[5].proj)

    # Check if there's activation/softmax in the head
    print("\n--- model.blocks[5].activation ---")
    try:
        print(model.blocks[5].activation)
    except AttributeError:
        print("  No 'activation' attribute")

    # Check output_pool
    print("\n--- model.blocks[5].output_pool ---")
    try:
        print(model.blocks[5].output_pool)
    except AttributeError:
        print("  No 'output_pool' attribute")

    # Full block[5] submodules
    print("\n--- All named modules in blocks[5] ---")
    for name, module in model.blocks[5].named_modules():
        if name:  # skip the block itself
            print(f"  {name}: {module.__class__.__name__}")

    return model


def test_output_space():
    """
    Critical test: determine whether the model outputs logits or probabilities.

    If the X3D-M head already applies softmax, and we're not applying softmax
    again, we should see probabilities (sum to 1, all positive).

    If the head outputs logits, we'd see raw values that don't sum to 1.
    """

    print("\n" + "=" * 70)
    print("OUTPUT SPACE ANALYSIS")
    print("=" * 70)

    from pytorchvideo.models.hub import x3d_m

    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=False)
    state_dict = checkpoint["model"]

    # Build model with the custom head
    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )

    # Clean state dict
    clean_state_dict = OrderedDict()
    for key, value in state_dict.items():
        if key.startswith("backbone."):
            key = key[len("backbone."):]
        clean_state_dict[key] = value

    result = model.load_state_dict(clean_state_dict, strict=True)
    print(f"Missing keys: {len(result.missing_keys)}")
    print(f"Unexpected keys: {len(result.unexpected_keys)}")

    model = model.to(DEVICE)
    model.eval()

    # Test with random input
    print("\n--- Random input test ---")
    x = torch.randn(1, 3, 16, 224, 224).to(DEVICE)

    with torch.inference_mode():
        output = model(x)

    print(f"Output shape: {output.shape}")
    print(f"Output values: {output[0].cpu().numpy()}")
    print(f"Output sum: {output[0].sum().item():.6f}")
    print(f"Output min: {output[0].min().item():.6f}")
    print(f"Output max: {output[0].max().item():.6f}")
    print(f"All positive?: {(output[0] >= 0).all().item()}")

    # If sum ≈ 1.0 and all positive → already softmax'd (probabilities)
    # If sum != 1.0 or any negative → raw logits
    output_sum = output[0].sum().item()
    all_positive = (output[0] >= 0).all().item()

    if abs(output_sum - 1.0) < 0.01 and all_positive:
        print("\n>>> OUTPUT IS PROBABILITIES (softmax already applied)")
        print(">>> The current code treating output as probabilities is CORRECT")
    else:
        print("\n>>> OUTPUT IS LOGITS (softmax NOT applied)")
        print(">>> The current code is WRONG - it treats logits as probabilities!")
        print(">>> Need to apply softmax to get real probabilities")

        # Show what softmax would give
        probs = torch.softmax(output[0], dim=0)
        print(f"\n--- After softmax ---")
        print(f"Probabilities: {probs.cpu().numpy()}")
        print(f"Sum: {probs.sum().item():.6f}")

    # Test with multiple random inputs to see distribution
    print("\n--- Multiple random inputs (10 samples) ---")
    for i in range(10):
        x = torch.randn(1, 3, 16, 224, 224).to(DEVICE)
        with torch.inference_mode():
            out = model(x)
        vals = out[0].cpu().numpy()
        print(f"  Sample {i+1}: raw=[{vals[0]:.4f}, {vals[1]:.4f}]  sum={vals.sum():.4f}")

    # Also check what the default X3D-M head structure looks like
    print("\n--- Checking if default X3D blocks[5] has activation ---")
    default_model = x3d_m(pretrained=False)
    
    # Walk through to find any softmax/sigmoid
    has_activation = False
    for name, module in default_model.blocks[5].named_modules():
        if isinstance(module, (nn.Softmax, nn.Sigmoid, nn.LogSoftmax)):
            print(f"  Found activation: {name} -> {module}")
            has_activation = True
    
    if not has_activation:
        print("  No Softmax/Sigmoid found in blocks[5]")
    
    # Check the full forward path
    print("\n--- Default X3D-M blocks[5] full structure ---")
    print(default_model.blocks[5])


def test_preprocessing_comparison():
    """
    Test whether different preprocessing approaches change the output significantly.
    
    The current code uses Kinetics-style mean/std:
        mean = [0.45, 0.45, 0.45]
        std  = [0.225, 0.225, 0.225]
    
    Check if the training used something different.
    """

    print("\n" + "=" * 70)
    print("PREPROCESSING COMPARISON")
    print("=" * 70)

    from pytorchvideo.models.hub import x3d_m
    import cv2

    checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=False)
    state_dict = checkpoint["model"]

    model = x3d_m(pretrained=False)
    model.blocks[5].proj = nn.Sequential(
        nn.Identity(),
        nn.Linear(2048, 2)
    )

    clean_state_dict = OrderedDict()
    for key, value in state_dict.items():
        if key.startswith("backbone."):
            key = key[len("backbone."):]
        clean_state_dict[key] = value

    model.load_state_dict(clean_state_dict, strict=True)
    model = model.to(DEVICE)
    model.eval()

    # Read first 16 frames from fight video
    fight_path = os.path.join(BASE_DIR, "videos", "fight.mp4")
    if not os.path.exists(fight_path):
        print("fight.mp4 not found, skipping preprocessing test")
        return

    cap = cv2.VideoCapture(fight_path)
    frames = []
    for _ in range(16):
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frames.append(frame)
    cap.release()

    if len(frames) < 16:
        print("Could not read 16 frames")
        return

    print(f"Loaded {len(frames)} frames from fight.mp4")
    print(f"Frame shape: {frames[0].shape}")

    # Preprocess method 1: Current (Kinetics mean/std, direct resize)
    def preprocess_kinetics(frames):
        mean = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
        std = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)
        processed = []
        for f in frames:
            f = cv2.resize(f, (224, 224), interpolation=cv2.INTER_LINEAR)
            t = torch.from_numpy(f).float() / 255.0
            t = t.permute(2, 0, 1)
            processed.append(t)
        video = torch.stack(processed, dim=1)
        video = (video - mean) / std
        return video.unsqueeze(0)

    # Preprocess method 2: No normalization (just 0-1)
    def preprocess_raw(frames):
        processed = []
        for f in frames:
            f = cv2.resize(f, (224, 224), interpolation=cv2.INTER_LINEAR)
            t = torch.from_numpy(f).float() / 255.0
            t = t.permute(2, 0, 1)
            processed.append(t)
        video = torch.stack(processed, dim=1)
        return video.unsqueeze(0)

    # Preprocess method 3: ImageNet mean/std
    def preprocess_imagenet(frames):
        mean = torch.tensor([0.485, 0.456, 0.406]).view(3, 1, 1, 1)
        std = torch.tensor([0.229, 0.224, 0.225]).view(3, 1, 1, 1)
        processed = []
        for f in frames:
            f = cv2.resize(f, (224, 224), interpolation=cv2.INTER_LINEAR)
            t = torch.from_numpy(f).float() / 255.0
            t = t.permute(2, 0, 1)
            processed.append(t)
        video = torch.stack(processed, dim=1)
        video = (video - mean) / std
        return video.unsqueeze(0)

    # Preprocess method 4: Center crop instead of resize
    def preprocess_center_crop(frames):
        mean = torch.tensor([0.45, 0.45, 0.45]).view(3, 1, 1, 1)
        std = torch.tensor([0.225, 0.225, 0.225]).view(3, 1, 1, 1)
        processed = []
        for f in frames:
            h, w, _ = f.shape
            # Resize shorter side to 256, then center crop 224
            if h < w:
                new_h = 256
                new_w = int(w * 256 / h)
            else:
                new_w = 256
                new_h = int(h * 256 / w)
            f = cv2.resize(f, (new_w, new_h), interpolation=cv2.INTER_LINEAR)
            # Center crop
            start_h = (new_h - 224) // 2
            start_w = (new_w - 224) // 2
            f = f[start_h:start_h+224, start_w:start_w+224]
            t = torch.from_numpy(f).float() / 255.0
            t = t.permute(2, 0, 1)
            processed.append(t)
        video = torch.stack(processed, dim=1)
        video = (video - mean) / std
        return video.unsqueeze(0)

    methods = {
        "Kinetics (current)": preprocess_kinetics,
        "Raw (0-1 only)": preprocess_raw,
        "ImageNet mean/std": preprocess_imagenet,
        "Center crop + Kinetics": preprocess_center_crop,
    }

    print("\n--- Fight video, first 16 frames, different preprocessing ---")
    for name, preprocess_fn in methods.items():
        tensor = preprocess_fn(frames).to(DEVICE)
        with torch.inference_mode():
            output = model(tensor)
        raw = output[0].cpu().numpy()
        
        # Check if softmax is needed
        if abs(raw.sum() - 1.0) > 0.1:
            probs = torch.softmax(output[0], dim=0).cpu().numpy()
            print(f"  {name:30s} raw=[{raw[0]:.4f}, {raw[1]:.4f}]  softmax=[{probs[0]:.4f}, {probs[1]:.4f}]")
        else:
            print(f"  {name:30s} prob=[{raw[0]:.4f}, {raw[1]:.4f}]")


if __name__ == "__main__":
    checkpoint = inspect_checkpoint()
    model = inspect_x3d_architecture()
    test_output_space()
    test_preprocessing_comparison()
    print("\n\nDiagnosis complete.")
