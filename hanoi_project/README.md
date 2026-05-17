# Towers of Hanoi – Directional Challenge

A final year computing project based on a directionally constrained variant of the Towers of Hanoi puzzle.

## Features

- Classic Towers of Hanoi mode
- Directionally constrained challenge mode
- Interactive GUI using Tkinter
- Player-controlled disk movement
- Auto-solve system
- Move counter
- Timer system
- Difficulty levels:
  - Easy
  - Medium
  - Hard

## Constraint Rule

In constrained mode:

Every two rightward moves must be followed by a leftward move.

## Project Structure

```text
hanoi_project/
│
├── algorithms/
│   ├── classic.py
│   └── constrained.py
│
├── gui/
│   └── app.py
│
├── data/
│   └── results.csv
│
└── README.md
```


## How to Run

Open terminal in the project root folder and run:

<pre class="overflow-visible! px-0!" data-start="794" data-end="823"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>python </span><span class="ͼ12">-m</span><span> gui.app</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

If that does not work, try:

<pre class="overflow-visible! px-0!" data-start="854" data-end="884"><div class="relative w-full mt-4 mb-1"><div class=""><div class="relative"><div class="h-full min-h-0 min-w-0"><div class="h-full min-h-0 min-w-0"><div class="border border-token-border-light border-radius-3xl corner-superellipse/1.1 rounded-3xl"><div class="h-full w-full border-radius-3xl bg-token-bg-elevated-secondary corner-superellipse/1.1 overflow-clip rounded-3xl lxnfua_clipPathFallback"><div class="pointer-events-none absolute inset-x-4 top-12 bottom-4"><div class="pointer-events-none sticky z-40 shrink-0 z-1!"><div class="sticky bg-token-border-light"></div></div></div><div class="relative"><div class=""><div class="relative z-0 flex max-w-full"><div id="code-block-viewer" dir="ltr" class="q9tKkq_viewer cm-editor z-10 light:cm-light dark:cm-light flex h-full w-full flex-col items-stretch ͼs ͼ16"><div class="cm-scroller"><pre class="cm-content q9tKkq_readonly m-0"><code><span>python3 </span><span class="ͼ12">-m</span><span> gui.app</span></code></pre></div></div></div></div></div></div></div></div></div><div class=""><div class=""></div></div></div></div></div></pre>

## Technologies Used

* Python
* Tkinter
* BFS Search Algorithm
* Recursive Algorithms

## Author

Tim Shi

University of East Anglia
