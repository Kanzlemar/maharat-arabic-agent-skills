test:
	python3 -m unittest discover -s tests -v

mcp:
	PYTHONPATH=src python3 -m maharat.mcp_server

install-skills:
	./scripts/install.sh
