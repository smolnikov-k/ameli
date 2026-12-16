#!/usr/bin/env python3
"""Auto-detect PC/laptop/Mac/phone hardware profile and emit optimal llama.cpp / Ollama / Mobile settings for Ameli 2B-9B.

Usage:
  python3 scripts/ameli_device_profile.py                    # auto-detect current machine
  python3 scripts/ameli_device_profile.py --preset phone-6gb # inspect preset for 6 GB Android/iPhone
  python3 scripts/ameli_device_profile.py --all-presets      # print full hardware matrix
  python3 scripts/ameli_device_profile.py --bench http://127.0.0.1:18434/v1 Ameli-9B
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
import time
import urllib.request
from dataclasses import asdict, dataclass
from typing import Dict, List, Optional


@dataclass(frozen=True)
class DeviceRecommendation:
    preset: str
    target_device: str
    model: str
    hf_repo: str
    quant: str
    approx_weights_gb: float
    mmproj: Optional[str]
    ctx_size: int
    kv_cache_type: str
    flash_attn: bool
    native_mtp: bool
    gpu_layers: int
    threads: int
    reasoning_mode: str
    llama_server_cmd: str
    mobile_notes: str


PRESETS: Dict[str, DeviceRecommendation] = {
    "phone-6gb": DeviceRecommendation(
        preset="phone-6gb",
        target_device="Smartphone 6 GB RAM (iPhone 14/15, Android Snapdragon 8 Gen 1/2)",
        model="Ameli-2B",
        hf_repo="smolnikov/Ameli-2B-GGUF",
        quant="IQ4_XS",
        approx_weights_gb=1.27,
        mmproj=None,
        ctx_size=4096,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=4,
        reasoning_mode="fast (concise / no_think for instant replies)",
        llama_server_cmd=(
            "llama-cli -hf smolnikov/Ameli-2B-GGUF:IQ4_XS -c 4096 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -t 4"
        ),
        mobile_notes="PocketPal AI / ChatterUI: выберите IQ4_XS (или Q4_0 для ARM i8mm ускорения), ctx=4096, KV=q8_0, Flash Attn ON.",
    ),
    "phone-8gb": DeviceRecommendation(
        preset="phone-8gb",
        target_device="Smartphone 8-12 GB RAM (iPhone 15 Pro/16/17, Android Flagship 8 Gen 3/Elite)",
        model="Ameli-2B",
        hf_repo="smolnikov/Ameli-2B-GGUF",
        quant="Q4_0",
        approx_weights_gb=1.27,
        mmproj="mmproj-Ameli-2B-Q8_0.gguf",
        ctx_size=8192,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=6,
        reasoning_mode="balanced (fast default, think on hard tasks)",
        llama_server_cmd=(
            "llama-cli -hf smolnikov/Ameli-2B-GGUF:Q4_0 -c 8192 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -t 6"
        ),
        mobile_notes="На 8-12 GB смартфоне Q4_0 + ARM i8mm/Metal дает максимальный tok/s; можно подключить Vision mmproj-Q8_0 (~340 MB) или Ameli-4B IQ4_XS (~2.4 GB).",
    ),
    "laptop-8gb-cpu": DeviceRecommendation(
        preset="laptop-8gb-cpu",
        target_device="Laptop / PC 8 GB RAM (CPU-only x86_64/ARM, Windows/Linux)",
        model="Ameli-4B",
        hf_repo="smolnikov/Ameli-4B-GGUF",
        quant="IQ4_XS",
        approx_weights_gb=2.72,
        mmproj="mmproj-Ameli-4B-Q8_0.gguf",
        ctx_size=16384,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=0,
        threads=6,
        reasoning_mode="balanced",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-4B-GGUF:IQ4_XS -c 16384 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 0 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="Для совсем старого ноута (4-6 GB свободной RAM) переключайтесь на Ameli-2B Q4_K_M (~1.4 GB).",
    ),
    "mac-8gb": DeviceRecommendation(
        preset="mac-8gb",
        target_device="Apple Silicon Mac 8 GB Unified Memory (M1/M2/M3)",
        model="Ameli-4B",
        hf_repo="smolnikov/Ameli-4B-GGUF",
        quant="Q4_K_M",
        approx_weights_gb=2.88,
        mmproj="mmproj-Ameli-4B-Q8_0.gguf",
        ctx_size=16384,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=4,
        reasoning_mode="balanced",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-4B-GGUF:Q4_K_M -c 16384 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="Ameli-9B Q4_0 (5.83 GB, +19.7% ARM) тоже запускается на 8 GB Mac при ctx=4096, но для ежедневного комфорта с браузером оптимальна Ameli-4B Q4_K_M (75/80) или IQ4_XS (2.72 GB, 74/80, Fast 6/6 за 996 ms).",
    ),
    "mac-16gb": DeviceRecommendation(
        preset="mac-16gb",
        target_device="Apple Silicon Mac 16-24 GB Unified Memory (M1/M2/M3/M4)",
        model="Ameli-9B",
        hf_repo="smolnikov/Ameli-9B-GGUF",
        quant="Q4_K_M",
        approx_weights_gb=6.20,
        mmproj="mmproj-Ameli-9B-Q8_0.gguf",
        ctx_size=32768,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=6,
        reasoning_mode="balanced (v0.7-balanced)",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-9B-GGUF:Q4_K_M -c 32768 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="Золотой стандарт для MacBook Pro/Air 16 GB+: целиком в Metal GPU, работает Vision + Native MTP + длинный контекст 32K-64K.",
    ),
    "pc-gpu-8gb": DeviceRecommendation(
        preset="pc-gpu-8gb",
        target_device="PC / Gaming Laptop with 8 GB VRAM (RTX 3060 Ti / 3070 / 4060)",
        model="Ameli-9B",
        hf_repo="smolnikov/Ameli-9B-GGUF",
        quant="Q4_0",
        approx_weights_gb=5.83,
        mmproj="mmproj-Ameli-9B-Q8_0.gguf",
        ctx_size=16384,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=6,
        reasoning_mode="balanced (v0.7-balanced)",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-9B-GGUF:Q4_0 -c 16384 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="Q4_0 (5.83 GB, Agent80 74/80, +19.7% скорости) + KV q8_0 помещается в 8 GB VRAM без сброса слоев на CPU; для Vision + 32K можно брать Ameli-4B IQ4_XS (2.72 GB, 74/80).",
    ),
    "pc-gpu-12gb": DeviceRecommendation(
        preset="pc-gpu-12gb",
        target_device="PC / Laptop with 12-16 GB VRAM (RTX 3060 12GB / 4070 / 4080)",
        model="Ameli-9B",
        hf_repo="smolnikov/Ameli-9B-GGUF",
        quant="Q4_K_M",
        approx_weights_gb=6.20,
        mmproj="mmproj-Ameli-9B-BF16.gguf",
        ctx_size=65536,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=8,
        reasoning_mode="balanced (v0.7-balanced)",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-9B-GGUF:Q4_K_M -c 65536 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="Полная выгрузка в VRAM с Vision BF16, Native MTP и контекстом до 64K-128K.",
    ),
    "pc-gpu-24gb": DeviceRecommendation(
        preset="pc-gpu-24gb",
        target_device="Workstation / Server with 24+ GB VRAM (RTX 3090 / 4090 / L4 / A100)",
        model="Ameli-9B",
        hf_repo="smolnikov/Ameli-9B-GGUF",
        quant="Q8_0",
        approx_weights_gb=9.79,
        mmproj="mmproj-Ameli-9B-BF16.gguf",
        ctx_size=131072,
        kv_cache_type="q8_0",
        flash_attn=True,
        native_mtp=True,
        gpu_layers=99,
        threads=8,
        reasoning_mode="full lossless Q8_0 (or Ameli-27B Q4_K_M 17.7 GB)",
        llama_server_cmd=(
            "llama-server -hf smolnikov/Ameli-9B-GGUF:Q8_0 -c 131072 -fa on "
            "-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -ngl 99 --jinja --reasoning-format deepseek"
        ),
        mobile_notes="На 24 GB VRAM доступны lossless Ameli-9B Q8_0 с контекстом 128K или флагман Ameli-27B Q4_K_M (17.7 GB).",
    ),
}


def detect_hardware() -> Dict[str, object]:
    sys_name = platform.system().lower()
    arch = platform.machine().lower()
    cpu_cores = os.cpu_count() or 4

    ram_gb = 0.0
    if sys_name == "linux":
        try:
            with open("/proc/meminfo", encoding="utf-8") as fh:
                for line in fh:
                    if line.startswith("MemTotal:"):
                        ram_gb = int(line.split()[1]) / (1024.0 * 1024.0)
                        break
        except Exception:
            pass
    elif sys_name == "darwin":
        try:
            out = subprocess.check_output(["sysctl", "-n", "hw.memsize"], text=True, timeout=5).strip()
            ram_gb = int(out) / (1024.0**3)
        except Exception:
            pass

    vram_gb = 0.0
    gpu_name = ""
    try:
        out = subprocess.check_output(
            ["nvidia-smi", "--query-gpu=name,memory.total", "--format=csv,noheader,nounits"],
            text=True,
            timeout=5,
        ).strip()
        if out:
            first = out.splitlines()[0]
            parts = [p.strip() for p in first.split(",")]
            gpu_name = parts[0]
            vram_gb = float(parts[1]) / 1024.0
    except Exception:
        pass

    is_apple_silicon = sys_name == "darwin" and ("arm64" in arch or "aarch64" in arch)
    return {
        "os": sys_name,
        "arch": arch,
        "cpu_threads": cpu_cores,
        "ram_gb": round(ram_gb, 1),
        "gpu_name": gpu_name or ("Apple Silicon Metal" if is_apple_silicon else "CPU"),
        "vram_gb": round(vram_gb, 1),
        "apple_silicon": is_apple_silicon,
    }


def select_preset(hw: Dict[str, object]) -> DeviceRecommendation:
    vram = float(hw.get("vram_gb") or 0.0)
    ram = float(hw.get("ram_gb") or 0.0)
    apple = bool(hw.get("apple_silicon"))

    if vram >= 22.0:
        return PRESETS["pc-gpu-24gb"]
    if vram >= 11.0:
        return PRESETS["pc-gpu-12gb"]
    if vram >= 7.5:
        return PRESETS["pc-gpu-8gb"]
    if apple:
        return PRESETS["mac-16gb"] if ram >= 15.0 else PRESETS["mac-8gb"]
    if ram >= 15.0:
        base = PRESETS["mac-16gb"]
        return DeviceRecommendation(
            **{
                **asdict(base),
                "preset": "laptop-16gb-cpu",
                "target_device": f"PC / Laptop {ram:.0f} GB RAM (CPU-only)",
                "gpu_layers": 0,
                "threads": max(4, min(12, int(hw.get("cpu_threads") or 8) // 2)),
                "llama_server_cmd": (
                    f"llama-server -hf smolnikov/Ameli-9B-GGUF:IQ4_XS -c 16384 -fa on "
                    f"-ctk q8_0 -ctv q8_0 --spec-type draft-mtp --spec-draft-n-max 3 "
                    f"-ngl 0 -t {max(4, min(12, int(hw.get('cpu_threads') or 8) // 2))} --jinja --reasoning-format deepseek"
                ),
            }
        )
    if ram >= 7.0:
        return PRESETS["laptop-8gb-cpu"]
    return PRESETS["phone-6gb"]


def bench_endpoint(base_url: str, model: str) -> Dict[str, object]:
    url = base_url.rstrip("/") + "/chat/completions"
    prompt = "Составь короткий план из 4 пунктов для проверки ежемесячного отчета по продажам."
    t0 = time.monotonic()
    req = urllib.request.Request(
        url,
        data=json.dumps(
            {
                "model": model,
                "messages": [{"role": "user", "content": prompt}],
                "temperature": 0.0,
                "max_tokens": 192,
            }
        ).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    elapsed_ms = (time.monotonic() - t0) * 1000.0
    timings = data.get("timings") or {}
    return {
        "model": model,
        "elapsed_ms": round(elapsed_ms, 1),
        "prompt_tok_per_s": round(float(timings["prompt_per_second"]), 2) if timings.get("prompt_per_second") else None,
        "decode_tok_per_s": round(float(timings["predicted_per_second"]), 2) if timings.get("predicted_per_second") else None,
        "predicted_tokens": timings.get("predicted_n"),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Ameli 2B-9B device auto-tuner and benchmark helper.")
    ap.add_argument("--preset", choices=sorted(PRESETS.keys()), help="Print a specific device preset")
    ap.add_argument("--all-presets", action="store_true", help="Print all device presets as JSON")
    ap.add_argument("--bench", nargs=2, metavar=("BASE_URL", "MODEL"), help="Run live speed benchmark")
    args = ap.parse_args()

    if args.bench:
        print(json.dumps(bench_endpoint(args.bench[0], args.bench[1]), ensure_ascii=False, indent=2))
        return 0
    if args.all_presets:
        print(json.dumps({k: asdict(v) for k, v in PRESETS.items()}, ensure_ascii=False, indent=2))
        return 0
    if args.preset:
        print(json.dumps(asdict(PRESETS[args.preset]), ensure_ascii=False, indent=2))
        return 0

    hw = detect_hardware()
    rec = select_preset(hw)
    print(json.dumps({"detected_hardware": hw, "recommendation": asdict(rec)}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
