"""One-shot setup for a fresh container. Idempotent. Usage: python studio/setup.py"""
import subprocess, os, shutil, sys
def sh(c): print("+", c); subprocess.run(c, shell=True, check=False)
HERE = os.path.dirname(os.path.abspath(__file__))
if not shutil.which("fluidsynth"):
    sh("apt-get update -qq && apt-get install -y -qq libegl1 libgl1 fluidsynth fluid-soundfont-gm espeak-ng")
sh(f"pip install -q -r {HERE}/requirements.txt")
try:
    import kokoro  # noqa
except Exception:
    sh("pip install -q --index-url https://download.pytorch.org/whl/cpu torch")
    sh("pip install -q 'spacy>=3.8' 'thinc>=8.3' transformers huggingface_hub loguru num2words espeakng-loader phonemizer-fork addict regex")
    sh("pip install -q --no-deps kokoro misaki")
    sh("python -m spacy download en_core_web_sm -q")
sf2 = os.path.join(HERE, "assets", "sf2"); os.makedirs(sf2, exist_ok=True)
src = "/usr/share/sounds/sf2/FluidR3_GM.sf2"
if os.path.exists(src) and not os.path.exists(os.path.join(sf2, "FluidR3_GM.sf2")):
    os.symlink(src, os.path.join(sf2, "FluidR3_GM.sf2"))
print("setup done")
