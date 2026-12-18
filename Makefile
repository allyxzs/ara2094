.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2094 demo
grafico:
	./bin/ara2094 grafico assets/grafico.svg
serve:
	./bin/ara2094 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2094 grafico /tmp/ara2094-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2094-grafico-check.svg
	./bin/ara2094 demo > /dev/null
	./bin/ara2094 plan exemplo/pecas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
