# Trying the TDSR changes together

This is an unofficial test branch based on tspivey/tdsr at 3bc6e0b.
It combines separate changes for testing. It is not an upstream release.
Keep a working screen reader and an independent terminal available.
To isolate the configuration, copy your existing ~/.tdsr.cfg to a safe
location before trying new settings. Do not publish that file or raw logs.

## macOS setup and troubleshooting

For the upstream version, follow the [installation instructions](https://github.com/tspivey/tdsr#installation-on-macos).
For this checkout, use a separate environment in the repository root:

```sh
uv venv .venv-tdsr
uv pip install --python .venv-tdsr/bin/python -e .
.venv-tdsr/bin/python -c 'import Foundation, AVFoundation, PyObjCTools, pyte'
.venv-tdsr/bin/tdsr
```

If Homebrew reports an externally managed environment, keep the installation
in the isolated environment above. Do not change the system Python.
If Foundation is missing, check the imports with the exact interpreter
running TDSR. The macOS speech backend uses that interpreter too.
For an existing uv tool installation, use `uv tool dir --bin` to locate
its launcher and `command -v tdsr` to check which copy your shell finds.
The editable install above is independent of that launcher.
Apple Silicon users have reported success in upstream issue #20. This
branch has not been tested on a Mac.

In Terminal on macOS, enable Use Option as Meta key for the active
profile under Settings, Profiles, Keyboard. Try Option+X to stop speech.
TDSR expects Escape followed by lowercase x. Control alone normally sends
no bytes to terminal applications. Do not substitute Control+C, which
can interrupt the foreground program.

## Checks to try

- Alt+C, W toggles word review across lines. Exit the menu with Enter.
  Try Alt+J and Alt+L at a blank row. The new option starts off.
- With character echo on, type a space, then backspace. Listen for the
  action and the configured space name.
- In a scratch nano buffer, review an x with a combining acute accent
  (U+0078 U+0301) using Alt+comma. A triple press should report both codes.
- For a Swedish Speech Dispatcher voice and setup checks, see the
  [Linux section](readme.md#installation-on-linux). On Termux, run
  `python3 bin/tdsr` from this checkout with the speechd bindings available.
- Follow the [history prompt example](readme.md#skipping-the-shell-prompt-when-reviewing-history)
  and compare Up/Down with Alt+I. Remove the setting to undo filtering.
- See [optional adapters](examples/README.md) for Emacspeak and BRLTTY.
  These experimental adapters replace the speech backend for a session.
  Neither has been tested with a real device or production server.

## Reproducibility

Run `python3 -m unittest discover -s tests` in the checkout with pyte
and wcwidth installed. The Tcl test needs tclsh and skips if unavailable.
The tests capture speech commands. They cannot establish how clearly a
voice speaks or how a display feels to use.

For a bug report include the operating system, terminal, TDSR revision
(`git rev-parse HEAD`), speech backend, and a short sequence of keys with
expected and observed feedback. Use a scratch session with invented text.
Reproduce on the corresponding individual branch before attributing a
problem to one change. Return to your previous launcher and configuration
after testing.
