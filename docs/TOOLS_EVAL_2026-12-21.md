# Tool evaluation, 21 Dec 2026 (owner asked: anything that makes videos look more pro, especially the characters)
| Repo | Licence | Verdict |
|---|---|---|
| doorlessai/explainer-video | MIT | **USE the lighting recipe only** (owner 21 Dec): styles bio-cellular-micro + organ-physiology-anim → our Skia engine (§4 "Inside-body lighting"). Don't use its engine (Three.js/Node) or its edge-tts voice (banned). |
| Leonxlnx/cinetic | MIT (sample sounds: own licences; never use them) | **Candidate next:** same stack as ours (skia-python, numpy, scipy, ffmpeg). Study its kinetic-type/easing/motion code for labels and transitions; port only MIT code, log it in LICENSES.md. Not tested yet. |
| azakhary/humanoit | MIT code; bundled assets have their own terms | Not now: a browser 3D human editor (Node 22, ~83 MB assets). Our cast is mostly animals in 2D. Would need an asset-licence check and a style change. |
| QwenLM/Qwen-SVG | **no licence** | Can't use. |
| facebookresearch/VideoPose3D | **CC BY-NC** (non-commercial), archived | Banned (§0b licence rule). |
| cvat-ai/cvat | MIT | Not relevant (data annotation). |
| google/skills | Apache-2.0 | Not relevant (Google Cloud guides). |

**Characters (owner unhappy with the look):** the fix is inside our engine, not a new tool.
- Apply the explainer-video lighting rig to every character: warm key from the upper-left, cool back/rim light, warm lower bounce, directional contact shadow.
- Add richer materials: specular highlights sized per material, subsurface-warm edges, AO under limbs.
- Give designs stronger silhouettes and a cleaner shape language.
- Before/after test on one character sheet, then one shot (next manager, production block).
