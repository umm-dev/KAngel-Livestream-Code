# KAngel Livestream Code

Source code and production scripts for *Internet Lost & Found*, an unofficial KAngel fan animation. The project was created with help from GPT-6.3 Astra. It combines a custom PMX renderer, a livestream interface, a scripted show, synthesized dialogue, and procedural music.

## Contents

- `show.txt` contains the Japanese dialogue, English adaptation, and selected chat prompts.
- `pmx.py`, `rig.py`, `pose.py`, `anim.cpp`, and `atlas.py` parse and animate the PMX model and prepare facial-expression frames.
- `art.py`, `ui.py`, `panels.py`, `chat.py`, `video.py`, `engine.cpp`, `render.sh`, and `remux.py` create the room, chat, interface, video frames, and encoded video.
- `ko.py`, `score.py`, `performance.py`, and `music.py` were used for the original Japanese dialogue and audio mix. `pocketrun/dub.py`, `pocketrun/mix.py`, and `pocketrun/finish.sh` produce and assemble the English voice-cloned version. `english.py` is the earlier basic English TTS experiment.
- `timing.json`, `chapters.txt`, and the subtitle files preserve the original timing and captions. Additional Python and shell files are production experiments, setup, and verification scripts.

## Running the project

These are the scripts used during production, preserved for inspection. They are **not a tested, one-command build**. Several paths and build commands are specific to the original Linux environment and require adjustment. The video renderer expects x86 AVX2, FFmpeg/libswscale and x264 development libraries. Python dependencies include NumPy, Pillow, SciPy, ONNX Runtime, SentencePiece, Hugging Face Hub, safetensors, soundfile, PyAV, and the optional Japanese phonemizer Misaki. Some scripts use local fonts and other fonts that must be obtained separately.

The renderer expects the input model ZIP under `upload/`. `pmx.py` reads the PMX model and writes `pm.pkl`; `rig.py`, `pose.py`, and `atlas.py` build the animation assets. `art.py` generates backgrounds, while `render.sh` invokes `video.py` to generate video segments. `remux.py` combines those segments. The build of `anim.so` and `native.so` requires compiling `anim.cpp` and `engine.cpp` respectively, with the appropriate system libraries. Examine the scripts and adapt paths for your machine before running them.

For the English dub, `pocketrun/dub.py` expects Pocket TTS ONNX files in `pocketrun/onnx/english_2026-04/` and a local reference `ref.wav`. It writes the individual lines to `pocket-lines/`. `pocketrun/finish.sh` waits for all 195 lines, invokes `pocketrun/mix.py`, and combines the mix with `film.mp4` and the subtitles. The original mix script also expects the original Japanese dialogue data (`performed.npy`) and mixed audio (`mix2.wav`) to reconstruct the background track. **Those generated files are not included.** The voice, timing, and animation may require further editing for another reference.

The model files, reference recordings, trained weights, generated audio, video, third-party font files, build artifacts, and source trees for external dependencies are not included. Obtain any needed assets independently and check their terms. Several acquisition scripts are retained as historical experiments and may require updates.

## Attribution and third-party material

- KAngel and *NEEDY GIRL OVERDOSE* belong to their respective creators. This is an unofficial fan project.
- The 3D model used in the video was **TDA OMGkawaiiAngel-chan Ver1.0.1**. Its included credits list TDA, WYKP, Papergame, iRon012, Illusion, and FiXEll, with edit and physics by FiXEll. The supplied model terms request credit and prohibit edits and commercial use. The model is not distributed in this repository.
- The English voice was generated with [Pocket TTS](https://github.com/kyutai-labs/pocket-tts). Its reference was taken from the official [NEEDY GIRL OVERDOSE radio finale](https://www.youtube.com/watch?v=OpOGfbtx_EY). Reference audio and model weights are not included.
- `pocketrun/pocket_tts_onnx.py` is an adapted inference wrapper obtained from [deinhofe/pocket-tts-onnx](https://huggingface.co/deinhofe/pocket-tts-onnx/blob/main/pocket_tts_onnx.py), based on the Pocket TTS ONNX export. The upstream [license section](https://huggingface.co/deinhofe/pocket-tts-onnx#license) identifies the wrapper code as Apache-2.0 and the model weights as CC BY 4.0. See [the Apache 2.0 license text](pocketrun/LICENSE-APACHE-2.0). The local adaptation disables ONNX Runtime telemetry and selects quantized encoder and text-conditioning files when present. The model weights and voice reference are not distributed here; their terms remain separate.

## License

The existing repository license applies to project code. Third-party code, models, voices, fonts, and character assets retain their own terms.
