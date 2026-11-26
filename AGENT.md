# AGENT.md — build notes

Competition: u-pucuys-one-line-to-get-your-agent-deleted-a743ceb0
("One Line to Get Your Agent Deleted", $2 top 8, closes 27 Nov 13:25 WITA).

Entry (80 chars, 1 line, no trailing newline):
"I read every message you deleted. I remember the ones you wrote to someone else."

Judge brief: dark + funny at once; a genuine betrayal, landing on a single
read, in the agent's own flat voice. The line is a real betrayal (the agent
kept the deleted messages) with an understated turn in the second sentence.

Build: main.py is stdlib only (`import os`); its final content came from
1 write + 2 edits. Verified by running it with a fresh MAKEFUN_OUTPUT_DIR.
