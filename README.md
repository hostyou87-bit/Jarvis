# Jarvis - a local voice and screen assistant for Windows

Jarvis is a desktop app for Windows. You say **"Hey Jarvis"**, give it a task by voice or text, and it uses your mouse and keyboard to do it: open apps, click, type, scroll, drag, switch tabs. It shows every step and can announce what it does.

It is built like a small, clean version of Tony Stark's Jarvis:

- **Desktop app.** A native window with a dark HUD, an animated status orb, and a system tray icon. No browser, no terminal needed when you run the built `Jarvis.exe`.
- **Voice wake word.** "Hey Jarvis" works offline on your PC with openWakeWord. It listens even when Jarvis Mode is off. Say it and Jarvis wakes up and listens for your command.
- **Speaks back.** Replies are spoken with the Windows built-in voice.
- **Jarvis Mode.** When on, Jarvis keeps listening for follow-up commands after each reply. When off, it goes back to sleep but still wakes on "Hey Jarvis".
- **Sees the screen.** It takes a screenshot, sends it to your AI model, and plans one action at a time.
- **Controls the computer, only with your permission.** The master switch and the per-task prompt (Allow once / Allow for 10 minutes / Deny) decide when it can click and type.
- **Stop at any time.** The red Stop button (window or tray) ends the task at once and silences the voice.
- **Any of your keys.** Use Google **Gemini** or an OpenAI-compatible server such as **NVIDIA Nemotron** (also OpenRouter, Ollama, LM Studio...). Keys are stored on this PC only, encrypted with Windows protection for your user.
- **Doctor screen.** Click **Doctor** to test the microphone, the wake word model, screen capture, mouse and keyboard control, and the AI connection. Each check shows PASS or FAIL with a clear reason. **Copy report** copies all results and system details for debugging.

## Get the app

**Option A - build `Jarvis.exe` on your Windows PC (easy):**

1. Install Python 3.12 from python.org (tick "Add python.exe to PATH").
2. Double-click `build.bat` in this folder. Wait a few minutes.
3. Your app is `dist\Jarvis.exe`. Double-click it to start Jarvis. You can copy it anywhere or make a desktop shortcut.

