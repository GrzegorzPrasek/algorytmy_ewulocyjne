#!/bin/bash
export PATH="/mingw64/bin:$PATH"
python -c "import cecpy; print('cecpy version:', cecpy.__version__)" 2>&1
