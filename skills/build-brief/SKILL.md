---
name: build-brief
description: Write a build brief for an MCP connector from an approved tool plan. Use when someone is ready to hand the work to a developer, or asks what is left to do before a connector can be built or listed.
---

# Write the build brief

1. Start from a tool plan that passed `check_tool_plan`. If there is none, use the tool-plan skill first.
2. Ask how the API signs users in and who runs the API: the user's company, a partner, or a third party.
3. Run `list_build_requirements`.
4. Write one document: purpose, users, the tool table, sign-in, limits on answer size, test account, help page, privacy policy, open questions, and tests. Add the tool definitions as JSON at the end.
5. Put blocking items first. If a third party runs the API, say that the directory may refuse the connector.

Do not write server code, deploy or submit anything in this skill.
