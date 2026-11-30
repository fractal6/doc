.ONESHELL:
LANGS := en fr

dev:
	mkdocs serve -a localhost:8008

install:
	apt install jq
	snap install yq
	uv sync

build:
	mkdocs build --strict --site-dir public

check:
	uv run python scripts/check_docs.py

quickdoc: $(LANGS)

$(LANGS):
	mkdir -p _data
	# requirements:
	# Make json doc for fractale.co help
	yq -o json  '.' shorts/doc.$@.toml | \
		jq 'to_entries[] | {name: .value.name, tasks: [.value.tasks | to_entries[] | {name: .key, header: .value.header, content: .value.content}]}' | \
		jq -s > _data/quickdoc.$@.json

	# json doc to markdown
	cat _data/quickdoc.$@.json | \
		jq -r '.[] | "## " + .name + "\n\n" + (.tasks | map("### " + .header + "\n\n" + .content + "\n") | join("\n"))' > docs/_shorts/help.$@.md
