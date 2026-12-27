# MCP Tool Planner for OpenAPI by ConnectorCrew.com

Turn an OpenAPI or Swagger spec into a short, checked list of MCP tools before you build a connector.

## Skills

- **spec-check**: is this spec good enough to build tools from, and what should change?
- **tool-plan**: a small set of tools, what each covers, and what was left out.
- **build-brief**: one document a developer can build from.

## Try it

- "Plan an MCP connector from this OpenAPI file, ten tools at most."
- "Is this Swagger spec good enough to build tools from?"
- "Write the build brief for this tool plan."

## Data

The plugin connects to one server, connectorcrew.com. It sends the spec address or spec text you give it, and the tool definitions it checks. For a large local file it runs a small Python script on your machine that removes examples and schemas, then sends the shorter outline. The server never calls your API and does not store specs you paste. See https://connectorcrew.com/privacy.

A pass is not an approval. Each directory makes its own decision. Not affiliated with the OpenAPI Initiative, the Linux Foundation or Anthropic.

Built by Secular Labs, India. Support: https://connectorcrew.com/contact
