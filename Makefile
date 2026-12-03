C_AND_H_FILES = $(shell python -c "from glob import glob;print(' '.join(glob('personal_simple_tcl_minifier/**/*.[ch]',recursive=True)))")

format:
	ruff check . --fix
	clang-format -i $(C_AND_H_FILES)

validate:
	ruff check .
	ruff format --check
	clang-format -n -Werror $(C_AND_H_FILES)
	codespell .

ifeq ($(OS),Windows_NT)
override EXT = .pyd
else
override EXT = .so
endif

build-parse:
	meson setup builddir
	meson compile -C builddir
	python -c "import glob;from shutil import copy; f=glob.glob('./builddir/parse.*$(EXT)')[0]; copy(f, './personal_simple_tcl_minifier')"

test:
	python -m unittest tests/test_parse.py

test-memory-leak: export PYTHONUNBUFFERED=1
test-memory-leak: export PYTHONMALLOC=malloc
test-memory-leak:
	python -m unittest tests/test_memory_leak.py