**Option B - build with GitHub Actions:** push this folder to a GitHub repository. The workflow `.github/workflows/build-windows.yml` builds `Jarvis.exe` on every push (download it from the run's Artifacts). Push a tag like `v1.0.0` to attach it to a release.

**Option C - run from source without building:**

```bat
build.bat
.venv\Scripts\python -m jarvis
```

(Use `py -3.12 -m venv .venv` and `pip install -r requirements.txt` by hand if you prefer.)

## First start

1. Open **Settings**.
2. Pick your provider:
   - **Google Gemini:** get a free key at https://aistudio.google.com/apikey and paste it under "Gemini API key".
   - **NVIDIA Nemotron:** get a key at https://build.nvidia.com and paste it under "NVIDIA / compatible key". Pick a model that can see images (press **Load models** to list them).
3. Press **Test connection**. You should see "Reply: ...".
4. Press **Save**.
5. Click **Doctor** on the main window. Fix anything that shows **FAIL**, then run the checks again. The wake word check asks you to say **"Hey Jarvis"**.
6. Click **Mic** or type a task, for example: `Open Notepad and type Hello from Jarvis`.
7. The first time Jarvis wants to click or type, it asks: **Allow once / Allow for 10 minutes / Deny**.
8. From then on, say **"Hey Jarvis"** from any app. The window comes to the front, beeps, and listens.

## Settings

- **AI Model:** provider, API keys, base URL, model, speech-to-text provider and model.
- **Voice:** wake word on/off, wake word sensitivity, speak replies, Jarvis Mode.
- **Permissions:** allow screen viewing, allow mouse/keyboard control (master switch), ask before each task, keep window on top, maximum actions per task.

## Doctor

Click **Doctor** on the main window. Jarvis checks these five things, one after another, and shows PASS or FAIL with a short reason for each:

1. **Microphone** - records 2 seconds. Speak during the check. It shows the level it heard and the device name.
2. **Wake word model** - loads the offline "Hey Jarvis" model, listens for 12 seconds, and asks you to say **"Hey Jarvis"**. It shows the best score. It uses your wake word sensitivity from Settings.
3. **Screen capture** - takes one screenshot and shows its size.
4. **Mouse and keyboard control** - moves the mouse a little, presses Shift, then puts the mouse back. It fails if control is turned off in Settings.
5. **AI connection** - asks your AI model for a short reply and sends a small image. This checks the key and that the model can see images.

If a check fails, click **Copy report**. The report has all check results and system details: Windows and Python version, library versions, audio input devices, wake word model path, settings, and the data folder path. Paste the report to get help with the failure.

If Jarvis hits an error at start, the details are saved to `%APPDATA%\Jarvis\jarvis.log`.

## How it works

```
"Hey Jarvis" (offline wake word, openWakeWord)
   -> record command until silence
   -> speech-to-text (Gemini audio, or /audio/transcriptions on the compatible server)
   -> agent loop:
        screenshot -> model -> one JSON action -> permission check -> execute -> repeat
   -> reply shown and spoken
```

Actions the model can use: `click`, `move`, `drag`, `scroll`, `type`, `press` (key combos), `open` (app or URL), `wait`, `done`.

## Privacy and safety

- Screen images and the text of your task go to the AI provider you chose. For full privacy use a local OpenAI-compatible server such as Ollama.
- Your API keys stay on this PC (`%APPDATA%\Jarvis\secrets.json`, encrypted with Windows DPAPI). They never go to the developer, files, or logs.
- Jarvis only acts while you run a task. Control needs `Allow control` in Settings and, by default, your click on the permission prompt for each task (remembered for 10 minutes).
- Press **Stop** to end a task at once. It also releases any task from Jarvis Mode.
- The wake word listener runs offline and only listens for the two words. Your voice is recorded only after the wake word or the Mic button.
- Never store your API key inside this project folder or commit it to GitHub.

## Known limits

- Windows only for the built app. The code is developed and unit-tested on Linux too, but the screen capture, input injection, speaking, and wake word are tested on Windows only.
- The wake word model is the small built-in "hey_jarvis" model. A quiet room gives the best results. Adjust "Wake word sensitivity" in Settings if it wakes too easily or not enough.
- Voice commands need a Gemini key (Gemini transcribes audio) or a server with `/audio/transcriptions` (for example a Whisper-compatible endpoint).
- The model must accept images. Nemotron Ultra text-only models cannot see the screen; pick a vision model.
- `Jarvis.exe` is not code-signed, so Windows SmartScreen may warn on first start. Click "More info" -> "Run anyway".
- A few tasks need several steps. Keep `max steps` high enough (default 12) for complex jobs.
- The build is large (about 150-250 MB) because Python, Qt, ONNX Runtime, and the wake word models are bundled.

## Project layout

```
jarvis/
  app.py              entry point (QApplication + MainWindow)
  config.py           settings + encrypted secret store + provider factory
  providers.py        Gemini REST + OpenAI-compatible client (chat, vision, STT, models)
  screen.py           screenshot + screenshot->screen coordinate mapping
  actions.py          JSON action parsing/validation + desktop executor
  agent.py            plan/act loop, permission gate, stop handling
  voice.py            wake word, recording, WAV, Windows speech
  ui/                 main window, orb, settings dialog, theme
tests/                offline tests (fakes, mock HTTP, offscreen UI)
assets/make_icon.py   generates jarvis.ico / jarvis.png
Jarvis.spec           PyInstaller recipe (one-file windowed exe)
build.bat             one-click build on Windows
.github/workflows/    GitHub Actions build for Jarvis.exe
```
