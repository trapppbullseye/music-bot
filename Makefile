run:
	python3 music_bot.py

test:
	python3 tests/test_smoke.py

lint:
	python3 -m py_compile music_bot.py

.PHONY: run test lint
