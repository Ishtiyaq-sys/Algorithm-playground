# Algorithm Playground

**An interactive web app for watching data structures and algorithms run step by step.**

Algorithm Playground pairs a small Flask backend with a single-page Canvas UI. The backend serves a catalogue of **102 algorithms across 13 categories**, each with its time and space complexity, a short description and a difficulty level; the UI animates them so you can see comparisons, swaps and visited nodes as they happen.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-2.3-000000?logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/UI-HTML%20Canvas%20%2B%20JS-F7DF1E?logo=javascript&logoColor=black)
![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)

> **Status:** the JSON API and algorithm catalogue are in this repo. The visualizer page (`templates/index.html`) still has to be added; until then `/` returns a clear 503 message and everything under `/api` works.

<!-- TODO: add a screenshot or GIF of the sorting and pathfinding visualizers here once templates/index.html is committed. -->

---

## Features

**Sorting visualizer**
- Bubble, Selection, Insertion, Merge and Quick sort (plus Heap, Shell, Counting and more in the catalogue)
- Array size from 10 to 200 bars and speed from 0.1x to 3x
- Colour-coded states (comparing, pivot, sorted) and live counts of comparisons, swaps and elapsed time

**Pathfinding visualizer**
- BFS, DFS and Dijkstra on a 20x20 grid
- Click to draw walls and place the start and end cells
- Live counts of visited nodes, path length and time

**Algorithm catalogue (`/api/algorithms`)**

| Category | Algorithms | Examples |
| :--- | ---: | :--- |
| Sorting | 10 | Bubble Sort, Selection Sort, Insertion Sort |
| Searching | 7 | Linear Search, Binary Search, Jump Search |
| Pathfinding | 10 | Breadth-First Search, Depth-First Search, Dijkstra's Algorithm |
| Trees | 12 | Inorder, Preorder and Postorder Traversal |
| Dynamic programming | 10 | Fibonacci, 0/1 Knapsack, Unbounded Knapsack |
| String | 8 | Naive String Matching, KMP, Boyer-Moore |
| Greedy | 8 | Activity Selection, Huffman Coding, Interval Scheduling |
| Math | 8 | GCD & LCM, Sieve of Eratosthenes, Prime Factorization |
| Graphs | 8 | Topological Sort (Kahn's), Kosaraju's SCC, Tarjan's SCC |
| Bit manipulation | 8 | Bit Counting, Power of 2 Check, Gray Code |
| Hashing | 5 | Hash Function, Linear Probing, Quadratic Probing |
| Geometry | 4 | Convex Hull (Graham Scan), Line Intersection, Point in Polygon |
| Backtracking | 4 | N-Queens, Sudoku Solver, Permutations |

---

## Tech stack

| Layer | Technology |
| :--- | :--- |
| Backend | Python 3.11, Flask, Flask-CORS |
| Frontend | HTML5, CSS3, vanilla JavaScript, Canvas API |
| Deployment | Gunicorn (`Procfile`), works on Render or Railway |
| Tests | pytest |

---

## Getting started

Requirements: Python 3.9 or newer and a modern browser.

```bash
git clone https://github.com/Ishtiyaq-sys/Algorithm-playground.git
cd Algorithm-playground

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env            # optional
python app.py
```

Open <http://127.0.0.1:2344>. The port comes from `PORT` (default `2344`) and the server binds to `127.0.0.1` unless you set `HOST`.

### Run the tests

```bash
pip install pytest
python -m pytest -q
```

### Deploy

The `Procfile` starts Gunicorn on the port the platform provides:

```
web: gunicorn app:app --bind 0.0.0.0:$PORT --timeout 60
```

Set `FLASK_ENV=production` on the server so debug mode stays off.

---

## API

| Endpoint | Returns |
| :--- | :--- |
| `GET /health` | Service status and timestamp |
| `GET /api/info` | App metadata, including algorithm and category counts |
| `GET /api/algorithms` | The full catalogue, grouped by category |
| `GET /api/algorithms/<category>` | All algorithms in one category |
| `GET /api/algorithms/<category>/<algorithm>` | One algorithm, for example `/api/algorithms/sorting/quick` |
| `GET /api/statistics` | Counts per category |

There are also two Flask CLI commands: `flask list-algorithms` and `flask count-algorithms`.

---

## Project structure

```
Algorithm-playground/
├── app.py            Flask app: routes, algorithm catalogue, CLI commands
├── templates/        single-page visualizer UI (index.html, to be added)
├── tests/            pytest smoke tests for the API
├── requirements.txt
├── Procfile          Gunicorn entry point for deployment
├── runtime.txt       Python version for the host
├── .env.example
└── LICENSE
```

---

## Roadmap

- Pause, resume and step-through controls
- Custom input arrays and side-by-side comparison of two algorithms
- Pseudocode panel that highlights the current line
- Visualizers for trees, graphs and DP tables, using the catalogue above
- Dark mode and keyboard controls

## License

[MIT](./LICENSE)

## Author

**Ishtiyaq Ansari** · [GitHub](https://github.com/Ishtiyaq-sys)
