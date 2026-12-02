# Run the interactive notebook

The notebook is a page you open in your browser, where you move sliders and see the model respond. It is the hands-on
companion to these chapters: chapter 1 of the notebook goes with chapter 1 of this section, and so on.

You need a computer running macOS, or Linux on an x86 processor. Linux on an ARM processor is not supported, because
one of the model's simulators has no build for it.

## 1. Install the tools

You need two free tools:

- **git**, which downloads the project. It comes with macOS developer tools, and is available from
  [git-scm.com](https://git-scm.com).
- **uv**, which installs the right versions of everything else. Follow its
  [installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## 2. Download and install the project

Run these lines in a terminal, one at a time:

```bash
git clone https://github.com/vivarium-collective/viva-multiscale-nfkb
cd viva-multiscale-nfkb
uv sync --frozen --extra simulators --group notebooks
```

The last line downloads the three simulators the model uses, and the tools that run the notebook. It can take a few
minutes the first time.

## 3. Open the notebook

```bash
uv run --frozen --extra simulators --group notebooks marimo edit notebooks/beginners.py
```

Your browser opens the notebook. To stop it, return to the terminal and press Control and C together.

## If something goes wrong

- **A widget does not respond:** reload the page. Each chapter's controls explain what they change.
- **A chapter shows an error in red:** copy the message into a note. The notebook is built to tell you what it could
  not do; it does not fail silently.
- **The first run is slow:** that is the simulators starting up. Later runs are faster.

## What to remember

- Two tools (git and uv), then three commands.
- The notebook and these chapters cover the same ground, in the same order.
