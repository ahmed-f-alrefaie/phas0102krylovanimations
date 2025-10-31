# PHAS0102 Krylov Animations

This repository contains animations and visualizations related to Krylov subspace lecture given for the PHAS0102 course. The animations illustrate various concepts in numerical linear algebra, particularly focusing on Krylov subspaces and their applications.

We make use of the [Manim](https://www.manim.community/) library to create these animations.

**I am not an expert in Manim, this is just a collection of my attempts to visualise the concepts covered in the lectures.**


## Installation

First we can clone the repository:

```bash
git clone https://github.com/ahmed-f-alrefaie/phas0102krylovanimations.git
cd phas0102krylovanimations
```
Then we can install the required dependencies. It is recommended to use a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
pip install numpy scipy manim
```

## Usage

We can render the animations using Manim. For example, to render the `ChangeOfBasis` scene, we can run:

```bash
manim -pql changeofbasis.py ChangeOfBasis
```

This will generate a video file in the `media` directory and play it automatically.

