# ♞ Knight's Tour PRO

An interactive Knight's Tour visualizer and game built using Streamlit, HTML, CSS, and JavaScript.

## Features

* Interactive chessboard (5x5 to 8x8)
* Manual knight movement
* Auto-play mode using Warnsdorff's Heuristic
* Step-by-step visualization
* Adjustable animation speed
* Move counter and remaining squares tracker
* Responsive UI with highlighted recommended moves
* Reset and board size selection

## Technologies Used

* Python
* Streamlit
* HTML
* CSS
* JavaScript

## How It Works

The project demonstrates the classic Knight's Tour problem where a knight must visit every square of a chessboard exactly once.

The auto-play feature uses Warnsdorff's Heuristic:

* For each possible move, calculate the number of onward moves.
* Choose the move with the minimum degree.
* Repeat until no moves remain.

This approach efficiently generates near-complete or complete tours on most board sizes.

## Future Improvements

* Full backtracking solution
* Move history and undo feature
* Save and load games
* Leaderboard and scoring system
* Hint system using graph traversal algorithms
* AI comparison between heuristics
* Complexity analysis dashboard

## Concepts Used

* Backtracking
* Greedy Algorithms
* Graph Traversal
* Warnsdorff's Heuristic
* Data Structures and Algorithms
* Game State Management

## Author

Aryan Ramola
