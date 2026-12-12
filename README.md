# City Navigation System

A portfolio-ready Python project demonstrating graph algorithms, sorting algorithms,
and string matching through an interactive city navigation CLI.

## Features

- **Adjacency-list graph:** locations are vertices; weighted roads are edges.
- **Dijkstra's shortest path:** calculates route and total distance.
- **Route ranking:** compares candidate routes by distance, travel time, or stops.
- **Two sorting algorithms:** Merge Sort and Quick Sort (selectable).
- **Destination search:** brute-force matching and Rabin–Karp matching.
- **Interactive CLI:** add locations, add roads, inspect routes, search destinations,
  and load a sample city.
- **Benchmarking:** reports elapsed time for the sorting and matching algorithms.

## Requirements

- Python 3.10 or newer
- VS Code (recommended)
- Git (for GitHub)

No external Python packages are needed.

## Run in VS Code

1. Extract the ZIP file.
2. Open the `city-navigation-system` folder in VS Code.
3. Open **Terminal → New Terminal**.
4. (Optional) Create and activate a virtual environment:

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

5. Install the requirements:
   ```bash
   python -m pip install -r requirements.txt
   ```
6. Start the application:
   ```bash
   python main.py
   ```

The project uses only the standard library, so installing requirements does not
download additional packages.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Menu overview

1. Load sample city
2. Add location
3. Add road
4. Find shortest route (Dijkstra)
5. Rank sample routes (Merge Sort / Quick Sort)
6. Search destinations (Brute Force / Rabin–Karp)
7. Show all locations and roads
0. Exit

Distances are stored in kilometers and travel times in minutes. Roads are undirected
by default; the graph class also supports directed roads.

## Project structure

```text
city-navigation-system/
├── city_navigation/
│   ├── __init__.py
│   ├── graph.py
│   ├── sorting.py
│   └── search.py
├── data/
│   └── sample_city.json
├── tests/
│   └── test_algorithms.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Algorithm notes

- **Dijkstra:** adjacency list + min-priority queue (`heapq`). Suitable for
  non-negative edge weights. Approximate complexity: `O((V + E) log V)`.
- **Merge Sort:** `O(n log n)` time, stable, with additional memory.
- **Quick Sort:** average `O(n log n)`, worst-case `O(n²)`; this implementation
  uses a randomized pivot to reduce consistently poor pivot choices.
- **Brute-force substring search:** `O(nm)` worst-case for text length `n` and
  pattern length `m`.
- **Rabin–Karp:** rolling hash; average `O(n + m)`, with character verification
  to avoid false positives from hash collisions.

## Push to GitHub

Create an empty repository on GitHub, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Build city navigation system"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the URL with your own GitHub repository URL.

## Upload to your project submission place

Upload the ZIP file if your course portal accepts ZIP submissions. If it asks for
individual files, upload the extracted project folder contents. Check your instructor's
submission rules before uploading, and do not include the `.venv` folder or Git history.

## Example

Load the sample city, then find a route from `Central Station` to `City Hospital`.
The program will show the ordered locations and total distance.
