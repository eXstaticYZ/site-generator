#!/bin/bash

# Build script for production deployment to GitHub Pages
# Usage: ./scripts/build.sh

# Get the repository name from the GitHub remote URL
REPO_NAME=$(git config --get remote.origin.url | sed -n 's|.*github.com/[^/]*/\([^/]*\)\.git|\1|p')

echo "Building site for production with basepath: /${REPO_NAME}/"
echo "Running: PYTHONPATH=src python3 src/main.py \"/${REPO_NAME}/\""

# Run the main.py script with the repository name as basepath
PYTHONPATH=src python3 src/main.py "/${REPO_NAME}/"

echo "Build complete! The site has been generated in the 'public' directory."
