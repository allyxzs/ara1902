.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1902 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1902 demo
grafico:
	./bin/ara1902 grafico assets/grafico.svg
serve:
	./bin/ara1902 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1902 grafico /tmp/ara1902-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1902-grafico-check.svg
	./bin/ara1902 demo > /dev/null
	./bin/ara1902 check exemplo/despensa.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
