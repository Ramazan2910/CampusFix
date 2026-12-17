set -e
mkdir -p ../work
g++ -O3 -ffast-math Source/render.cpp -o ../work/render
python Source/motion.py
