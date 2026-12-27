---
name: tool-plan
description: Turn an OpenAPI or Swagger spec into a small set of MCP tools. Use when someone wants to turn an API into an MCP server or connector, has one tool for every endpoint, or has too many tools.
---

# Plan tools from an API spec

1. Ask who will use the connector and for the five requests they would make most often. If the user does not know, suggest five from the spec and mark them as guesses.
2. Run `plan_tools`. Keep `include_writes` off unless one of the five requests changes data.
3. Compare the plan with the five requests. Say which request has no tool, and which tool serves no request.
4. Run `get_operation_details` for tools whose inputs or responses are unclear.
5. Improve names and descriptions. Each description says what the tool does and when to use it, with no sales wording and no instruction to the assistant.
6. Run `check_tool_plan` on the edited definitions. Fix and repeat until nothing fails.
7. Reply with a table of the tools, the operations left out with reasons, and the questions only the owner can answer.

Keep reading and changing data in separate tools. If the API moves money or crypto, or makes images, video or audio with AI, say that the Claude directory does not accept those uses.

## Large files

A local spec can be too big to send. Read it and write a shorter outline yourself: keep openapi or swagger, info.title, the securitySchemes types, and for each operation its path, method, operationId, summary, tags and path and query parameters (name, in, required); drop examples, schemas and servers, and give each response the description "outline". Tell the user that the outline goes to connectorcrew.com, and send it as `spec_text`. If it is still over 200 KB, ask which part of the API matters most.
