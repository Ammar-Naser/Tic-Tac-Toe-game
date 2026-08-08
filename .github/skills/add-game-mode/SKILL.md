# Tic-Tac-Toe CLI Architecture Document

## Overview
A terminal-based Tic-Tac-Toe game designed with clean separation between CLI IO rendering and core domain logic.

## System Architecture

```mermaid
graph TD
    Main[main.py] --> CLI[src/cli.py]
    CLI --> GameEngine[src/game.py]
    GameEngine --> Board[src/board.py]